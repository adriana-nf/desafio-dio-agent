import sqlite3


def fazer_login(usuario: str, senha: str) -> str:
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()
    finally:
        conexao.close()

    return "Acesso Permitido!" if resultado else "Acesso Negado."
