import sqlite3

def get_connection():
    conn = sqlite3.connect("usuarios.db")
    conn.row_factory = sqlite3.Row   # permite acessar colunas pelo nome
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL,
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
     )
""")
    conn.commit()
    conn.close()    