"""Build reproduzível: valida CSVs, simula contratos sintéticos de
dezembro/2026 nos três índices com DuckDB + Polars (cross-check que
quebra o build) e gera data/processed/ + metricas.json.

Um comando:  python scripts/build_dataset.py
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from . import __version__
from .finance import DEZEMBRO_2026, INDICES, comparar_indices, projecao_nova_cesta
from .validate import validar_tudo

RAIZ = Path(__file__).resolve().parents[2]
RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"


def _simulacoes(dados: dict) -> list[dict]:
    saida = []
    for c in dados["cenarios.csv"]:
        aluguel = float(c["aluguel_mensal"])
        comp = comparar_indices(aluguel, DEZEMBRO_2026)
        linha = {
            "rotulo": c["rotulo"],
            "natureza": c["natureza"],
            "mes_aniversario": c["mes_aniversario"],
            "aluguel_mensal": aluguel,
            "menor_indice": comp["menor_indice"],
            "maior_indice": comp["maior_indice"],
        }
        for indice in INDICES:
            chave = indice.lower().replace("-", "")
            r = comp["por_indice"][indice]
            linha[f"novo_aluguel_{chave}"] = r["novo_aluguel"]
            linha[f"aumento_mensal_{chave}"] = r["aumento_mensal"]
        linha["diferenca_igpm_ipca_mensal"] = \
            comp["diferencas"]["IGP-M - IPCA"]["diferenca_mensal"]
        linha["diferenca_igpm_ipca_12_meses"] = \
            comp["diferencas"]["IGP-M - IPCA"]["diferenca_12_meses"]
        saida.append(linha)
    saida.sort(key=lambda s: s["aluguel_mensal"])
    return saida


def _cross_check(simulacoes: list[dict], dados: dict) -> dict:
    import duckdb
    import polars as pl

    df = pl.DataFrame(simulacoes)
    con = duckdb.connect(":memory:")
    con.register("sim", df.to_arrow())
    maior_dif_duck, n_ivar_menor_duck = con.execute(
        "SELECT (SELECT max(diferenca_igpm_ipca_mensal) FROM sim), "
        "(SELECT count(*) FROM sim WHERE menor_indice = 'IVAR')"
    ).fetchall()[0]
    if abs(float(str(df["diferenca_igpm_ipca_mensal"].max()))
           - maior_dif_duck) > 1e-9:
        raise RuntimeError("DuckDB e Polars divergem na maior diferença")
    n_ivar_menor_pl = int(df.filter(pl.col("menor_indice") == "IVAR").height)
    if n_ivar_menor_duck != n_ivar_menor_pl:
        raise RuntimeError("DuckDB e Polars divergem no menor índice")
    exemplo = next(s for s in simulacoes
                   if s["rotulo"] == "aluguel-2000-exemplo")
    # Trava do número de referência do lote: R$ 2.000 -> R$ 28,80/mês.
    if exemplo["diferenca_igpm_ipca_mensal"] != 28.80:
        raise RuntimeError("exemplo R$ 2.000 divergiu de R$ 28,80/mês")
    return {
        "cenarios": len(simulacoes),
        "meses_serie": 12,
        "linhas_oficiais": 3,
        "linhas_a_verificar_editaveis": 33,
        "itens_a_verificar": len(dados["a_verificar.csv"]),
        "maior_diferenca_igpm_ipca_mensal": maior_dif_duck,
        "cenarios_ivar_menor": n_ivar_menor_duck,
        "exemplo_2000": {
            "novo_aluguel_igpm": exemplo["novo_aluguel_igpm"],
            "novo_aluguel_ipca": exemplo["novo_aluguel_ipca"],
            "novo_aluguel_ivar": exemplo["novo_aluguel_ivar"],
            "diferenca_igpm_ipca_mensal":
                exemplo["diferenca_igpm_ipca_mensal"],
            "diferenca_igpm_ipca_12_meses":
                exemplo["diferenca_igpm_ipca_12_meses"],
        },
    }


def build(gerado_em: str = "2026-12-16") -> dict:
    dados = validar_tudo(RAW)
    simulacoes = _simulacoes(dados)
    agregados = _cross_check(simulacoes, dados)
    cesta = projecao_nova_cesta()
    PROCESSED.mkdir(parents=True, exist_ok=True)

    import duckdb
    db_path = PROCESSED / "aluguel.duckdb"
    if db_path.exists():
        db_path.unlink()
    con = duckdb.connect(str(db_path))
    tabelas = ("series", "cenarios", "parametros", "fontes", "a_verificar")
    for nome in tabelas:
        # Nome de tabela só da tupla fixa acima; caminho escapado como
        # literal SQL (aspa simples duplicada) — nunca interpolação crua.
        caminho_sql = str(RAW / (nome + ".csv")).replace("'", "''")
        con.execute(
            f"CREATE TABLE {nome} AS SELECT * FROM "  # noqa: S608 — nome só da tupla fixa, caminho escapado acima
            f"read_csv_auto('{caminho_sql}', header=true)")
    con.close()

    with open(PROCESSED / "simulacoes.csv", "w", newline="",
              encoding="utf-8") as fh:
        campos = list(simulacoes[0].keys())
        w = csv.DictWriter(fh, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(simulacoes)

    hashes = {nome: hashlib.sha256((RAW / nome).read_bytes()).hexdigest()
              for nome in sorted(p.name for p in RAW.glob("*.csv"))}
    metricas = {
        "dataset": "aluguel-indice-dados",
        "versao": __version__,
        "gerado_em": gerado_em,
        "dezembro_2026_oficial": DEZEMBRO_2026,
        "agregados": agregados,
        "simulacoes": simulacoes,
        "series": dados["series.csv"],
        "projecao_nova_cesta_2027": cesta,
        "parametros": dados["parametros.csv"],
        "fontes": dados["fontes.csv"],
        "a_verificar": dados["a_verificar.csv"],
        "hashes_raw_sha256": hashes,
    }
    (PROCESSED / "metricas.json").write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True)
        + "\n", encoding="utf-8")
    return metricas
