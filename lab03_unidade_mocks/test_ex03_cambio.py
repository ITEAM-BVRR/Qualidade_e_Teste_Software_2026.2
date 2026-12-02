from unittest.mock import MagicMock

import pytest

from ex03_cambio import ConversorMoeda


def test_conversao_normal():
    # Arrange: API simulada devolvendo cotação fixa de 5.0
    api_mock = MagicMock()
    api_mock.obter_cotacao.return_value = 5.0
    conversor = ConversorMoeda(api_cambio=api_mock)

    # Act
    resultado = conversor.converter_para_dolar(100.0)

    # Assert
    assert resultado == 20.0
    api_mock.obter_cotacao.assert_called_once_with("USD")


@pytest.mark.parametrize(
    "erro",
    [ConnectionError("API fora do ar"), TimeoutError("Tempo esgotado")],
)
def test_falha_de_rede_retorna_none(erro):
    # Arrange: side_effect faz o mock LANÇAR a exceção em vez de retornar valor
    api_mock = MagicMock()
    api_mock.obter_cotacao.side_effect = erro
    conversor = ConversorMoeda(api_cambio=api_mock)

    # Act
    resultado = conversor.converter_para_dolar(100.0)

    # Assert: o programa não quebra, apenas devolve None
    assert resultado is None
    api_mock.obter_cotacao.assert_called_once_with("USD")


def test_valor_invalido_nao_consulta_api():
    # Arrange
    api_mock = MagicMock()
    conversor = ConversorMoeda(api_cambio=api_mock)

    # Act & Assert
    with pytest.raises(ValueError, match="positivo"):
        conversor.converter_para_dolar(0.0)

    # Assert: a API nem foi consultada
    api_mock.obter_cotacao.assert_not_called()
