"""Reprodução fixa de uma regressão, sem aceitar entrada externa."""
import sqlite3
from app import laboratorio, login


def antes(db):
    nome = "D'Ávila"
    consulta = "SELECT sal, resumo FROM contas WHERE nome = '" + nome + "'"
    try:
        db.execute(consulta)
    except sqlite3.OperationalError:
        return "Erro de sintaxe no SQLite"
    raise AssertionError("O cenário inicial não foi reproduzido")


if __name__ == "__main__":
    db = laboratorio()
    try:
        print("Conta fictícia: D'Ávila")
        print("Antes:", antes(db))
        print("Depois, senha correta:", login(db, "D'Ávila", "somente-demo"))
        print("Depois, senha incorreta:", login(db, "D'Ávila", "outra"))
    finally:
        db.close()
