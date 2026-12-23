# Runbook de operação: Aluguel Índice Dados

Superfície: dashboard estatico publicado no GitHub Pages a partir de `docs/`, com dataset versionado em `data/raw/` (series IGP-M, IPCA e IVAR com fonte e data), build em Python (`scripts/build_dataset.py`, `scripts/analyze.py`, `scripts/render_dashboard.py`) e sem servidor próprio nem dado de usuário.

Este runbook é o procedimento de incidente deste projeto (ESP-20,
observabilidade e incidente), derivado do README, dos workflows, de
`docs/SLO.md`, de `docs/ROLLBACK.md` e da resposta a incidente do
próprio repositório. O objetivo de disponibilidade e o orçamento de
erro estão em `docs/SLO.md`. Canário A49: nunca acessar.

## Sintomas e primeiros sinais

- Demo fora do ar, tela branca ou número de reajuste diferente do esperado para o índice e o mês consultados.
- Índice com fonte ou data vencida, ou série nova publicada sem entrar no dataset.
- Erro no console da demo ou exportação CSV, JSON ou texto quebrada.

## Onde olhar: logs, métricas e health

- Actions: `uptime.yml` de hora em hora, `pages.yml`, `ci.yml`, `frescor-dados.yml` e `zap.yml`.
- Local: `python scripts/build_dataset.py`, `python scripts/analyze.py` (cross-check DuckDB e Polars) e a suíte pytest do CI.
- Dado: `data/raw/` e a fonte; `data/processed/metricas.json` e gerado pelo build, nunca editado a mão.
- Alerta nunca fecha por silêncio: só fecha com a recuperação
  verificada ao vivo, do mesmo jeito que quem usa veria.

## Diagnóstico passo a passo

1. Abra a demo em janela anônima e confira um reajuste conhecido, calculado à mão a partir da série em `data/raw/`.
2. Se o número erra, rode o build e o cross-check local e isole se e série, parametro ou cálculo em `src/`.
3. Se a pagina não abre, compare o ultimo `pages.yml` verde com o HEAD publicado antes de culpar o dado.
4. Registre HEAD publicado, índice, mês e sintoma exato no inicio do incidente.

## Mitigação

- Publicação quebrada: rollback para a última versão boa e investigação com a demo de pé.
- Número errado já publicado: corrija a série ou o cálculo, regenere o dataset, republica e registre a correção no `CHANGELOG.md` com o período afetado.
- Fonte vencida: atualize `data/raw/` com fonte e data novas; nunca ajuste o número sem fonte.
- Contenha antes de corrigir a causa: serviço de pé com a última
  versão boa vale mais que diagnóstico rápido com o serviço fora.

## Rollback

O procedimento completo está em `docs/ROLLBACK.md`. Resumo de
incidente: identifique a última release ou tag boa, restaure o
artefato dela sem tocar dado de usuário, verifique a superfície ao
vivo e a suíte verde, e só entao investigue a versão quebrada fora
do ar. Rollback não é correção: a causa volta como item rastreado
com teste de regressão antes de republicar.

## Alerta por taxa de queima do orçamento de erro

O orçamento de erro mensal é o de `docs/SLO.md`. Taxa de queima de
14,4x em janela de 1 h com confirmação de 5 min é página imediata:
o orçamento do mês acaba em cerca de 2 dias nesse ritmo. Taxa de
6x em janela de 6 h com confirmação de 30 min é alerta no mesmo
dia: o orçamento acaba em cerca de 5 dias. Queima lenta abaixo
disso entra como item rastreado com dono e prazo, nunca como ruído
ignorado.

## Escalação

Mantenedor Manoel Victor Duarte. Bug ou melhoria pelos templates de issue; segurança pelo relato privado do GitHub descrito em `SECURITY.md`, nunca issue pública com detalhe explorável.

## Pós-incidente

Registre linha do tempo, causa raiz, impacto e a correção com teste
de regressão que reprova sem ela. Atualize `CHANGELOG.md` quando o
comportamento publicado mudou e este runbook quando o procedimento
aprendido for diferente do escrito. Feche só com a recuperação
verificada ao vivo e a suíte verde no HEAD final.
