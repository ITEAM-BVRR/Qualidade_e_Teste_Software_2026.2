"""
Exercício 1 — Padrão AAA e pytest.raises: Saque Bancário
"""


def sacar(saldo: float, valor: float) -> float:
    # Regra 1: o saque precisa ser positivo (0 ou negativo é inválido)
    if valor <= 0:
        raise ValueError("Valor do saque deve ser positivo.")

    # Regra 2: não pode sacar mais do que o saldo (sacar o saldo exato é permitido)
    if valor > saldo:
        raise ValueError("Saldo insuficiente.")

    # Regra 3: retorna o novo saldo arredondado em 2 casas (evita 379.49999...)
    return round(saldo - valor, 2)
