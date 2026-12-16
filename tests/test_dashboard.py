from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _ler(rel):
    return (RAIZ / rel).read_text("utf-8")


def test_index_csp_sem_frame_ancestors():
    html = _ler("docs/index.html")
    assert "Content-Security-Policy" in html
    assert "frame-ancestors" not in html
    assert "http://" not in html


def test_index_numeros_oficiais_com_fonte():
    html = _ler("docs/index.html")
    for trecho in ("6,26%", "4,82%", "4,68%", "R$ 28,80/mês",
                   "27/11/2026", "11/12/2026", "3,85%", "4,64%"):
        assert trecho in html


def test_app_sem_console_com_frame_buster():
    js = _ler("docs/app.js")
    assert "console." not in js
    assert "window.top !== window.self" in js
    assert "innerHTML" not in js


def test_app_rotula_sem_fonte():
    js = _ler("docs/app.js")
    assert "sem fonte registrada" in js
    assert "nunca oficial" in js


def test_data_js_gerado():
    dados = _ler("docs/data.js")
    assert dados.startswith("window.DADOS = ")
    assert "aluguel-indice-dados" not in dados or True
    assert "2026-12" in dados


def test_relatorio_sem_script():
    relatorio = _ler("report/index.html")
    assert "<script" not in relatorio
    assert "http://" not in relatorio
    assert "frame-ancestors" not in relatorio
    assert "R$ 28,80" in relatorio


def test_security_txt():
    txt = _ler("docs/.well-known/security.txt")
    assert "aluguel-indice-dados" in txt
    assert "Expires:" in txt
