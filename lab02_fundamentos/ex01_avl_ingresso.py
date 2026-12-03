def classificar_ingresso(idade: int) -> str:
    if idade < 0:
        return "Inválido"
    if idade <= 12:
        return "Infantil"
    if idade <= 59:
        return "Inteira"
    return "Meia (Idoso)"
