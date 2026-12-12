# Fundamentos para decisões de segurança

Uma **vulnerabilidade** é uma fraqueza, como misturar dados externos com a estrutura de uma consulta. Uma **ameaça** é algo capaz de causar dano, como alguém tentando obter acesso indevido. O **risco** depende da possibilidade de a ameaça aproveitar a fraqueza e da consequência para aquele ambiente.

| Propriedade | Pergunta para o login |
| --- | --- |
| Confidencialidade | Alguém poderia consultar dados de outra pessoa? |
| Integridade | Alguém poderia alterar uma conta sem permissão? |
| Disponibilidade | Os usuários poderiam perder acesso ao serviço? |

## Matriz didática

Estime o impacto mais grave sustentado pelas evidências e a probabilidade no ambiente descrito. Esta escala local não é CVSS.

| Pontos | Impacto | Probabilidade |
| --- | --- | --- |
| 1 | Dano reversível em dados descartáveis | Acesso restrito ao operador local |
| 2 | Perda limitada ou interrupção breve em serviço interno | Depende de acesso interno ou de condições adicionais |
| 3 | Exposição de dados sensíveis ou interrupção crítica | Entrada alcançável por qualquer pessoa, sem controle eficaz conhecido |

Multiplique impacto por probabilidade. De 1 a 2 a severidade é baixa, de 3 a 4 é média e de 6 a 9 é alta. Cinco não é um produto possível. Sem contexto suficiente, registre pendência. Quando a causa foi removida, registre o achado como mitigado e descreva o que ficou fora do teste.

## Controles

- Use parâmetros para valores SQL e listas permitidas para identificadores dinâmicos. Verifique senhas com função apropriada de derivação e sal individual.
- Restrinja privilégios, mantenha dependências atualizadas e registre decisões de autenticação sem segredos.
- Confirme a exposição antes de recomendar mudanças de rede. Preserve um caminho de recuperação para evitar perda de acesso.
- Documente o comportamento esperado e teste novamente após cada alteração.
