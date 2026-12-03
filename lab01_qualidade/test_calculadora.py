import pytest

from calculadora import somar, eh_maior_de_idade, dividir


def test_somar_dois_numeros():
    resultado = somar(2, 3)
    assert resultado == 5


def test_maior_de_idade():
    assert eh_maior_de_idade(18) is True
    assert eh_maior_de_idade(15) is False


# Desafio rápido da Parte 1
def test_dividir_dois_numeros():
    assert dividir(10, 2) == 5
    assert dividir(7, 2) == 3.5


def test_dividir_por_zero_lanca_erro():
    with pytest.raises(ZeroDivisionError):
        dividir(5, 0)
