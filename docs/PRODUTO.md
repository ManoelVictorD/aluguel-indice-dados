# Produto - Aluguel Índice Dados



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## Árvore de oportunidade e solução (OST)

Método de Teresa Torres (Product Talk), baseline A131, registrado em
2026-12-22 na passada ESP-01. Este documento ainda não nomeava North
Star; ela fica registrada aqui a partir da métrica de sucesso já
declarada e da dor do README, como definição registrada e sem
telemetria: simulações concluídas em que a pessoa compara o mesmo
contrato nos três índices com fonte e data em cada acumulado, antes
de aceitar o reajuste. Resultado buscado: quem renova em
dezembro/2026 sabe quanto o contrato reajusta pelo IGP-M, pelo IPCA
e pelo IVAR, qual diferença isso faz por mês e o que a nova cesta do
IPCA de 2027 muda no acumulado.

Oportunidades do cliente, derivadas da dor documentada:

1. A calculadora da imobiliária mostra um índice e um mês, a notícia
   mostra outro, e a pessoa decide no escuro.
2. Só dezembro/2026 tem acumulado oficial registrado dos três
   índices; preencher os outros meses sem fonte inventaria série.
3. A nova cesta do IPCA eleva o peso do aluguel de 3,85% para 4,64%
   entrando um mês por vez em 2027, e ninguém junta esse efeito ao
   reajuste do contrato.

Soluções comparadas para a oportunidade principal (a primeira):

| Solução | Como atacaria | Decisão e motivo |
|---|---|---|
| Simulador com os três índices lado a lado, acumulados editáveis rotulados com fonte e data e diferenças par a par (adotada) | Aluguel atual e mês de aniversário geram os três reajustes, gráfico e exportação no navegador | Adotada: a comparação acontece no contrato da pessoa, sem coleta e sem declarar oficial o que não tem fonte |
| Calculadora de um índice só, o do contrato | Aplicar o percentual do índice pactuado sobre o aluguel | Descartada como solução única: repete a calculadora da imobiliária e esconde quanto a escolha do índice custa por mês |
| Série completa de 2026 preenchida por estimativa | Completar janeiro a novembro com valores aproximados para o gráfico ficar cheio | Descartada: a validação proíbe declarar oficial sem fonte e data; mês vazio e editável é a resposta honesta |

Teste de suposição antes da próxima evolução: a suposição mais
arriscada é que ver a diferença par a par em reais por mês muda a
negociação de quem só olhava o percentual. Antes de adicionar índice
novo, testar com o contrato de exemplo de R$ 2.000 em sessões
acompanhadas. Limiar declarado como hipótese, antes do teste: pelo
menos 8 de 10 participantes dizem qual índice reajusta menos em
dezembro/2026 e quanto isso vale por mês. Abaixo disso, corrige-se a
apresentação das diferenças antes de ampliar a base.

## Classificação de Kano das funcionalidades

Método de Kano e outros (1984), baseline A158. Origem desta
classificação: hipótese registrada com evidência do README e do
código, sem amostra de usuários; nenhum coeficiente de satisfação ou
de insatisfação é afirmado, e coeficientes só entram quando houver
amostra com o par de perguntas funcional e disfuncional. Regra de
decisão: funcionalidade obrigatória incompleta reprova o lançamento;
indiferente e reversa não entram sem justificativa registrada neste
documento.

| Funcionalidade | Classe | Justificativa |
|---|---|---|
| Acumulados oficiais de dezembro/2026 com fonte e data em cada número | Obrigatória | Sem procedência o simulador vira outra calculadora sem dono |
| Meses sem acumulado oficial vazios e editáveis, com validação que proíbe oficial sem fonte | Obrigatória | Inventar série destruiria a confiança que diferencia o projeto |
| Simulação do mesmo contrato nos três índices com diferenças par a par | Desempenho | Quanto mais clara a diferença em reais, melhor a negociação |
| Projeção do efeito gradual da nova cesta do IPCA mês a mês em 2027 | Desempenho | Antecipa o reajuste futuro em vez de só explicar o passado |
| Exportação CSV, JSON e texto no navegador, sem coleta | Atrativa | Leva a conta para a conversa com a imobiliária sem cadastro |
| Análise reproduzível com DuckDB, Polars e notebook | Atrativa | Quem confere dado refaz a conta inteira, não só acredita no gráfico |
| Contratos sintéticos declarados como sintéticos | Atrativa | Mostra o efeito em escala sem fingir que são contratos reais |
| Preencher a série com estimativa apresentada como oficial | Reversa | Quebra a regra de honestidade da série; fora, sem justificativa que supere esse custo |
| Alerta de imóvel novo na região | Indiferente | Não muda o reajuste do contrato atual; fora até haver evidência de demanda |
