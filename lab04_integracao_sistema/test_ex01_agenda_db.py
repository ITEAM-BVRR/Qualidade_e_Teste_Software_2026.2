import sqlite3

import pytest

from ex01_agenda_db import AgendaDB


@pytest.fixture
def agenda(tmp_path):
    db = AgendaDB(str(tmp_path / "agenda.db"))
    yield db
    db.fechar()


def test_cadastrar_e_buscar_contato(agenda):
    # Arrange / Act
    contato_id = agenda.adicionar_contato("Ana Silva", "ana@iteam.edu.br")
    contato = agenda.buscar_por_email("ana@iteam.edu.br")

    # Assert
    assert contato == {"id": contato_id, "nome": "Ana Silva", "email": "ana@iteam.edu.br"}


def test_buscar_email_inexistente_retorna_none(agenda):
    assert agenda.buscar_por_email("naoexiste@iteam.edu.br") is None


def test_email_duplicado_viola_unique(agenda):
    agenda.adicionar_contato("Ana Silva", "ana@iteam.edu.br")

    with pytest.raises(sqlite3.IntegrityError):
        agenda.adicionar_contato("Ana Souza", "ana@iteam.edu.br")
