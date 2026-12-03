def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2


def verificar_aprovacao(media):
    if media >= 7:
        return "Aprovado"
    return "Reprovado"
