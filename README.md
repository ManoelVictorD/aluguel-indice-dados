# Aluguel Índice Dados

**Em dezembro/2026 o mesmo contrato de aluguel reajusta 6,26% pelo
IGP-M, 4,82% pelo IPCA ou 4,68% pelo IVAR. Num aluguel de R$ 2.000,
são R$ 28,80/mês de diferença entre IGP-M e IPCA. Aqui os três índices
ficam lado a lado, com fonte e data em cada número — e a nova cesta do
IPCA de 2027 entra na conta.**

Demo: https://manoelvictord.github.io/aluguel-indice-dados/

## Captura de tela

![Captura de tela da interface do projeto](tests/visual-baselines/desktop.png)

## A dor

Quem renova ou reajusta contrato decide no escuro: a calculadora da
imobiliária mostra um índice, um mês, e a notícia mostra outro. Em
dezembro/2026, o aniversário do contrato vale **6,26% pelo IGP-M**
(FGV, 27/11/2026), **4,82% pelo IPCA** (IBGE, 11/12/2026) ou **4,68%
pelo IVAR** (FGV). E a partir de janeiro/2027 a nova cesta do IPCA
eleva o peso do aluguel de 3,85% para 4,64%, entrando um mês por vez
no acumulado de 12 meses — ninguém junta as três séries com o efeito
da cesta.

Este projeto junta: série 2026 por mês de aniversário, simulação do
contrato nos três índices e projeção do efeito gradual da nova cesta,
em análise reproduzível (DuckDB + Polars), notebook e exportação.

## O que tem aqui (foto de 16/12/2026)

- **Simulador interativo** na demo: aluguel atual, mês de aniversário
  de 2026, acumulados editáveis com fonte e data rotuladas, gráfico de
  barras, diferenças par a par e exportação CSV/JSON/texto no
  navegador, sem coleta.
- **Série 2026 honesta**: só dezembro/2026 tem acumulado oficial
  registrado (IGP-M 6,26%, IPCA 4,82%, IVAR 4,68%). Janeiro a novembro
  nascem **vazios e editáveis** — a validação proíbe declarar oficial
  sem fonte e data, e proíbe valor em linha sem fonte. Nada é
  inventado como série oficial.
- **12 contratos sintéticos declarados** simulados em dezembro/2026.
- **Projeção da nova cesta**: peso efetivo do aluguel no acumulado mês
  a mês em 2027 e contribuição extra estimada, com premissa editável.
- **4 itens fora da vitrine** em `data/raw/a_verificar.csv`.

### Achados (dezembro/2026, acumulados oficiais registrados)

| Fato | Número |
|---|---|
| IGP-M acumulado 12 meses (FGV, 27/11/2026) | 6,26% |
| IPCA acumulado 12 meses (IBGE, 11/12/2026) | 4,82% |
| IVAR acumulado 12 meses (FGV) | 4,68% |
| R$ 2.000 pelo IGP-M / IPCA / IVAR | R$ 2.125,20 / R$ 2.096,40 / R$ 2.093,60 |
| Diferença IGP-M × IPCA nesse exemplo | R$ 28,80/mês · R$ 345,60/ano |
| Peso do aluguel na cesta do IPCA | 3,85% → 4,64% a partir de jan/2027 |
| Contribuição extra estimada em dez/2027 (premissa 4,68%) | +0,0370 p.p. no acumulado |

- **O índice da cláusula é dinheiro**: trocar IGP-M por IPCA ou IVAR
  na renovação vale o contrato inteiro, não um mês.
- **A cesta nova não entra de uma vez**: o acumulado de janeiro/2027
  carrega 1 mês de cesta nova em 12; o efeito cheio só aparece no
  acumulado que fecha em dezembro/2027.

## Como reproduzir

```bash
pip install -r requirements-dev.txt
python scripts/build_dataset.py   # valida, simula, gera metricas.json + DuckDB
python scripts/analyze.py         # cross-check DuckDB x Polars
python scripts/render_dashboard.py
python scripts/render_report.py
python -m pytest -q
```

Notebook executável: `notebooks/aluguel-indice-dados.ipynb`
(gerado por `scripts/make_notebook.py`).
Relatório estático sem JavaScript: `report/index.html`.
Matriz de testes: `docs/MATRIZ-TESTES.md`.

## Método

1. **Série com natureza declarada** (`data/raw/series.csv`): linha
   oficial exige valor, fonte registrada e data da fonte; mês sem
   fonte nasce vazio e editável. A validação **proíbe** série oficial
   inventada.
2. **Cálculo** (`src/aluguel_indice_dados/finance.py`): reajuste nos
   três índices, diferenças par a par, projeção gradual da cesta e
   exportação CSV/JSON/texto com neutralização de injeção de fórmula.
3. **Validação estrita** (`validate.py`): schema, cenário
   obrigatoriamente sintético, fontes com data, fuzzing do parser.
4. **Cross-engine**: agregações refeitas em DuckDB e Polars;
   divergência quebra o build. O CI reconstrói e compara com o
   `metricas.json` commitado.

## Limites (leia antes de usar)

- **Só dezembro/2026 é oficial neste dataset.** Janeiro a novembro de
  2026 estão vazios de propósito: preencha com o acumulado oficial do
  seu mês de aniversário antes de usar. Valor digitado é simulação,
  nunca oficial.
- A projeção da cesta é **modelo simplificado declarado** com premissa
  editável (variação anual assumida do aluguel), não previsão do IPCA.
- Índice, mês de aniversário, defasagem e possibilidade de troca
  valem o que está na cláusula do contrato. Não é orientação jurídica
  nem imobiliária.

## Fontes (registro em 14–16/12/2026)

| Fonte | O que sustenta aqui |
|---|---|
| FGV — IGP-M (27/11/2026) | Acumulado de 12 meses de dezembro/2026: 6,26% |
| IBGE — IPCA (11/12/2026) | Acumulado de 12 meses de dezembro/2026: 4,82% |
| FGV — IVAR | Acumulado de 12 meses de dezembro/2026: 4,68% |
| IBGE — nova cesta do IPCA | Peso do aluguel 3,85% → 4,64% a partir de janeiro/2027 |

URLs e datas em `data/raw/fontes.csv`.

## Estrutura

```
data/raw/          séries, cenários sintéticos, parâmetros, fontes, a_verificar
data/processed/    metricas.json, simulacoes.csv, aluguel.duckdb (gerado)
src/               validação, cálculo, build, relatório
scripts/           build, análise, renders, notebook (1 comando cada)
docs/              demo GitHub Pages (recibo de reajuste: musgo + marfim + terracota)
report/            relatório estático sem JS
tests/             finance, validação, build, demo, fuzz
```

## Segurança

Ver `SECURITY.md`, `THREAT-MODEL.md` e `INCIDENT-RESPONSE.md`. CI com
testes, Gitleaks (configuração que estende o padrão, trava A51),
pip-audit, CodeQL, dependency review, SBOM, zizmor, TruffleHog com
verificação, ZAP baseline, Scorecard e monitoramento de uptime —
actions fixadas por SHA com `actions.lock`.

- **Canary token (A49) plantado em 16/12/2026:** https://70mx501to7ra8awts9ogzmkcs.canarytokens.com/ — tripwire de detecção (web bug, memo conforme o repositório); se alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca acessada por nós; a trava `canary-trava` confere a presença aqui e no THREAT-MODEL sem acessar a URL.

## Licença

MIT — ver `LICENSE`.

## Como usar

```bash
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.
