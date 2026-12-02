import sqlite3
from contextlib import closing

DB_PATH = "usuarios.db"


def login(usuario, senha):
    """Busca o usuário usando parâmetros, sem interpolar entrada no SQL."""
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"

    # closing garante o fechamento da conexão mesmo se a consulta falhar.
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(query, (usuario, senha)).fetchone()

