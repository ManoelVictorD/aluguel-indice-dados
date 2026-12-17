"""Testes antecipatórios (A109): metamórfico + golden."""

from aluguel_indice_dados.finance import comparar_indices, exportar_json, reajuste


def test_metamorfico_dobrar_aluguel_dobra_reajuste():
    a = reajuste(1000.0, 5.0)
    b = reajuste(2000.0, 5.0)
    assert abs(b["novo_aluguel"] - 2 * a["novo_aluguel"]) < 0.01


def test_golden_exportacao_estavel():
    comp = comparar_indices(1000.0, {"IPCA": 5.0, "IGP-M": 4.0})
    assert exportar_json(comp) == exportar_json(comp)
    assert "IPCA" in exportar_json(comp)
