"""Regressões da auditoria quíntupla de 16/12/2026 (frente D)."""

import base64
import hashlib
import re
from pathlib import Path

import pytest

from aluguel_indice_dados.validate import ErroValidacao, ler_csv

RAIZ = Path(__file__).resolve().parents[1]


def test_formula_com_espaco_lider_rejeitada(tmp_path):
    arquivo = tmp_path / "x.csv"
    arquivo.write_text("a,b\n =cmd,1\n", encoding="utf-8")
    with pytest.raises(ErroValidacao, match="fórmula suspeita"):
        ler_csv(arquivo, ["a", "b"])


def test_teto_antes_de_carregar(tmp_path):
    arquivo = tmp_path / "grande.csv"
    with arquivo.open("wb") as f:
        f.truncate(6_000_000)
    with pytest.raises(ErroValidacao, match="grande demais"):
        ler_csv(arquivo, ["a"])


def test_dependencias_dev_jupyter_pinadas():
    for nome in ("requirements-dev.txt", "pyproject.toml"):
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        for pacote in ("nbformat", "nbconvert", "ipykernel", "jupyter_client"):
            assert re.search(rf"{pacote}==\d", texto), (nome, pacote)


def test_python_pinado_e_trivy_no_ci():
    assert (RAIZ / ".python-version").read_text().strip() == "3.12.16"
    ci = (RAIZ / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert 'python-version: "3.12.16"' in ci and 'python-version: "3.12"' not in ci
    assert "aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25" in ci
    lock = (RAIZ / ".github/workflows/actions.lock").read_text(encoding="utf-8")
    assert "aquasecurity/trivy-action@ed142fd" in lock
    assert "aquasecurity/setup-trivy@3fb12ec" in lock


def test_report_csp_sem_unsafe_inline_hash_confere():
    doc = (RAIZ / "report/index.html").read_text(encoding="utf-8")
    assert "unsafe-inline" not in doc
    estilo = re.search(r"<style>(.*?)</style>", doc, re.S).group(1)
    esperado = base64.b64encode(hashlib.sha256(estilo.encode()).digest()).decode()
    assert f"style-src 'sha256-{esperado}'" in doc
