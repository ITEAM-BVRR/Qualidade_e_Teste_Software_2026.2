def gerar_saudacao(nome):
    nome_formatado = nome.strip().capitalize()
    return f"Olá, {nome_formatado}!"


def contar_palavras(frase):
    return len(frase.split())
