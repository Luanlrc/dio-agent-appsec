"""Login didático local. Não abre portas nem usa contas reais."""
import hashlib
import hmac
import secrets
import sqlite3


def derivar(senha, sal):
    return hashlib.scrypt(senha.encode(), salt=sal, n=2**14, r=8, p=1)


def laboratorio():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    sal = secrets.token_bytes(16)
    db.execute("INSERT INTO contas VALUES (?, ?, ?)",
               ("D'Ávila", sal, derivar("somente-demo", sal)))
    return db


def login(db, nome, senha):
    conta = db.execute(
        "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
    ).fetchone()
    if conta is None:
        return False
    sal, resumo = conta
    return hmac.compare_digest(derivar(senha, sal), resumo)


if __name__ == "__main__":
    banco = laboratorio()
    try:
        print("Login da conta fictícia aceito:", login(banco, "D'Ávila", "somente-demo"))
    finally:
        banco.close()
