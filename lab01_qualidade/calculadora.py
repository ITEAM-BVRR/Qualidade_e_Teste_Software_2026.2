def somar(a, b):
    return a + b


def eh_maior_de_idade(idade):
    return idade >= 18


# Desafio rápido da Parte 1
def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b
