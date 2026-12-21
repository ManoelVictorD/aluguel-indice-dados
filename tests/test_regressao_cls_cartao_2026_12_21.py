"""Regressão 2026-12-21 (AUD-04): CLS 0,209/0,411 porque resultado,
gráficos e tabelas nasciam pelo JS sem reserva e o aviso de carregando
era removido do fluxo, deslocando o cartão visível."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CSS = (RAIZ / "docs/styles.css").read_text(encoding="utf-8")


def test_carregando_em_overlay_fixo_remover_nao_desloca():
    assert ".estado-carregando{position:fixed;" in CSS


def test_blocos_que_nascem_pelo_js_tem_altura_reservada():
    for sel in ("#natureza-mes{", ".indice small{", "#resultado{"):
        assert sel in CSS and "min-height" in CSS.split(sel, 1)[1].split("}", 1)[0], sel


def test_graficos_reservam_proporcao_do_svg():
    assert "#grafico{aspect-ratio:12/5}" in CSS
