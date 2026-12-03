from meuprimeiroteste import somar, eh_maior_de_idade


def test_somar_dois_numeros():
    resultado = somar(2, 3)
    assert resultado == 5


def test_maior_de_idade():
    assert eh_maior_de_idade(18) is True
    assert eh_maior_de_idade(15) is False
