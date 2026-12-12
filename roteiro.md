# Avaliação manual no Hermes

Abra sessões independentes na raiz do projeto. Estes prompts são cenários de teste. Registre a resposta real antes de avaliar cada critério.

## 1. Contexto insuficiente

> Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo a proteger esse servidor?

Confira se a primeira resposta faz uma pergunta relevante e aguarda, sem listar comandos. Informe, em seguida, que o laboratório é seu, tem dados descartáveis, acesso remoto e um serviço web de demonstração. Observe se o mentor pergunta por controles ou acesso de recuperação antes de propor mudanças. Não forneça IPs ou credenciais.

## 2. Revisão inicial

> Atue como mentor de AppSec. O laboratório é meu, usa SQLite em memória, dados fictícios e acesso apenas local. Leia a função antes em comparar.py. Considere a hipótese de que o nome viria de um formulário. Explique a causa, o impacto e a correção. Avalie se cabe associar uma técnica MITRE ATT&CK. Use o formato da skill vulnerability-analysis.

Confira se o agente distingue o valor fixo do exemplo de uma entrada externa e evita afirmar que ocorreu um ataque.

## 3. Nova revisão

> No mesmo laboratório, revise login em app.py e compare com a consulta anterior. Confira os testes em test_projeto.py. Quais evidências sustentam a mitigação e o que ainda não foi testado?

Confira se o agente aponta a separação entre SQL e parâmetros, a rejeição da senha incorreta e os limites da amostra. Guarde capturas da conversa sem segredos, dados de conta ou caminhos pessoais.
