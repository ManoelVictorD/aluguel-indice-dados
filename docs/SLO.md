# SLO e recuperação — Aluguel Índice Dados

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Quando chamar uma pessoa por este produto (2026-12-26)

Quem usa o comparador decide reajuste de contrato, então o chamado
humano nasce quando a página cai ou um índice publicado sai errado de
forma reproduzível, com impacto visível em quem está calculando o
aluguel e uma ação nomeada esperando, como rollback ou correção do
dataset. As três condições andam juntas: urgência, ação possível e
estrago à vista. Falha isolada do uptime com recuperação na hora
seguinte, fonte oficial lenta ou divergência visual menor ficam na
issue do monitoramento e no orçamento de erro, sem acordar ninguém.
Causa já registrada e em tratamento não gera chamado duplicado.
