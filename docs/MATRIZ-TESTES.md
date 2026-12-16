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
| Acessibilidade | GAP nomeado | HTML semântico/labels/aria-live; sem axe automatizado — dono: mantenedor |
| Visual/regressão | GAP nomeado | CSS próprio sem screenshot diff — dono: mantenedor |
| Performance | GAP nomeado | página pública sem orçamento medido (Lighthouse) — GAP, não N/A; dono: mantenedor |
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
| Mutação | GAP nomeado | sem mutation testing — fuzz NÃO é mutação; dono: mantenedor |
| Property-based | GAP nomeado | invariantes em finance por casos dirigidos; sem Hypothesis — dono: mantenedor |
| Snapshot | ✅ | `metricas.json` reconstruído e comparado no CI (reprodutibilidade) |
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
