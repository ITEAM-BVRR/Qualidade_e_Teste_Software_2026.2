"""
Exercício 2 — Isolamento com MagicMock: Notificador de Pedido
"""


class NotificadorPedido:
    def __init__(self, cliente_email):
        # Dependência externa injetada: no teste, recebe um MagicMock
        self.cliente_email = cliente_email

    def enviar_confirmacao(self, destinatario: str, pedido_id: int) -> bool:
        # Validação ANTES de usar o serviço externo
        if not destinatario or "@" not in destinatario:
            raise ValueError("E-mail inválido.")

        status = self.cliente_email.enviar(
            destinatario=destinatario,
            mensagem=f"Pedido #{pedido_id} confirmado!",
        )
        return status == "ENVIADO"
