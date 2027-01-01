"""Revisão da conversão e limpeza das saídas antigas, pelos rodapés.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pyarrow as pa
import pyarrow.parquet as pq
from quantilica.analytics.lake import META_FILE_KEY, META_MEMBERS
from quantilica.core.lake import dataset_lock, file_key, partition_dir

from inep_fetcher import __version__

# O nome do logger é o da fachada: quem filtra ``inep_fetcher.lake`` vê tudo.
logger = logging.getLogger("inep_fetcher.lake")


#: Revisão da conversão: sobe só quando a saída do conversor muda (esquema, nomes de
#: coluna, arquivos que entram ou saem do lake). É gravada no rodapé de cada Parquet
#: (``quantilica.converter``, ``inep-fetcher <versão> conversao=<revisão>``) e, num
#: arquivo compactado ou planilha, um Parquet com revisão menor (ou sem ela) manda
#: reabrir e regravar o arquivo, varrendo o que a regra atual já não gera. Versão
#: nova do pacote que não muda a saída **não** mexe aqui, e não reabre nada.
#: Revisões: 1 (0.12.0) grava a revisão e varre as saídas órfãs; 2 lê UTF-8 como UTF-8
#: (``ana``, ``enamed``, ``censo-educacao-superior`` 2025) e tipa como ``DOUBLE`` as
#: colunas decimais com vírgula de ``talis``, ``enade-licenciaturas`` e ``pnd``;
#: 3 grava o Parquet tipado por contrato de colunas (nomes descritivos e tipos fixos).
CONVERSAO_REVISAO = 3


_CONVERSAO = re.compile(r"\bconversao=(\d+)")


def _converter_tag() -> str:
    """O ``quantilica.converter`` gravado: versão do pacote e revisão da conversão."""
    return f"inep-fetcher {__version__} conversao={CONVERSAO_REVISAO}"


def _conversao_revisao(tag: str | None) -> int | None:
    """Revisão da conversão num ``quantilica.converter`` (``None``: sem revisão)."""
    found = _CONVERSAO.search(tag or "")
    return int(found[1]) if found else None


@dataclass(frozen=True)
class _Footer:
    """O que o rodapé de um Parquet diz da origem dele."""

    path: Path
    cited: str | None  #: nome do bruto de onde veio
    key: str | None  #: chave do arquivo no lake
    converted_at: str | None
    grouped: bool  #: arquivo agrupado (``quantilica.members``)
    #: ``quantilica.converter`` (``inep-fetcher 0.12.0 conversao=1``)
    converter: str | None = None


class _Sweeper:
    """Limpa as saídas antigas de uma origem, lendo só rodapés.

    Uma versão nova do bruto pode ter mais ou menos abas (ou membros) que a
    anterior, ou outro formato (``X@2019.xlsx`` gravou ``X__a``/``X__b`` e
    ``X@2024.csv`` grava ``X``). A gravação só substitui as chaves que ela mesma
    escreve; o resto da mesma origem ficaria ao lado dos novos.

    Os rodapés de cada partição são lidos uma vez por rodada (a lista não é lida
    de novo a cada arquivo, nem os Parquets que a própria rodada grava importam:
    são de origem vigente). Sem candidato a apagar, nada é travado.
    """

    def __init__(self, current: set[str]) -> None:
        #: nomes de todos os brutos vigentes: nunca são "versão antiga" de ninguém
        self.current = current
        self._cache: dict[Path, list[_Footer]] = {}

    def footers(self, directory: Path) -> list[_Footer]:
        """Rodapés dos Parquets de ``directory`` (só os dessa pasta)."""
        if directory not in self._cache:
            found: list[_Footer] = []
            if directory.is_dir():
                for path in sorted(directory.glob("*.parquet")):
                    try:
                        raw = pq.read_metadata(path).metadata or {}
                    except (OSError, pa.ArrowException):
                        continue
                    meta = {k.decode(): v.decode() for k, v in raw.items()}
                    found.append(
                        _Footer(
                            path,
                            meta.get("quantilica.origin_file"),
                            meta.get(META_FILE_KEY),
                            meta.get("quantilica.converted_at"),
                            META_MEMBERS in meta,
                            meta.get("quantilica.converter"),
                        )
                    )
            self._cache[directory] = found
        return self._cache[directory]

    def stale(self, directory: Path, origin: Path, keys: set[str]) -> list[_Footer]:
        """Parquets da partição que ``origin`` já não gera.

        São os de um arquivo só cujo rodapé cita uma origem de mesmo nome-base
        (sem ``@data`` nem extensão) e cuja chave não está em ``keys``, **exceto**
        os de outro bruto vigente (``X@d.csv`` ao lado de ``X@d.zip``, ou de
        ``X@d.xlsx``: o nome-base é o mesmo, a origem não): esses não são versão
        antiga de ninguém e apagá-los faria cada arquivo desfazer o do outro.
        """
        base = file_key(origin.name)
        return [
            f
            for f in self.footers(directory)
            if not f.grouped
            and f.cited
            and f.key
            and f.key not in keys
            and file_key(f.cited) == base
            and (f.cited == origin.name or f.cited not in self.current)
        ]

    def written_by_older(self, directory: Path, origin: Path) -> bool:
        """Se algum Parquet de ``origin`` na partição veio de uma revisão mais velha.

        Vale a revisão da conversão (:data:`CONVERSAO_REVISAO`) do rodapé
        (``quantilica.converter``) contra a de agora; rodapé sem revisão (gravado
        antes de ela existir) conta como mais velho. Versão nova do pacote com a
        mesma revisão não conta, e rodapé de revisão mais nova também não. Só
        entram os Parquets que :meth:`stale` também enxerga (um arquivo só, com
        ``quantilica.file_key``): sem chave, a regravação não o substituiria e o
        arquivo seria reaberto a cada build.
        """
        for footer in self.footers(directory):
            if footer.cited != origin.name or not footer.key or footer.grouped:
                continue
            written = _conversao_revisao(footer.converter)
            if written is None or written < CONVERSAO_REVISAO:
                return True
        return False

    def sweep(
        self, dataset_dir: Path, part_vals: dict[str, Any], origin: Path, keys: set[str]
    ) -> int:
        """Apaga as saídas antigas de ``origin`` na partição; devolve quantas.

        Sob a trava do dataset. ``OSError`` ao apagar um arquivo vira aviso e
        segue (a rodada seguinte tenta de novo: o pulo também varre). Cada
        remoção vai para o log.
        """
        directory = partition_dir(dataset_dir, part_vals)
        old = self.stale(directory, origin, keys)
        if not old:
            return 0
        removed = 0
        with dataset_lock(dataset_dir):
            for footer in old:
                try:
                    footer.path.unlink()
                except OSError as exc:
                    logger.warning(
                        "%s: não consegui apagar a saída antiga: %s", footer.path, exc
                    )
                    continue
                removed += 1
                self._cache[directory].remove(footer)
                logger.info(
                    "%s: saída antiga de %s apagada (a versão atual de %s não a gera)",
                    footer.path.name,
                    footer.cited,
                    origin.name,
                )
        return removed
