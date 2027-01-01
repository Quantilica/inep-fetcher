"""SAEB 1995-2005: TXT de largura fixa com layout em script SAS.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import polars as pl
from quantilica.analytics.lake import ConvertResult, LakeWriter, output_id
from quantilica.analytics.lake_comum import one_line

from inep_fetcher._archive import extract_archive, scratch_dir
from inep_fetcher.lake_bruto import _is_lock_or_checksum
from inep_fetcher.lake_contratos import _contract, tem_contrato
from inep_fetcher.lake_membros import _member_key, _output_keys, _unique_member_names
from inep_fetcher.lake_nomes import _DOC_PATTERNS, _ascii_lower
from inep_fetcher.lake_rodape import _converter_tag
from inep_fetcher.sas_layout import (
    LAYOUT_FIXES,
    SasLayout,
    parse_sas_input,
    peek_infile,
)

# O nome do logger é o da fachada: quem filtra ``inep_fetcher.lake`` vê tudo.
logger = logging.getLogger("inep_fetcher.lake")


def _fixed_width_frame(
    txt: Path, layout: SasLayout, workdir: Path, *, as_text: bool = False
) -> pl.LazyFrame:
    """TXT de largura fixa (latin-1) como LazyFrame com uma coluna por campo.

    Com ``as_text`` (dataset com contrato de colunas), o campo numérico sem casas
    decimais sai como texto, sem espaços e com o ``.`` do SAS (ausente) como nulo: o
    contrato decide se é código (zeros à esquerda preservados) ou inteiro. O campo com
    casas decimais continua ``Float64``.

    O arquivo é regravado em UTF-8 por blocos (o Polars só lê latin-1 pelo
    modo com perda), depois lido como uma coluna de linhas inteiras e fatiado
    por campo; o ``sink_parquet`` da escrita processa em fluxo. Texto: sem
    espaços nas pontas, vazio vira nulo. Número: ``TRY_CAST`` (o que não for
    número, como o "." do SAS, vira nulo); com decimais ``w.d`` e sem ponto no
    campo, o valor é dividido por 10^d, como o informato do SAS.
    """
    utf8 = workdir / f"{abs(hash(txt))}.utf8"
    longest = 0
    with (
        open(txt, encoding="latin-1", newline="") as src,
        open(utf8, "w", encoding="utf-8", newline="") as dst,
    ):
        for line in src:
            longest = max(longest, len(line.rstrip("\r\n")))
            dst.write(line)
    lines = pl.scan_csv(
        utf8,
        has_header=False,
        separator="\x1f",
        quote_char=None,
        new_columns=["linha"],
        schema={"linha": pl.String},
    )
    exprs = []
    for f in layout.fields:
        if f.start > longest:
            # Além do fim das linhas: com MISSOVER o SAS lê como ausente.
            logger.warning(
                "%s: campo %s (posição %d) começa depois do fim das linhas "
                "(%d colunas); coluna nula",
                txt.name,
                f.name,
                f.start,
                longest,
            )
            dtype = (
                pl.String
                if not f.numeric or (as_text and f.decimals == 0)
                else (pl.Int64 if f.decimals == 0 else pl.Float64)
            )
            exprs.append(pl.lit(None, dtype=dtype).alias(f.name))
            continue
        raw = pl.col("linha").str.slice(f.start - 1, f.width).str.strip_chars()
        if not f.numeric:
            expr = pl.when(raw.str.len_chars() > 0).then(raw)
        elif f.decimals == 0 and as_text:
            expr = pl.when((raw.str.len_chars() > 0) & (raw != ".")).then(raw)
        elif f.decimals == 0:
            expr = raw.cast(pl.Int64, strict=False)
        else:
            num = raw.cast(pl.Float64, strict=False)
            expr = (
                pl.when(raw.str.contains(".", literal=True))
                .then(num)
                .otherwise(num / 10**f.decimals)
            )
        exprs.append(expr.alias(f.name))
    return lines.select(exprs)


def _check_layout_fix(txt: Path, layout: SasLayout) -> None:
    """Confere nas 200 primeiras linhas a correção de layout aplicada ao script.

    Raises:
        ValueError: os dados não confirmam o deslocamento.
    """
    fix = layout.fix
    if fix is None:
        return
    lines: list[str] = []
    with open(txt, encoding="latin-1", newline="") as f:
        for line in f:
            if line.strip():
                lines.append(line.rstrip("\r\n"))
            if len(lines) >= 200:
                break
    if not lines:
        raise ValueError("correção de layout não validada: arquivo sem dados")
    by_name = {f.name: f for f in layout.fields}
    for name in fix.dotted:
        f = by_name[name]
        if not all("." in line[f.start - 1 : f.end] for line in lines):
            raise ValueError(
                f"correção de layout não validada: {name} sem ponto decimal"
            )
    for name, (low, high) in fix.ranges.items():
        f = by_name[name]
        for line in lines:
            raw = line[f.start - 1 : f.end].strip()
            if not raw.isdigit() or not low <= int(raw) <= high:
                raise ValueError(
                    f"correção de layout não validada: {name}={raw!r} "
                    f"fora de {low}-{high}"
                )


def _convert_fixed_width(
    path: Path,
    root: Path,
    year: int | None,
    writer: LakeWriter,
    part_vals: dict[str, Any],
    result: ConvertResult,
    dataset_id: str,
) -> set[str] | None:
    """SAEB 1995-2005: TXT de largura fixa em ``DADOS/`` + scripts SAS de layout.

    ``root`` é a pasta onde o ZIP foi extraído. Devolve ``None`` quando o ZIP
    não tem esse formato (o chamador segue pelo caminho de CSV); do contrário,
    as chaves de arquivo que este conversor declarou para o ZIP, que o chamador
    usa na poda. Não se relê a declaração dos rodapés: com ``force`` (ou uma
    declaração não reconhecida) ela vem vazia e a poda apagaria o que acabou de
    ser gravado. Os ZIPs
    dentro de ``DADOS/`` (1999) são extraídos um nível. Cada TXT é pareado ao
    layout pelo nome do ``INFILE``; TXT sem layout, layout sem TXT e script
    inválido entram em ``result.errors`` sem derrubar os demais.
    """
    scripts = sorted(
        m
        for m in root.rglob("*")
        if m.is_file() and m.suffix.lower() == ".sas" and not m.name.startswith("~$")
    )
    if not scripts:
        return None

    def in_dados(m: Path) -> bool:
        return "dados" in {p.lower() for p in m.relative_to(root).parts[:-1]}

    for inner in sorted(root.rglob("*")):
        if inner.is_file() and inner.suffix.lower() == ".zip" and in_dados(inner):
            extract_archive(inner, inner.parent / inner.stem)
    txts = sorted(
        m
        for m in root.rglob("*")
        if m.is_file()
        and m.suffix.lower() == ".txt"
        and in_dados(m)
        and not _is_lock_or_checksum(m)
        and not any(
            doc in _ascii_lower(m.relative_to(root).as_posix()) for doc in _DOC_PATTERNS
        )
    )
    if not txts:
        return None

    # Primeiro se decide, sem gravar, o que cada TXT e cada script dá (a ordem dos
    # erros é a de sempre); depois se grava. Assim as saídas do ZIP são conhecidas
    # antes da primeira gravação e cada Parquet as declara (``origin_outputs``).
    # Os TXT sem layout, de layout divergente ou que falham ficam na lista e nunca
    # são gravados, e um erro sem TXT (script inválido, dado ausente) entra com um
    # id que nunca é gravado: a declaração fica incompleta e o ZIP é reaberto a
    # cada build, onde o erro volta a ser contado.
    plan: list[
        tuple[str, Any, Any]
    ] = []  # ("erro", mensagem, id) | ("grava", txt, layout)
    sentinels: list[str] = []

    def erro(message: str, ref: str | None = None) -> None:
        plan.append(("erro", message, None))
        if ref is not None:
            sentinels.append(f"{output_id(part_vals, _member_key(path, ref))}#erro")

    layouts: dict[str, list[tuple[Path, SasLayout]]] = {}
    broken: set[str] = set()
    for script in scripts:
        text = script.read_text(encoding="latin-1")
        fix = LAYOUT_FIXES.get((year, peek_infile(text) or "")) if year else None
        try:
            layout = parse_sas_input(text, fix)
        except ValueError as exc:
            erro(f"{path.name}: {script.name}: {exc}", script.name)
            name = peek_infile(text)
            if name:
                broken.add(name)
            continue
        layouts.setdefault(layout.infile, []).append((script, layout))

    names = _unique_member_names(txts, root)
    matched: set[str] = set()
    for txt in txts:
        name = txt.name.lower()
        cands = layouts.get(name, [])
        if not cands:
            if name not in broken:
                erro(f"{path.name}: {txt.name}: sem layout SAS")
            continue
        matched.add(name)
        if any(c[1].fields != cands[0][1].fields for c in cands):
            erro(
                f"{path.name}: {txt.name}: layouts SAS divergentes "
                f"({', '.join(c[0].name for c in cands)})"
            )
            continue
        plan.append(("grava", txt, cands[0][1]))
    for name, cands in sorted(layouts.items()):
        if name not in matched:
            script = cands[0][0].name
            erro(
                f"{path.name}: {script}: arquivo de dados {name} não encontrado",
                script,
            )

    outputs = [
        output_id(part_vals, _member_key(path, names[txt])) for txt in txts
    ] + sentinels
    for kind, first, second in plan:
        if kind == "erro":
            result.errors.append(first)
            continue
        txt, layout = first, second
        try:
            _check_layout_fix(txt, layout)
            with scratch_dir() as work:
                written = writer.write_polars(
                    _fixed_width_frame(
                        txt, layout, Path(work), as_text=tem_contrato(dataset_id)
                    ),
                    path,
                    partitions=part_vals,
                    file_key_name=_member_key(path, names[txt]),
                    converter=_converter_tag(),
                    origin_outputs=outputs,
                    contract=_contract(dataset_id),
                )
        except Exception as exc:
            result.errors.append(f"{path.name}: {txt.name}: {one_line(exc)}")
            continue
        if written.status == "skipped":
            result.skipped += 1
        else:
            result.converted += 1
    return _output_keys(outputs)
