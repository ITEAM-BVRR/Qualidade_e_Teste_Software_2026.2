import pytest
from ex03_frete import calcular_frete


@pytest.mark.parametrize(
    "valor, esperado",
    [
        (0.0, -1.0),     # Fronteira inválida
        (199.99, 25.0),  # Logo abaixo do frete grátis
        (200.00, 0.0),   # Exatamente no limite do frete grátis (inclusivo)
        (250.00, 0.0),   # Acima do limite
    ],
)
def test_limites_frete(valor, esperado):
    assert calcular_frete(valor) == esperado
