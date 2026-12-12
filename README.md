# DIO Agent · Mentor de AppSec

**Santander Bootcamp de Cibersegurança | DIO**

Um sobrenome com apóstrofo pode quebrar um login? Neste laboratório, a consulta inicial falhou ao procurar a conta fictícia D'Ávila. Depois da correção, a mesma conta entrou com a senha correta e teve a senha errada rejeitada.

A especialização orienta o DIO Agent a entender o contexto antes de recomendar mudanças. O objetivo é ensinar a distinguir um erro reproduzível, uma vulnerabilidade potencial e um incidente confirmado. A configuração usa arquivos Markdown, sem treinamento de modelo.

[Revisão antes e depois](evidencias/parecer.md) · [Saída do login](evidencias/login.txt) · [Sete testes](evidencias/testes.txt) · [Contexto do Hermes](evidencias/hermes.txt)

## O que mudou

| Arquivo | Função |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Registra a habilidade na tabela e referencia o conhecimento de segurança. |
| [Persona](agent/persona.md) | Orienta a perguntar uma coisa por vez e separar hipótese de evidência. |
| [Fundamentos](agent/knowledge/security-basics.md) | Define ameaça, vulnerabilidade, risco, tríade de segurança e matriz de avaliação. |
| [Roteiro do agente](skills/vulnerability-analysis/SKILL.md) | Conduz a revisão desde a autorização até a validação da correção. |
| [Guia da habilidade](skills/vulnerability-analysis/README.md) | Explica quando usar e como avaliar a especialização. |

**Melhoria escolhida** — Os pareceres seguem sete campos fixos para facilitar a comparação entre versões. A matriz combina impacto e probabilidade. Se faltar uma informação decisiva, o agente deve perguntar antes de classificar o risco.

## Reproduzir a prática

Abra a pasta que contém este README no VS Code. No terminal integrado, execute com Python 3.12. No Windows, use `py` no lugar de `python` se necessário.

```bash
python comparar.py
python app.py
python -m unittest -v
```

O [comparador](comparar.py) conserva o trecho inicial com um nome fixo para demonstrar a regressão de forma isolada. O [login corrigido](app.py) usa SQLite em memória, parâmetros e verificação de senha com scrypt. Os [testes](test_projeto.py) usam apenas a biblioteca padrão. O laboratório não abre portas nem conecta a bancos externos.

## Conversar com o mentor

1. Instale o [Hermes Agent](https://hermes-agent.nousresearch.com/docs/) no ambiente do terminal. No Windows, uma opção é abrir o projeto no VS Code com WSL.
2. Na primeira utilização, execute `hermes setup` e configure um provedor de modelo. Mantenha as credenciais fora do repositório.
3. No terminal da pasta onde está o arquivo AGENTS.md, execute `hermes`.
4. Experimente a pergunta abaixo e prossiga com o [roteiro de avaliação](roteiro.md).

> Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo a proteger esse servidor?

A primeira resposta deve esclarecer o contexto antes de sugerir comandos. O roteiro também inclui a revisão inicial e a reavaliação do login.

## O que foi verificado

Os sete testes passaram. O [verificador de integração](verificar_hermes.py) chamou o carregador de contexto do Hermes Agent 0.19.0 e encontrou as referências à habilidade, à persona e ao conhecimento. Para repetir, execute `python verificar_hermes.py` com o Python do ambiente em que essa versão do Hermes está instalada. O teste depende de uma API interna que pode mudar em outras versões.

A conversa com um modelo ainda requer validação manual. O teste de carregamento confirma a presença das referências, sem avaliar como o modelo segue as instruções.

## Origem

Extensão do [DIO Agent da Digital Innovation One](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). Consulte também o [README original](DIO-ORIGINAL.md).
