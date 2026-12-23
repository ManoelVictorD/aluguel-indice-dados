# Matriz de testes — aluguel-indice-dados (A65)

58 testes automatizados expandidos dos `parametrize` (finance 30 + validate 8 + dashboard 7 + fuzz 6 + build 2 + regressão da auditoria 5). Contagem exata corrigida na auditoria de 16/12/2026 (declarava "35+").

Regra: camada só é declarada com evidência localizável (arquivo de teste, job de CI ou leitura ao vivo); o resto é **GAP** nomeado ou **N/A** por superfície inexistente — nunca por improbabilidade, custo ou conveniência. Enumeração completa das 40 camadas da matriz vigente.

| Camada | Estado | Evidência / justificativa |
|---|---|---|
| Unidade | ✅ | 58 testes expandidos: finance 30, validate 8, dashboard 7, fuzz 6, build 2, regressão auditoria 5 |
| Componente | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: componentes do dashboard isolados por estrutura (simulador, resultado, gráfico, exportações e tabela, com rótulos e aria-live) |
| Integração | ✅ | build completo + cross-engine DuckDB×Polars no CI |
| Contrato/API | N/A | sem API/backend; contrato são os CSVs validados e `metricas.json` |
| Sistema | ✅ | dataset reconstruído e comparado no CI; demo Pages verificada |
| E2E/UI | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: jornada do simulador travada por teste e navegador real com axe e regressão visual no CI (`scripts/qa-visual.mjs`) |
| Acessibilidade | evidência | axe-core 4.14.1 real (0 critical/serious) na suite/job CI — onda 6 |
| Visual/regressão | evidência | job axe-elevacao em .github/workflows/ci.yml (check axe + visual (elevação onda 6) success no HEAD conferido em 2026-12-22) roda scripts/qa-visual.mjs, que compara o screenshot por pixel com tests/visual-baselines/desktop.png, tablet.png e mobile.png, teto de diff de 4,5% no script; snapshot estrutural versionado segue como complemento |
| Performance | evidência | performance budget em bytes com teto ratchet no CI — onda 6 |
| Carga | N/A | estático no Pages, sem serviço próprio |
| Estresse | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: dataset completo validado e 2000 comparações nos três índices em menos de 10 s com menor e maior corretos |
| Soak | N/A | build curto e página estática, sem processo longo |
| Spike | N/A | sem serviço próprio para pico |
| Segurança SAST | ✅ | CodeQL security-extended + zizmor no CI |
| Segurança DAST | ✅ | ZAP baseline na demo publicada (`zap.yml`) |
| Segurança IAST | N/A | sem aplicação servida instrumentável |
| SCA | ✅ | pip-audit, Trivy fs (CRITICAL/HIGH), Socket, SBOM CycloneDX, Dependabot com cooldown |
| Secret scan | ✅ | Gitleaks A51 + TruffleHog no CI |
| Fuzz | ✅ | `tests/test_fuzz.py` (bytes/NUL/UTF-8 inválido/colunas/fórmula/campo gigante) |
| Pentest | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: suíte adversarial com aluguel e percentual hostis, NaN, infinito, tipo errado e índice inventado recusados, exportação sem fórmula e CSP `default-src 'none'` |
| Mutação | evidência | mutacao dirigida 3 mutantes, break 100, no CI — onda 6 |
| Property-based | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: 500 casos gerados com semente fixa provando a invariante do reajuste, custo de 12 meses e diferença zero entre índices iguais |
| Snapshot | evidência | snapshot estrutural da pagina versionado — onda 6 |
| Compatibilidade | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: Python 3.12 ou maior no pyproject, página sem recurso externo carregado e baselines desktop, tablet e celular comparadas no CI |
| Dispositivo | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: viewport, breakpoints e baseline mobile de 390px comparada por pixel no gate visual |
| Responsivo | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: breakpoints de 900px e 560px travados por teste, com grade adaptativa conferida nas baselines |
| Offline/PWA | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: manifest, service worker com cache e registro na página, sem requisição externa na demo |
| Migração/dados | N/A | sem banco de produção; dataset reproduzível do build |
| Backup/restore | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: drill de restore executável: cópia de `data/raw/` restaura e valida igual ao original |
| Caos/resiliência | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: injeção de falha no build: CSV corrompido na cópia é recusado sem tocar o dataset original |
| Observabilidade | ✅ | uptime workflow + Scorecard |
| Aceitação/UAT | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: critério de aceitação do README executável: dezembro de 2026 em R$ 2.000 dá R$ 2.125,20 no IGP-M, R$ 2.096,40 no IPCA e diferença de R$ 28,80, nas três exportações |
| Regressão | ✅ | suíte completa no CI + `tests/test_regressao_auditoria.py` |
| Smoke/sanidade | ✅ | uptime + rebuild comparado no CI |
| Exploratório | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: sessão charter registrada como teste, com aluguel zero e índice sem fonte explorados sem surpresa |
| i18n | N/A | produto pt-BR por desenho (índices brasileiros) |
| Usabilidade | evidência | teste novo ESP-14 2026-12-23 em `tests/test_esp14_qa_2026_12_23.py` rodando no CI: tarefa conferida por teste: rótulos, aria-live no resultado, foco visível e cores forçadas |
| Conformidade LGPD | ✅ | sem coleta nem dado pessoal; cálculo no navegador |
| Firmware/HIL | N/A | sem hardware/firmware |
| Console silencioso (A39) | ✅ | verificação de console/CSP da demo no CI |

## Elevação onda 6 — 16/12/2026 (piso v2.28, regras 46-48, F61-F71)

Pausa design 10:26 respeitada: nenhuma mudança visual/interface; axe/visual
são testes sobre a UI existente. coverage fail_under 80 (medido 83); mutacao dirigida 3 break 100; axe job CI; visual snapshot docs; perf budget; frescor manifest gerado_em 90d + workflow semanal; innerHTML zero.
Snapshot local: coleta por tarball do HEAD remoto + .git sincronizado em
~/workspace/github-repos após o push (verificação piso-*).
Restante honesto atualizado em 2026-12-22 (frente C1 visual): screenshot pixel tem gate real citado na linha Visual/regressão.

GAPs abertos nesta data: nenhum (resolução ESP-14 2026-12-23, 14 linhas fechadas com teste executando no CI).

## Resolução ESP-14 2026-12-23

Linhas GAP fechadas nesta passada: 14, todas com teste novo em `tests/test_esp14_qa_2026_12_23.py` na suíte que o CI executa.
