import pytest

from ex03_banco_db import BancoDB


@pytest.fixture
def banco(tmp_path):
    db = BancoDB(str(tmp_path / "banco.db"))
    yield db
    db.fechar()


def test_bdd_transferencia_valida(banco):
    """
    Cenário BDD: Transferência válida
      Dado que Maria tem R$ 500,00 e João tem R$ 100,00
      Quando Maria transfere R$ 150,00 para João
      Então o saldo de Maria passa a ser R$ 350,00 e o de João R$ 250,00
    """
    maria = banco.criar_conta("Maria", 500.00)
    joao = banco.criar_conta("João", 100.00)

    banco.transferir(maria, joao, 150.00)

    assert banco.consultar_saldo(maria) == 350.0
    assert banco.consultar_saldo(joao) == 250.0


def test_regressao_saldo_insuficiente_nao_altera_saldos(banco):
    """
    Teste de Regressão (Saldo Insuficiente):
      Dado que Maria tem R$ 100,00 e João tem R$ 50,00
      Quando Maria tenta transferir R$ 300,00 para João
      Então deve ser lançado ValueError
      E os dois saldos continuam intactos no SQLite
    """
    maria = banco.criar_conta("Maria", 100.00)
    joao = banco.criar_conta("João", 50.00)

    with pytest.raises(ValueError, match="Saldo insuficiente"):
        banco.transferir(maria, joao, 300.00)

    assert banco.consultar_saldo(maria) == 100.0
    assert banco.consultar_saldo(joao) == 50.0


def test_transferencia_para_conta_inexistente(banco):
    """
    Cenário BDD: Conta de destino inexistente
      Dado que Maria tem R$ 200,00 e não existe conta com ID 999
      Quando Maria tenta transferir R$ 50,00 para o ID 999
      Então deve ser lançado LookupError
      E o saldo de Maria continua R$ 200,00
    """
    maria = banco.criar_conta("Maria", 200.00)

    with pytest.raises(LookupError, match="Conta não encontrada"):
        banco.transferir(maria, 999, 50.00)

    assert banco.consultar_saldo(maria) == 200.0
