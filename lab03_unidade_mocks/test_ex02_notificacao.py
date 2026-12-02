from unittest.mock import MagicMock

import pytest

from ex02_notificacao import NotificadorPedido


def test_envio_com_sucesso():
    # Arrange: dublê do serviço de e-mail respondendo "ENVIADO"
    email_mock = MagicMock()
    email_mock.enviar.return_value = "ENVIADO"
    notificador = NotificadorPedido(cliente_email=email_mock)

    # Act
    resultado = notificador.enviar_confirmacao("aluno@iteam.edu.br", 42)

    # Assert: retorno correto E chamada feita uma vez com os argumentos certos
    assert resultado is True
    email_mock.enviar.assert_called_once_with(
        destinatario="aluno@iteam.edu.br",
        mensagem="Pedido #42 confirmado!",
    )


def test_envio_recusado():
    # Arrange: o serviço externo responde com falha
    email_mock = MagicMock()
    email_mock.enviar.return_value = "FALHA"
    notificador = NotificadorPedido(cliente_email=email_mock)

    # Act
    resultado = notificador.enviar_confirmacao("aluno@iteam.edu.br", 42)

    # Assert
    assert resultado is False


@pytest.mark.parametrize("email_invalido", ["sem-arroba", "", None])
def test_email_invalido_nao_chama_servico(email_invalido):
    # Arrange
    email_mock = MagicMock()
    notificador = NotificadorPedido(cliente_email=email_mock)

    # Act & Assert
    with pytest.raises(ValueError, match="inválido"):
        notificador.enviar_confirmacao(email_invalido, 42)

    # Assert: nenhum e-mail foi enviado
    email_mock.enviar.assert_not_called()
