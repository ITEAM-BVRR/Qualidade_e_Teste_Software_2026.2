import pytest
from ex02_senha import validar_senha


@pytest.mark.parametrize(
    "senha, esperado, trecho_msg",
    [
        ("", False, "vazia"),                 # Classe inválida: vazia
        ("   ", False, "vazia"),              # Classe inválida: só espaços
        ("abc12", False, "entre 6 e 20"),     # Fronteira: 5 caracteres (abaixo do mínimo)
        ("abcd12", True, "válida"),           # Fronteira: 6 caracteres (mínimo)
        ("a" * 19 + "1", True, "válida"),     # Fronteira: 20 caracteres (máximo)
        ("a" * 20 + "1", False, "entre 6 e 20"),  # Fronteira: 21 caracteres (acima do máximo)
        ("senhaforte", False, "número"),      # Classe inválida: sem dígito
    ],
)
def test_classes_e_fronteiras_senha(senha, esperado, trecho_msg):
    valida, msg = validar_senha(senha)
    assert valida is esperado
    assert trecho_msg in msg
