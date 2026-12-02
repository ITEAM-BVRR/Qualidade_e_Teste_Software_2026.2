import sqlite3
import pytest

from catalogo_db import CatalogoDB


@pytest.fixture
def db(tmp_path):
    """Fixture de integração: cria um banco SQLite real isolado por teste."""
    arquivo_banco = tmp_path / "catalogo_teste.db"
    catalogo = CatalogoDB(str(arquivo_banco))
    yield catalogo
    catalogo.fechar()


def test_bdd_cadastrar_e_consultar_produto(db):
    """
    Cenário BDD: Cadastro e consulta de produto no catálogo
      Dado que o banco de dados do catálogo está inicializado
      Quando cadastro o produto 'Teclado Mecânico' com preço 250.00 e estoque 10
      Então o produto deve ser persistido e recuperável pelo seu ID
    """
    prod_id = db.adicionar_produto("Teclado Mecânico", 250.00, 10)
    produto = db.buscar_por_id(prod_id)

    assert produto is not None
    assert produto["nome"] == "Teclado Mecânico"
    assert produto["preco"] == 250.00
    assert produto["estoque"] == 10


def test_bdd_dar_baixa_estoque_com_sucesso(db):
    """
    Cenário BDD: Baixa de estoque após venda
      Dado que existe 'Mouse Gamer' com estoque de 5 unidades
      Quando realizo uma baixa de 2 unidades
      Então o estoque persistido no SQLite deve passar a ser 3
    """
    prod_id = db.adicionar_produto("Mouse Gamer", 120.00, 5)
    atualizado = db.dar_baixa_estoque(prod_id, 2)

    assert atualizado["estoque"] == 3


def test_regressao_impedir_estoque_negativo(db):
    """
    Teste de Regressão (Bug #42):
    Garante que o sistema nunca permita baixa maior que o estoque disponível
    e mantenha o saldo intacto no banco de dados.
    """
    prod_id = db.adicionar_produto("Monitor 24\"", 899.90, 2)

    with pytest.raises(ValueError, match="Estoque insuficiente"):
        db.dar_baixa_estoque(prod_id, 5)

    # Garante que o registro no SQLite não foi corrompido
    produto = db.buscar_por_id(prod_id)
    assert produto["estoque"] == 2


def test_integridade_nome_unico_sqlite(db):
    """Valida a restrição UNIQUE diretamente no motor SQLite."""
    db.adicionar_produto("Headset USB", 180.00, 4)

    with pytest.raises(sqlite3.IntegrityError):
        db.adicionar_produto("Headset USB", 190.00, 2)


# ============================================================
# DESAFIO 2 — Cenários BDD de listagem, remoção e ID inexistente
# ============================================================

def test_bdd_listar_produtos_banco_vazio(db):
    """
    Cenário BDD: Listagem de um catálogo vazio
      Dado que o banco de dados do catálogo acabou de ser criado
      Quando listo os produtos
      Então devo receber uma lista vazia
    """
    assert db.listar_produtos() == []


def test_bdd_listar_produtos_cadastrados(db):
    """
    Cenário BDD: Listagem de produtos cadastrados
      Dado que cadastrei 'Teclado' e 'Mouse', nesta ordem
      Quando listo os produtos
      Então devo receber os 2 produtos, na ordem de cadastro, com todos os dados
    """
    id_teclado = db.adicionar_produto("Teclado", 250.00, 10)
    id_mouse = db.adicionar_produto("Mouse", 120.00, 5)

    produtos = db.listar_produtos()

    assert produtos == [
        {"id": id_teclado, "nome": "Teclado", "preco": 250.00, "estoque": 10},
        {"id": id_mouse, "nome": "Mouse", "preco": 120.00, "estoque": 5},
    ]


def test_bdd_remover_produto_existente(db):
    """
    Cenário BDD: Remoção de produto do catálogo
      Dado que existem 'Webcam' e 'Microfone' cadastrados
      Quando removo a 'Webcam'
      Então ela não pode mais ser encontrada pelo ID
      E a listagem deve conter apenas o 'Microfone'
    """
    id_webcam = db.adicionar_produto("Webcam", 300.00, 3)
    db.adicionar_produto("Microfone", 400.00, 7)

    db.remover_produto(id_webcam)

    assert db.buscar_por_id(id_webcam) is None
    assert [p["nome"] for p in db.listar_produtos()] == ["Microfone"]


def test_bdd_remover_produto_inexistente(db):
    """
    Cenário BDD: Remoção de produto que não existe
      Dado que existe apenas a 'Caixa de Som' no catálogo
      Quando tento remover o produto de ID 999
      Então deve ser lançado LookupError
      E a 'Caixa de Som' continua no banco
    """
    db.adicionar_produto("Caixa de Som", 150.00, 8)

    with pytest.raises(LookupError, match="não encontrado"):
        db.remover_produto(999)

    assert len(db.listar_produtos()) == 1


def test_bdd_dar_baixa_em_produto_inexistente(db):
    """
    Cenário BDD: Baixa de estoque em produto inexistente
      Dado que não existe produto com ID 999 no catálogo
      Quando tento dar baixa de 1 unidade no ID 999
      Então deve ser lançado LookupError
    """
    with pytest.raises(LookupError, match="não encontrado"):
        db.dar_baixa_estoque(999, 1)
