import pytest
from ex03_frete import calcular_frete


@pytest.mark.parametrize("valor, esperado", [
    (0.0, -1.0),
    (199.99, 25.0),
    (200.00, 0.0),
    (250.00, 0.0),
])
def test_calcular_frete(valor, esperado):
    assert calcular_frete(valor) == esperado
