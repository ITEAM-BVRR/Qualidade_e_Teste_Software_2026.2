import sqlite3


class BancoDB:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS contas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titular TEXT NOT NULL,
                saldo REAL NOT NULL CHECK(saldo >= 0)
            )
            """
        )
        self.conn.commit()

    def criar_conta(self, titular: str, saldo_inicial: float) -> int:
        if saldo_inicial < 0:
            raise ValueError("Saldo inicial não pode ser negativo.")
        cursor = self.conn.execute(
            "INSERT INTO contas (titular, saldo) VALUES (?, ?)",
            (titular, saldo_inicial),
        )
        self.conn.commit()
        return cursor.lastrowid

    def consultar_saldo(self, conta_id: int) -> float:
        row = self.conn.execute(
            "SELECT saldo FROM contas WHERE id = ?", (conta_id,)
        ).fetchone()
        if not row:
            raise LookupError("Conta não encontrada.")
        return row["saldo"]

    def transferir(self, origem_id: int, destino_id: int, valor: float) -> None:
        if valor <= 0:
            raise ValueError("Valor da transferência deve ser positivo.")

        saldo_origem = self.consultar_saldo(origem_id)
        saldo_destino = self.consultar_saldo(destino_id)

        if valor > saldo_origem:
            raise ValueError("Saldo insuficiente para transferência.")

        self.conn.execute(
            "UPDATE contas SET saldo = ? WHERE id = ?",
            (round(saldo_origem - valor, 2), origem_id),
        )
        self.conn.execute(
            "UPDATE contas SET saldo = ? WHERE id = ?",
            (round(saldo_destino + valor, 2), destino_id),
        )
        self.conn.commit()

    def fechar(self) -> None:
        self.conn.close()

