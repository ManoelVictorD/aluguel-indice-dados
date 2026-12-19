#!/usr/bin/env python3
"""Gera notebooks/aluguel-indice-dados.ipynb executável (stdlib + pacote)."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s}


def code(s):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": s}


nb = {
    "cells": [
        md(
            "# Aluguel Índice Dados — análise reproduzível\n\nReajuste de dezembro/2026: IGP-M 6,26% (FGV, 27/11/2026) x IPCA 4,82% (IBGE, 11/12/2026) x IVAR 4,68% (FGV). Meses de 2026 sem fonte oficial nascem vazios e editáveis — nunca inventados."
        ),
        code(
            "import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path.cwd().parent / 'src'))\nfrom aluguel_indice_dados.finance import DEZEMBRO_2026, comparar_indices, exportar_texto\nr = comparar_indices(2000, DEZEMBRO_2026)\nprint(exportar_texto(r))"
        ),
        md(
            "## Nova cesta do IPCA em 2027\n\nPeso do aluguel de 3,85% para 4,64% a partir de janeiro/2027, entrando um mês por vez no acumulado de 12 meses (modelo simplificado declarado)."
        ),
        code(
            "from aluguel_indice_dados.finance import projecao_nova_cesta\nfor linha in projecao_nova_cesta():\n    print(linha)"
        ),
        md(
            "## Dataset completo (DuckDB + Polars)\n\nReconstrói séries, simulações sintéticas e métricas com cross-check entre as duas engines."
        ),
        code("from aluguel_indice_dados.build import build\nm = build()\nprint(m['agregados'])"),
        md(
            "## Limites\n\nSó dezembro/2026 é oficial neste dataset. Confira índice, mês de aniversário e defasagem na cláusula do contrato; a projeção da cesta é premissa editável, não previsão."
        ),
    ],
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
(RAIZ / "notebooks/aluguel-indice-dados.ipynb").write_text(
    json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
)
print("notebook gerado")
