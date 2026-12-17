import json

import pytest

from aluguel_indice_dados.finance import (
    DEZEMBRO_2026,
    comparar_indices,
    exportar_csv,
    exportar_json,
    exportar_texto,
    projecao_nova_cesta,
    reajuste,
)


def test_exemplo_2000_igpm():
    assert reajuste(2000, 6.26)["novo_aluguel"] == 2125.20


def test_exemplo_2000_ipca():
    assert reajuste(2000, 4.82)["novo_aluguel"] == 2096.40


def test_exemplo_2000_ivar():
    assert reajuste(2000, 4.68)["novo_aluguel"] == 2093.60


def test_diferenca_igpm_ipca_2880():
    comp = comparar_indices(2000, DEZEMBRO_2026)
    d = comp["diferencas"]["IGP-M - IPCA"]
    assert d["diferenca_mensal"] == 28.80
    assert d["diferenca_12_meses"] == 345.60
    assert d["diferenca_pp"] == 1.44


def test_menor_e_maior_dezembro():
    comp = comparar_indices(2000, DEZEMBRO_2026)
    assert comp["menor_indice"] == "IVAR"
    assert comp["maior_indice"] == "IGP-M"


def test_custo_12_meses():
    r = reajuste(2000, 6.26)
    assert r["custo_12_meses"] == 25502.40
    assert r["aumento_12_meses"] == 1502.40


def test_indice_sem_valor_fica_none():
    comp = comparar_indices(2000, {"IGP-M": 6.26})
    assert comp["por_indice"]["IPCA"] is None
    assert comp["por_indice"]["IVAR"] is None
    assert comp["diferencas"] == {}


def test_indice_desconhecido_rejeitado():
    with pytest.raises(ValueError):
        comparar_indices(2000, {"IGP-DI": 5.0})


@pytest.mark.parametrize("valor", [-1, 10_000_001, float("nan"),
                                   float("inf"), "2000", True, None])
def test_aluguel_invalido_rejeitado(valor):
    with pytest.raises(ValueError):
        reajuste(valor, 6.26)


@pytest.mark.parametrize("pct", [-51, 201, float("nan"), "6.26"])
def test_percentual_invalido_rejeitado(pct):
    with pytest.raises(ValueError):
        reajuste(2000, pct)


def test_reajuste_negativo():
    assert reajuste(2000, -2.0)["novo_aluguel"] == 1960.00


def test_cesta_janeiro_um_mes_novo():
    jan = projecao_nova_cesta()[0]
    assert jan["mes"] == "2027-01"
    assert jan["meses_cesta_nova_no_acumulado"] == 1
    assert jan["peso_efetivo_aluguel_pct"] == pytest.approx(
        (11 * 3.85 + 4.64) / 12, abs=1e-4)


def test_cesta_dezembro_tudo_novo():
    dez = projecao_nova_cesta()[-1]
    assert dez["meses_cesta_nova_no_acumulado"] == 12
    assert dez["peso_efetivo_aluguel_pct"] == 4.64


def test_cesta_peso_cresce_mes_a_mes():
    pesos = [m["peso_efetivo_aluguel_pct"] for m in projecao_nova_cesta()]
    assert pesos == sorted(pesos)
    assert len(set(pesos)) == 12


def test_cesta_contribuicao_extra_dezembro():
    dez = projecao_nova_cesta(4.68)[-1]
    assert dez["contribuicao_extra_pp"] == pytest.approx(
        0.79 / 100 * 4.68, abs=1e-4)


def test_cesta_variacao_zero_sem_extra():
    assert all(m["contribuicao_extra_pp"] == 0
               for m in projecao_nova_cesta(0))


def test_exportar_csv_contem_exemplo():
    csv_texto = exportar_csv(comparar_indices(2000, DEZEMBRO_2026))
    assert "2026-12,IGP-M,6.26,2000.0,125.2,2125.2,25502.4" in csv_texto


def test_exportar_csv_sem_fonte_rotulado():
    csv_texto = exportar_csv(comparar_indices(2000, {"IGP-M": 6.26}),
                             mes_aniversario="2026-06")
    assert "sem fonte registrada" in csv_texto


def test_exportar_csv_neutraliza_formula():
    csv_texto = exportar_csv(comparar_indices(2000, DEZEMBRO_2026),
                             mes_aniversario="=cmd")
    assert "'=cmd" in csv_texto


def test_exportar_json_valido():
    dados = json.loads(exportar_json(comparar_indices(2000, DEZEMBRO_2026)))
    assert dados["mes_aniversario"] == "2026-12"
    assert dados["por_indice"]["IVAR"]["novo_aluguel"] == 2093.60


def test_exportar_texto_exemplo():
    texto = exportar_texto(comparar_indices(2000, DEZEMBRO_2026))
    assert "R$ 28,80/mês" in texto
    assert "cláusula do contrato" in texto
