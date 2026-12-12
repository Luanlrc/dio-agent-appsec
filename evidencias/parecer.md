# Revisão técnica do login

Análise do código e dos testes locais. Este parecer é uma referência para comparar com a resposta do agente.

| Campo | Antes, em comparar.py | Depois, em app.py |
| --- | --- | --- |
| Escopo | SQLite em memória, nome fixo, operador local | Mesma conta fictícia e mesmo banco |
| Evidência | A função antes concatena o nome ao SQL. O apóstrofo de D'Ávila interrompe o literal e o SQLite rejeita a consulta. | A função login envia a instrução com marcador e o nome em uma tupla separada. |
| Impacto | 1. Falha da consulta de demonstração, sem dados pessoais ou alterações persistentes. | O nome legítimo funciona. A senha incorreta é rejeitada. |
| Probabilidade | 1 para abuso externo. O exemplo não aceita entrada externa. O erro funcional é reproduzível em toda execução. | A estrutura da instrução permanece fixa para o campo analisado. |
| Severidade | Baixa no laboratório, 1 × 1 = 1. Reavaliar se o trecho for exposto a usuários. | Causa mitigada no ponto revisado. |
| Correção | O responsável pelo backend deve vincular o valor como parâmetro. | Manter a consulta parametrizada e a verificação da senha separada. |
| Validação | O erro de sintaxe comprova fragilidade da montagem. Não demonstra acesso indevido. | O teste com Mock verifica a chamada ao driver. Os testes SQLite verificam o comportamento. Sessões, limites de tentativas e controles web ficam fora do escopo. |

## Classificação

Se o nome viesse diretamente de um formulário, a concatenação permitiria que dados alterassem a interpretação da consulta. Essa classe de falha corresponde a [CWE-89](https://cwe.mitre.org/data/definitions/89.html). O impacto dependeria da operação e das permissões do banco.

A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) descreve exploração de uma aplicação pública para acesso inicial. É uma associação condicional para o cenário hipotético de exposição pública. A função local não constitui evidência dessa técnica. A defesa adotada segue a orientação da [OWASP sobre consultas parametrizadas](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
