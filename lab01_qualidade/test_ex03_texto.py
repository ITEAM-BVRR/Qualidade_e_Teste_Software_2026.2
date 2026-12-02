from ex03_texto import gerar_saudacao, contar_palavras


def test_saudacao_remove_espacos_e_capitaliza():
    assert gerar_saudacao("  maria  ") == "Olá, Maria!"


def test_contar_palavras():
    assert contar_palavras("Testar código evita bugs") == 4


def test_contar_palavras_frase_vazia():
    assert contar_palavras("") == 0
