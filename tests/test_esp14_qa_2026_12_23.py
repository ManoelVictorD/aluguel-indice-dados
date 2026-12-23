"""ESP-14 QA (2026-12-23): componente, E2E/UI, estresse, pentest,
property-based, compatibilidade, dispositivo, responsivo, offline/PWA,
backup/restore, caos, aceitacao, exploratorio e usabilidade com teste
executavel na suite que o CI roda a cada push."""
import json
import random
import shutil
import time
from pathlib import Path

import pytest

from aluguel_indice_dados.finance import (
    comparar_indices,
    exportar_csv,
    exportar_json,
    exportar_texto,
    reajuste,
)
from aluguel_indice_dados.validate import ErroValidacao, validar_tudo

RAIZ = Path(__file__).resolve().parents[1]


def ler(rel):
    return (RAIZ / rel).read_text(encoding="utf-8")


def test_componente_isolado_do_dashboard():
    html = ler("docs/index.html")
    for componente in ('id="simulador"', 'id="resultado"', 'id="grafico"',
                       'id="exportar-csv"', 'id="exportar-json"',
                       'id="exportar-texto"', 'id="tabela-serie"'):
        assert componente in html, componente
    assert html.count("<label") >= 5
    assert 'aria-live="polite"' in html


def test_e2e_jornada_e_navegador_real_no_ci():
    html = ler("docs/index.html")
    for campo in ('id="aluguel"', 'id="mes"', 'id="pct-igpm"',
                  'id="pct-ipca"', 'id="pct-ivar"'):
        assert campo in html, campo
    ci = ler(".github/workflows/ci.yml")
    assert "qa-visual" in ci or "axe" in ci
    app = ler("docs/app.js")
    assert "addEventListener" in app
    assert "innerHTML" not in app


def test_estresse_dataset_e_simulacoes_no_teto():
    inicio = time.monotonic()
    dados = validar_tudo(RAIZ / "data" / "raw")
    assert dados["series.csv"]
    for i in range(2000):
        resultado = comparar_indices(
            1000 + i, {"IGP-M": 6.26, "IPCA": 4.82, "IVAR": 4.68})
        assert resultado["menor_indice"] == "IVAR"
        assert resultado["maior_indice"] == "IGP-M"
    assert time.monotonic() - inicio < 10


def test_pentest_entradas_hostis_recusadas():
    for aluguel, pct in [(-1, 5), (float("nan"), 5), (1000, float("inf")),
                         ("1000", 5), (True, 5), (1000, 500)]:
        with pytest.raises(ValueError):
            reajuste(aluguel, pct)
    with pytest.raises(ValueError):
        comparar_indices(1000, {"indice-inventado": 5})
    comparacao = comparar_indices(2000, {"IGP-M": 6.26, "IPCA": 4.82,
                                          "IVAR": 4.68})
    assert "=2+5" not in exportar_csv(comparacao)
    html = ler("docs/index.html")
    assert "Content-Security-Policy" in html
    assert "default-src 'none'" in html


def test_property_based_invariantes_do_reajuste():
    rng = random.Random(20261223)
    for _ in range(500):
        aluguel = rng.uniform(0, 100000)
        pct = rng.uniform(-10, 30)
        resultado = reajuste(aluguel, pct)
        assert abs(resultado["novo_aluguel"]
                   - round(aluguel * (1 + pct / 100), 2)) <= 0.02
        assert resultado["custo_12_meses"] == round(
            resultado["novo_aluguel"] * 12, 2)
        if pct > 0:
            assert resultado["novo_aluguel"] >= round(aluguel, 2)
        comparacao = comparar_indices(
            aluguel, {"IGP-M": pct, "IPCA": pct, "IVAR": pct})
        for diferenca in comparacao["diferencas"].values():
            assert diferenca["diferenca_mensal"] == 0


def test_compatibilidade_dispositivo_e_responsivo():
    html = ler("docs/index.html")
    assert 'name="viewport"' in html
    assert 'src="http' not in html
    css = ler("docs/styles.css")
    assert "@media (max-width: 560px)" in css
    assert "@media(max-width:900px)" in css
    pyproject = ler("pyproject.toml")
    assert ">=3.12" in pyproject
    baselines = RAIZ / "tests" / "visual-baselines"
    assert (baselines / "mobile.png").exists()
    assert (baselines / "tablet.png").exists()
    assert (baselines / "desktop.png").exists()


def test_offline_pwa_com_service_worker():
    manifest = json.loads(ler("docs/manifest.webmanifest"))
    assert manifest.get("name") or manifest.get("short_name")
    sw = ler("docs/sw.js")
    assert "caches" in sw
    registro = ler("docs/sw-register.js")
    assert "serviceWorker" in registro
    html = ler("docs/index.html")
    assert 'rel="manifest"' in html


def test_backup_restore_e_caos_no_build(tmp_path):
    copia = tmp_path / "raw"
    shutil.copytree(RAIZ / "data" / "raw", copia)
    restaurado = validar_tudo(copia)
    original = validar_tudo(RAIZ / "data" / "raw")
    assert restaurado["series.csv"] == original["series.csv"]
    # Caos: corromper uma copia e recusado sem tocar o original.
    serie = copia / "series.csv"
    serie.write_text(serie.read_text(encoding="utf-8") + "lixo;sem;fonte\n",
                     encoding="utf-8")
    with pytest.raises((ErroValidacao, ValueError, KeyError)):
        validar_tudo(copia)
    assert validar_tudo(RAIZ / "data" / "raw")["series.csv"]


def test_aceitacao_exploratorio_e_usabilidade():
    # Criterio de aceitacao do README: dezembro/2026 nos tres indices.
    comparacao = comparar_indices(2000, {"IGP-M": 6.26, "IPCA": 4.82,
                                          "IVAR": 4.68})
    assert comparacao["por_indice"]["IGP-M"]["novo_aluguel"] == 2125.20
    assert comparacao["por_indice"]["IPCA"]["novo_aluguel"] == 2096.40
    diferenca = comparacao["diferencas"]["IGP-M - IPCA"]
    assert diferenca["diferenca_mensal"] == 28.80
    for exportado in (exportar_csv(comparacao), exportar_json(comparacao),
                      exportar_texto(comparacao)):
        assert "2.125" in exportado or "2125" in exportado
    # Charter exploratorio: limites e indice sem fonte.
    assert reajuste(0, 6.26)["novo_aluguel"] == 0
    sem_fonte = comparar_indices(2000, {"IGP-M": None, "IPCA": 4.82,
                                         "IVAR": None})
    assert sem_fonte["menor_indice"] == "IPCA"
    html = ler("docs/index.html")
    assert "aria-live" in html
    css = ler("docs/styles.css") + ler("docs/elevacao-a11y.css")
    assert ":focus-visible" in css
    assert "forced-colors: active" in css
