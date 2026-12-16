import random
import string
from pathlib import Path

import pytest

from aluguel_indice_dados.validate import ErroValidacao, ler_csv

COLUNAS = ["a", "b"]


def _tentar(tmp_path, conteudo: bytes):
    p = tmp_path / "x.csv"
    p.write_bytes(conteudo)
    try:
        return ler_csv(p, COLUNAS)
    except ErroValidacao:
        return None


def test_fuzz_bytes_aleatorios(tmp_path):
    rng = random.Random(42)
    for _ in range(60):
        conteudo = bytes(rng.randrange(256) for _ in range(rng.randrange(200)))
        _tentar(tmp_path, conteudo)  # nunca quebra fora de ErroValidacao


def test_fuzz_nul_e_utf8_invalido(tmp_path):
    assert _tentar(tmp_path, b"a,b\n1,\x002\n") is None
    assert _tentar(tmp_path, b"a,b\n\xff\xfe,2\n") is None


def test_fuzz_colunas_excedentes(tmp_path):
    assert _tentar(tmp_path, b"a,b\n1,2,3\n") is None


def test_fuzz_formulas(tmp_path):
    for formula in ("=cmd", "+cmd", "@cmd", "-cmd"):
        assert _tentar(tmp_path, f"a,b\n{formula},2\n".encode()) is None


def test_fuzz_campo_gigante(tmp_path):
    gigante = "x" * 5000
    assert _tentar(tmp_path, f"a,b\n{gigante},2\n".encode()) is None


def test_fuzz_texto_valido_passa(tmp_path):
    rng = random.Random(7)
    linhas = ["a,b"]
    for _ in range(20):
        a = "".join(rng.choice(string.ascii_lowercase) for _ in range(6))
        linhas.append(f"{a},{rng.randrange(100)}")
    resultado = _tentar(tmp_path, ("\n".join(linhas) + "\n").encode())
    assert resultado is not None and len(resultado) == 20
