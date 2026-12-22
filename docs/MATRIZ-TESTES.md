# Matriz de testes — aluguel-indice-dados (A65)

58 testes automatizados expandidos dos `parametrize` (finance 30 + validate 8 + dashboard 7 + fuzz 6 + build 2 + regressão da auditoria 5). Contagem exata corrigida na auditoria de 16/12/2026 (declarava "35+").

Regra: camada só é declarada com evidência localizável (arquivo de teste, job de CI ou leitura ao vivo); o resto é **GAP** nomeado ou **N/A** por superfície inexistente — nunca por improbabilidade, custo ou conveniência. Enumeração completa das 40 camadas da matriz vigente.

| Camada | Estado | Evidência / justificativa |
|---|---|---|
| Unidade | ✅ | 58 testes expandidos: finance 30, validate 8, dashboard 7, fuzz 6, build 2, regressão auditoria 5 |
| Componente | GAP nomeado | dashboard sem teste de componente isolado — dono: mantenedor |
| Integração | ✅ | build completo + cross-engine DuckDB×Polars no CI |
| Contrato/API | N/A | sem API/backend; contrato são os CSVs validados e `metricas.json` |
| Sistema | ✅ | dataset reconstruído e comparado no CI; demo Pages verificada |
| E2E/UI | GAP nomeado | demo verificada (200/CSP/console) sem E2E de navegador automatizado — dono: mantenedor |
| Acessibilidade | evidência | axe-core 4.14.1 real (0 critical/serious) na suite/job CI — onda 6 |
| Visual/regressão | evidência | job axe-elevacao em .github/workflows/ci.yml (check axe + visual (elevação onda 6) success no HEAD conferido em 2026-12-22) roda scripts/qa-visual.mjs, que compara o screenshot por pixel com tests/visual-baselines/desktop.png, tablet.png e mobile.png, teto de diff de 4,5% no script; snapshot estrutural versionado segue como complemento |
| Performance | evidência | performance budget em bytes com teto ratchet no CI — onda 6 |
| Carga | N/A | estático no Pages, sem serviço próprio |
| Estresse | GAP nomeado | tetos de CSV testados; sem estresse do build com dataset máximo |
| Soak | N/A | build curto e página estática, sem processo longo |
| Spike | N/A | sem serviço próprio para pico |
| Segurança SAST | ✅ | CodeQL security-extended + zizmor no CI |
| Segurança DAST | ✅ | ZAP baseline na demo publicada (`zap.yml`) |
| Segurança IAST | N/A | sem aplicação servida instrumentável |
| SCA | ✅ | pip-audit, Trivy fs (CRITICAL/HIGH), Socket, SBOM CycloneDX, Dependabot com cooldown |
| Secret scan | ✅ | Gitleaks A51 + TruffleHog no CI |
| Fuzz | ✅ | `tests/test_fuzz.py` (bytes/NUL/UTF-8 inválido/colunas/fórmula/campo gigante) |
| Pentest | GAP nomeado | sem pentest dedicado; auditoria adversarial A54 registrada no THREAT-MODEL |
| Mutação | evidência | mutacao dirigida 3 mutantes, break 100, no CI — onda 6 |
| Property-based | GAP nomeado | invariantes em finance por casos dirigidos; sem Hypothesis — dono: mantenedor |
| Snapshot | evidência | snapshot estrutural da pagina versionado — onda 6 |
| Compatibilidade | GAP nomeado | Python 3.12.16 pinado; HTML/CSS/JS puro sem matriz de navegadores |
| Dispositivo | GAP nomeado | sem teste em dispositivo real |
| Responsivo | GAP nomeado | grade adaptativa sem teste de breakpoint automatizado |
| Offline/PWA | GAP nomeado | sem PWA/service worker; sem requisição externa na demo |
| Migração/dados | N/A | sem banco de produção; dataset reproduzível do build |
| Backup/restore | GAP nomeado | sem drill de restore; dataset regenerável dos CSVs versionados |
| Caos/resiliência | GAP nomeado | sem injeção de falha no build |
| Observabilidade | ✅ | uptime workflow + Scorecard |
| Aceitação/UAT | GAP nomeado | sem UAT formal; exportações CSV/JSON/texto testadas |
| Regressão | ✅ | suíte completa no CI + `tests/test_regressao_auditoria.py` |
| Smoke/sanidade | ✅ | uptime + rebuild comparado no CI |
| Exploratório | GAP nomeado | sem sessão charter registrada |
| i18n | N/A | produto pt-BR por desenho (índices brasileiros) |
| Usabilidade | GAP nomeado | sem teste com usuário |
| Conformidade LGPD | ✅ | sem coleta nem dado pessoal; cálculo no navegador |
| Firmware/HIL | N/A | sem hardware/firmware |
| Console silencioso (A39) | ✅ | verificação de console/CSP da demo no CI |

## Elevação onda 6 — 16/12/2026 (piso v2.28, regras 46-48, F61-F71)

Pausa design 10:26 respeitada: nenhuma mudança visual/interface; axe/visual
são testes sobre a UI existente. coverage fail_under 80 (medido 83); mutacao dirigida 3 break 100; axe job CI; visual snapshot docs; perf budget; frescor manifest gerado_em 90d + workflow semanal; innerHTML zero.
Snapshot local: coleta por tarball do HEAD remoto + .git sincronizado em
~/workspace/github-repos após o push (verificação piso-*).
Restante honesto atualizado em 2026-12-22 (frente C1 visual): screenshot pixel tem gate real citado na linha Visual/regressão e não é mais GAP. Seguem GAP nomeados nas linhas próprias da tabela: componente, E2E/UI, estresse, pentest, property-based, compatibilidade, dispositivo, responsivo, offline/PWA, backup/restore, caos/resiliência, aceitação/UAT, exploratório e usabilidade.
