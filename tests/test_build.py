import json
from pathlib import Path

from aluguel_indice_dados.build import build

RAIZ = Path(__file__).resolve().parents[1]


def test_build_metricas():
    m = build()
    a = m["agregados"]
    assert a["cenarios"] == 12
    assert a["linhas_oficiais"] == 3
    assert a["linhas_a_verificar_editaveis"] == 33
    assert a["exemplo_2000"]["diferenca_igpm_ipca_mensal"] == 28.80
    assert a["exemplo_2000"]["diferenca_igpm_ipca_12_meses"] == 345.60


def test_build_arquivos_gerados():
    build()
    assert (RAIZ / "data/processed/metricas.json").exists()
    assert (RAIZ / "data/processed/simulacoes.csv").exists()
    assert (RAIZ / "data/processed/aluguel.duckdb").exists()
    m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    assert m["dezembro_2026_oficial"] == {"IGP-M": 6.26, "IPCA": 4.82, "IVAR": 4.68}
    assert len(m["projecao_nova_cesta_2027"]) == 12
    assert set(m["hashes_raw_sha256"]) == {
        "series.csv",
        "cenarios.csv",
        "parametros.csv",
        "fontes.csv",
        "a_verificar.csv",
    }
