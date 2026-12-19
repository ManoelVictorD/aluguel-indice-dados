#!/usr/bin/env python3
"""Cross-engine DuckDB x Polars sobre metricas.json."""

import json
from pathlib import Path

import duckdb
import polars as pl

RAIZ = Path(__file__).resolve().parents[1]
m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
df = pl.DataFrame(m["simulacoes"])
con = duckdb.connect(":memory:")
con.register("sim", df.to_arrow())
top = con.execute(
    "SELECT rotulo, diferenca_igpm_ipca_mensal FROM sim ORDER BY diferenca_igpm_ipca_mensal DESC LIMIT 3"
).fetchall()
print("Maiores diferenças IGP-M x IPCA (DuckDB):", top)
print("Mediana da diferença mensal (Polars):", df["diferenca_igpm_ipca_mensal"].median())
assert top[0][1] == m["agregados"]["maior_diferenca_igpm_ipca_mensal"]
print("cross-engine OK")
