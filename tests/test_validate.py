import shutil
from pathlib import Path

import pytest

from aluguel_indice_dados.validate import ErroValidacao, validar_tudo

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture()
def raw(tmp_path):
    destino = tmp_path / "raw"
    shutil.copytree(RAIZ / "data/raw", destino)
    return destino


def _trocar(raw, arquivo, velho, novo):
    p = raw / arquivo
    texto = p.read_text("utf-8")
    assert velho in texto
    p.write_text(texto.replace(velho, novo, 1), encoding="utf-8")


def test_dataset_valido(raw):
    dados = validar_tudo(raw)
    assert len(dados["series.csv"]) == 36
    oficiais = [linha for linha in dados["series.csv"] if linha["natureza"] == "oficial"]
    assert len(oficiais) == 3


def test_oficial_sem_fonte_rejeitado(raw):
    _trocar(raw, "series.csv", "fgv-igpm-dez-2026", "")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_valor_inventado_sem_fonte_rejeitado(raw):
    _trocar(raw, "series.csv", "2026-01,IGP-M,,a_verificar_editavel",
            "2026-01,IGP-M,5.55,a_verificar_editavel")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_mes_extra_oficial_rejeitado(raw):
    _trocar(raw, "series.csv",
            "2026-11,IPCA,,a_verificar_editavel,,,",
            "2026-11,IPCA,4.50,oficial,ibge-ipca-dez-2026,2026-12-11,")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_fonte_http_rejeitada(raw):
    _trocar(raw, "fontes.csv", "https://portal.fgv.br/",
            "http://portal.fgv.br/")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_cenario_nao_sintetico_rejeitado(raw):
    _trocar(raw, "cenarios.csv", ",sintetico", ",real")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_cenario_fora_de_dezembro_rejeitado(raw):
    _trocar(raw, "cenarios.csv", "2026-12,sintetico", "2026-06,sintetico")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_formula_em_csv_rejeitada(raw):
    _trocar(raw, "cenarios.csv", "aluguel-1200", "=cmd")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)
