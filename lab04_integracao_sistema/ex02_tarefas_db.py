import sqlite3


class TarefasDB:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                concluida INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        self.conn.commit()

    def criar_tarefa(self, titulo: str) -> int:
        cursor = self.conn.execute(
            "INSERT INTO tarefas (titulo, concluida) VALUES (?, 0)", (titulo,)
        )
        self.conn.commit()
        return cursor.lastrowid

    def concluir_tarefa(self, tarefa_id: int) -> None:
        cursor = self.conn.execute(
            "UPDATE tarefas SET concluida = 1 WHERE id = ?", (tarefa_id,)
        )
        if cursor.rowcount == 0:
            raise LookupError("Tarefa não encontrada.")
        self.conn.commit()

    def listar_pendentes(self) -> list[dict]:
        rows = self.conn.execute(
            "SELECT id, titulo, concluida FROM tarefas WHERE concluida = 0 ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

    def fechar(self) -> None:
        self.conn.close()
