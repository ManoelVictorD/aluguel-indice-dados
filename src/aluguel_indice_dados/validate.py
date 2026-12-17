"""Validação estrita dos CSVs de entrada (fuzz-friendly).

Trava central do projeto: linha de série só pode se declarar "oficial"
com valor, fonte registrada e data da fonte. Mês sem fonte nasce
"a_verificar_editavel" e vazio — é proibido inventar série oficial.
"""
from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path

from .finance import INDICES

MAX_LINHAS = 100_000
MAX_CAMPO = 2_000


class ErroValidacao(ValueError):
    pass


def ler_csv(caminho: Path, colunas: list[str]) -> list[dict]:
    # Teto conferido ANTES de carregar (stat + leitura limitada).
    if caminho.stat().st_size > 5_000_000:
        raise ErroValidacao(f"{caminho.name}: arquivo grande demais")
    with caminho.open("rb") as arquivo:
        texto = arquivo.read(5_000_001)
    if len(texto) > 5_000_000:
        raise ErroValidacao(f"{caminho.name}: arquivo grande demais")
    try:
        decodificado = texto.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ErroValidacao(f"{caminho.name}: não é UTF-8") from exc
    if "\x00" in decodificado:
        raise ErroValidacao(f"{caminho.name}: contém NUL")
    leitor = csv.DictReader(decodificado.splitlines())
    if leitor.fieldnames != colunas:
        raise ErroValidacao(
            f"{caminho.name}: cabeçalho {leitor.fieldnames} != {colunas}")
    linhas = []
    for i, linha in enumerate(leitor, start=2):
        if i > MAX_LINHAS:
            raise ErroValidacao(f"{caminho.name}: linhas demais")
        if None in linha:
            raise ErroValidacao(f"{caminho.name}:{i}: colunas excedentes")
        for _chave, valor in linha.items():
            if not isinstance(valor, str) or len(valor) > MAX_CAMPO:
                raise ErroValidacao(f"{caminho.name}:{i}: campo inválido")
            aparado = valor.strip()
            if aparado[:1] in ("=", "+", "@") or (
                    aparado[:1] == "-"
                    and not re.fullmatch(r"-\d+(\.\d+)?", aparado)):
                raise ErroValidacao(f"{caminho.name}:{i}: fórmula suspeita")
        linhas.append({k: v.strip() for k, v in linha.items()})
    return linhas


def _data(valor: str, ctx: str) -> date:
    try:
        return date.fromisoformat(valor)
    except ValueError as exc:
        raise ErroValidacao(f"{ctx}: data inválida {valor!r}") from exc


def _numero(valor: str, ctx: str, minimo: float, maximo: float) -> float:
    try:
        numero = float(valor)
    except ValueError as exc:
        raise ErroValidacao(f"{ctx}: não numérico {valor!r}") from exc
    if not minimo <= numero <= maximo:
        raise ErroValidacao(f"{ctx}: fora de [{minimo}, {maximo}]: {numero}")
    return numero


def validar_fontes(linhas: list[dict]) -> dict[str, dict]:
    fontes = {}
    for linha in linhas:
        fid = linha["fonte_id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", fid):
            raise ErroValidacao(f"fonte_id inválido: {fid!r}")
        if fid in fontes:
            raise ErroValidacao(f"fonte duplicada: {fid}")
        if linha["url"] and not linha["url"].startswith("https://"):
            raise ErroValidacao(f"{fid}: URL não é https")
        _data(linha["data_acesso"], fid)
        if linha["tipo"] not in {"oficial", "premissa_aprovada",
                                 "referencia_geral"}:
            raise ErroValidacao(f"{fid}: tipo inválido {linha['tipo']!r}")
        fontes[fid] = linha
    if not fontes:
        raise ErroValidacao("nenhuma fonte")
    return fontes


def validar_series(linhas: list[dict], fontes: dict) -> list[dict]:
    vistos = set()
    for linha in linhas:
        chave = (linha["mes_aniversario"], linha["indice"])
        if chave in vistos:
            raise ErroValidacao(f"série duplicada: {chave}")
        vistos.add(chave)
        if not re.fullmatch(r"2026-(0[1-9]|1[0-2])",
                            linha["mes_aniversario"]):
            raise ErroValidacao(f"mês inválido: {linha['mes_aniversario']!r}")
        if linha["indice"] not in INDICES:
            raise ErroValidacao(f"índice inválido: {linha['indice']!r}")
        if not linha["obs"]:
            raise ErroValidacao(f"{chave}: sem observação")
        if linha["natureza"] == "oficial":
            # Oficial exige valor + fonte registrada + data da fonte.
            _numero(linha["acumulado_12m_pct"], str(chave), -50, 200)
            if linha["fonte_id"] not in fontes:
                raise ErroValidacao(f"{chave}: oficial sem fonte registrada")
            if fontes[linha["fonte_id"]]["tipo"] != "oficial":
                raise ErroValidacao(f"{chave}: fonte não é oficial")
            _data(linha["data_fonte"], str(chave))
        elif linha["natureza"] == "a_verificar_editavel":
            if linha["acumulado_12m_pct"] or linha["fonte_id"] \
                    or linha["data_fonte"]:
                raise ErroValidacao(
                    f"{chave}: mês sem fonte tem que nascer vazio — "
                    "valor digitado nunca vira série oficial")
        else:
            raise ErroValidacao(
                f"{chave}: natureza {linha['natureza']!r} proibida")
    esperado = {(f"2026-{m:02d}", i) for m in range(1, 13) for i in INDICES}
    if vistos != esperado:
        raise ErroValidacao("grade 2026 incompleta: 12 meses x 3 índices")
    oficiais = [linha for linha in linhas if linha["natureza"] == "oficial"]
    if {(linha["mes_aniversario"], linha["indice"]) for linha in oficiais} != {
            ("2026-12", i) for i in INDICES}:
        raise ErroValidacao(
            "só dezembro/2026 tem acumulado oficial registrado neste dataset")
    return linhas


def validar_parametros(linhas: list[dict], fontes: dict) -> list[dict]:
    vistos = set()
    for linha in linhas:
        nome = linha["parametro"]
        if nome in vistos:
            raise ErroValidacao(f"parâmetro duplicado: {nome}")
        vistos.add(nome)
        if linha["natureza"] not in {"oficial", "estimativa_editavel"}:
            raise ErroValidacao(f"{nome}: natureza inválida")
        if linha["fonte_id"] not in fontes:
            raise ErroValidacao(f"{nome}: fonte desconhecida")
        if linha["natureza"] == "oficial" and \
                fontes[linha["fonte_id"]]["tipo"] != "oficial":
            raise ErroValidacao(f"{nome}: oficial sem fonte oficial")
        if not linha["obs"]:
            raise ErroValidacao(f"{nome}: sem observação")
    obrigatorios = {"peso_aluguel_cesta_atual_pct",
                    "peso_aluguel_nova_cesta_pct", "vigencia_nova_cesta",
                    "aluguel_exemplo",
                    "variacao_aluguel_anual_assumida_pct"}
    if not obrigatorios <= vistos:
        raise ErroValidacao(
            f"parâmetros obrigatórios faltando: {obrigatorios - vistos}")
    return linhas


def validar_cenarios(linhas: list[dict]) -> list[dict]:
    rotulos = set()
    for linha in linhas:
        if linha["rotulo"] in rotulos:
            raise ErroValidacao(f"cenário duplicado: {linha['rotulo']}")
        rotulos.add(linha["rotulo"])
        if linha["natureza"] != "sintetico":
            raise ErroValidacao("cenário sem declaração de sintético")
        if linha["mes_aniversario"] != "2026-12":
            raise ErroValidacao(
                "cenário só no mês com acumulado oficial (2026-12)")
        _numero(linha["aluguel_mensal"], "cenario", 0, 10_000_000)
    if len(linhas) < 10:
        raise ErroValidacao("grade de cenários pequena demais")
    return linhas


def validar_a_verificar(linhas: list[dict], fontes: dict) -> list[dict]:
    for linha in linhas:
        if linha["fonte_consultada"] not in fontes:
            raise ErroValidacao(f"{linha['item']}: fonte desconhecida")
        if not linha["motivo"] or not linha["status"]:
            raise ErroValidacao(f"{linha['item']}: sem motivo/status")
        _data(linha["data_consulta"], linha["item"])
    return linhas


COLUNAS = {
    "fontes.csv": ["fonte_id", "titulo", "editor", "url",
                   "data_acesso", "tipo"],
    "series.csv": ["mes_aniversario", "indice", "acumulado_12m_pct",
                   "natureza", "fonte_id", "data_fonte", "obs"],
    "parametros.csv": ["parametro", "valor", "natureza", "fonte_id", "obs"],
    "cenarios.csv": ["rotulo", "aluguel_mensal", "mes_aniversario",
                     "natureza"],
    "a_verificar.csv": ["item", "status", "motivo", "fonte_consultada",
                        "data_consulta"],
}


def validar_tudo(raw: Path) -> dict:
    dados: dict = {nome: ler_csv(raw / nome, cols) for nome, cols in COLUNAS.items()}
    fontes = validar_fontes(dados["fontes.csv"])
    validar_series(dados["series.csv"], fontes)
    validar_parametros(dados["parametros.csv"], fontes)
    validar_cenarios(dados["cenarios.csv"])
    validar_a_verificar(dados["a_verificar.csv"], fontes)
    dados["fontes_dict"] = fontes
    return dados
