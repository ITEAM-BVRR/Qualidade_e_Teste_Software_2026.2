import pytest
from ex02_senha import validar_senha


@pytest.mark.parametrize("senha, esperado", [
    ("   ", False),           
    ("abc12", False),          
    ("abcd12", True),     
    ("a" * 19 + "1", True),    
    ("a" * 20 + "1", False),   
    ("senhaforte", False),     
])
def test_validar_senha(senha, esperado):
    aprovado, _ = validar_senha(senha)
    assert aprovado is esperado
