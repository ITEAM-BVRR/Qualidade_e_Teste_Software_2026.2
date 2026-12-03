def gerar_saudacao(nome):
    nome = nome.strip().capitalize()
    return f"Olá, {nome}!"


def contar_palavras(frase):
    return len(frase.split())
