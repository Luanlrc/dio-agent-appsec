"""Teste de integração com a API interna do Hermes Agent 0.19.0."""
from importlib.metadata import version
from pathlib import Path
from agent.prompt_builder import build_context_files_prompt

raiz = Path.cwd()
if not (raiz / "AGENTS.md").is_file():
    raise SystemExit("Abra o terminal na raiz do projeto.")
contexto = build_context_files_prompt(cwd=str(raiz), skip_soul=True)
print("Hermes Agent", version("hermes-agent"))
for caminho in ("skills/vulnerability-analysis/SKILL.md",
                "agent/persona.md", "agent/knowledge/security-basics.md"):
    if caminho not in contexto or not (raiz / caminho).read_text(encoding="utf-8").strip():
        raise SystemExit("Referência ausente ou arquivo vazio: " + caminho)
    print("Referência no contexto e arquivo disponível:", caminho)
print("Contexto validado localmente. Nenhum modelo foi consultado.")
