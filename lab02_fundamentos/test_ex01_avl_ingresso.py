import pytest
from ex01_avl_ingresso import classificar_ingresso


@pytest.mark.parametrize(
    "idade, esperado",
    [
        (-1, "Inválido"),
        (0, "Infantil"),
        (12, "Infantil"),
        (13, "Inteira"),
        (59, "Inteira"),
        (60, "Meia (Idoso)"),
    ],
)
def test_fronteiras_ingresso(idade, esperado):
    assert classificar_ingresso(idade) == esperado
