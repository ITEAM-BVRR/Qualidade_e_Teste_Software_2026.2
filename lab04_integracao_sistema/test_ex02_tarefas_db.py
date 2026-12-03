import pytest

from ex02_tarefas_db import TarefasDB


@pytest.fixture
def tarefas_db(tmp_path):
    db = TarefasDB(str(tmp_path / "tarefas.db"))
    yield db
    db.fechar()


def test_cenario1_criar_tarefa_aparece_nas_pendentes(tarefas_db):
    """
    Cenário 1: Criar tarefa
      Dado o banco de tarefas vazio
      Quando crio a tarefa 'Estudar pytest'
      Então ela aparece em listar_pendentes()
    """
    tarefa_id = tarefas_db.criar_tarefa("Estudar pytest")

    pendentes = tarefas_db.listar_pendentes()

    assert pendentes == [{"id": tarefa_id, "titulo": "Estudar pytest", "concluida": 0}]


def test_cenario2_concluir_tarefa_sai_das_pendentes(tarefas_db):
    """
    Cenário 2: Concluir tarefa
      Dado que existe a tarefa 'Revisar SQL'
      Quando concluo essa tarefa
      Então listar_pendentes() não a inclui mais
    """
    tarefa_id = tarefas_db.criar_tarefa("Revisar SQL")

    tarefas_db.concluir_tarefa(tarefa_id)

    titulos = [t["titulo"] for t in tarefas_db.listar_pendentes()]
    assert "Revisar SQL" not in titulos


def test_cenario3_concluir_tarefa_inexistente(tarefas_db):
    """
    Cenário 3: Concluir tarefa inexistente
      Dado que não existe tarefa com ID 999
      Quando tento concluir o ID 999
      Então deve ser lançado LookupError
    """
    with pytest.raises(LookupError, match="Tarefa não encontrada"):
        tarefas_db.concluir_tarefa(999)
