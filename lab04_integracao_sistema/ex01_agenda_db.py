import sqlite3


class AgendaDB:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS contatos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )
        self.conn.commit()

    def adicionar_contato(self, nome: str, email: str) -> int:
        cursor = self.conn.execute(
            "INSERT INTO contatos (nome, email) VALUES (?, ?)",
            (nome, email),
        )
        self.conn.commit()
        return cursor.lastrowid

    def buscar_por_email(self, email: str) -> dict | None:
        row = self.conn.execute(
            "SELECT id, nome, email FROM contatos WHERE email = ?",
            (email,),
        ).fetchone()
        return dict(row) if row else None

    def fechar(self) -> None:
        self.conn.close()

