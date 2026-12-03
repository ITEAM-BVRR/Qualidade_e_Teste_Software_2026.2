def calcular_frete(valor_compra: float) -> float:
    if valor_compra <= 0:
        return -1.0

    if valor_compra >= 200.0:
        return 0.0

    return 25.0
