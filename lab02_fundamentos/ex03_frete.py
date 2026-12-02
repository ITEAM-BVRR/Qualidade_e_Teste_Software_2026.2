def calcular_frete(valor_compra: float) -> float:
    if valor_compra <= 0:
        return -1.0

    # DEFEITO (original): R$ 200,00 pagava frete (usou > em vez de >=)
    # if valor_compra > 200.0:
    # CORREÇÃO: frete grátis a partir de R$ 200,00 (inclusive)
    if valor_compra >= 200.0:
        return 0.0

    return 25.0

    # CÓDIGO MORTO (original, removido): nunca era executado porque estava após o return!
    # if valor_compra > 1000.0:
    #     return 0.0
