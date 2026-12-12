import unittest
from pathlib import Path
from unittest.mock import Mock
from app import laboratorio, login
from comparar import antes

RAIZ = Path(__file__).resolve().parent


class Login(unittest.TestCase):
    def setUp(self):
        self.db = laboratorio()
        self.addCleanup(self.db.close)

    def test_antes_apostrofo(self):
        self.assertIn("Erro de sintaxe", antes(self.db))

    def test_depois_apostrofo(self):
        self.assertTrue(login(self.db, "D'Ávila", "somente-demo"))

    def test_senha_incorreta(self):
        self.assertFalse(login(self.db, "D'Ávila", "incorreta"))

    def test_conta_ausente(self):
        self.assertFalse(login(self.db, "João", "somente-demo"))

    def test_valor_separado_do_sql(self):
        db = Mock()
        db.execute.return_value.fetchone.return_value = None
        login(db, "D'Ávila", "somente-demo")
        db.execute.assert_called_once_with(
            "SELECT sal, resumo FROM contas WHERE nome = ?", ("D'Ávila",))


class Agente(unittest.TestCase):
    def test_metadados_e_tabela(self):
        skill = "skills/vulnerability-analysis/SKILL.md"
        cabecalho = (RAIZ / skill).read_text(encoding="utf-8").split("---")[1]
        self.assertIn("name: vulnerability-analysis", cabecalho)
        self.assertRegex(cabecalho, r"description: \S")
        agentes = (RAIZ / "AGENTS.md").read_text(encoding="utf-8")
        self.assertTrue(any(s.startswith("|") and skill in s for s in agentes.splitlines()))

    def test_persona_e_conhecimento(self):
        self.assertIn("vulnerability-analysis", (RAIZ / "agent/persona.md").read_text(encoding="utf-8"))
        base = (RAIZ / "agent/knowledge/security-basics.md").read_text(encoding="utf-8")
        for termo in ("Confidencialidade", "Integridade", "Disponibilidade"):
            self.assertIn(termo, base)
