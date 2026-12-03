import pytest

from ex01_conta import sacar


def test_saque_valido_aaa():
    # Arrange
    saldo = 500.00
    valor_saque = 120.50

    # Act
    novo_saldo = sacar(saldo, valor_saque)

    # Assert
    assert novo_saldo == 379.50


def test_saque_total_fronteira():
    # Arrange: valor limite, sacar exatamente o saldo inteiro
    saldo = 100.00
    valor_saque = 100.00

    # Act
    novo_saldo = sacar(saldo, valor_saque)

    # Assert
    assert novo_saldo == 0.0


@pytest.mark.parametrize("valor_saque", [0, 0.0, -50.00])
def test_saque_zero_ou_negativo_lanca_erro(valor_saque):
    # Arrange
    saldo = 100.00

    # Act & Assert
    with pytest.raises(ValueError, match="positivo"):
        sacar(saldo, valor_saque)


def test_saque_maior_que_saldo_lanca_erro():
    # Arrange: 0,01 acima do saldo (logo depois da fronteira)
    saldo = 100.00
    valor_saque = 100.01

    # Act & Assert
    with pytest.raises(ValueError, match="insuficiente"):
        sacar(saldo, valor_saque)
