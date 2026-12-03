from ex02_media import calcular_media, verificar_aprovacao


def test_calcular_media():
    assert calcular_media(8, 6) == 7.0


def test_aprovado():
    assert verificar_aprovacao(8.5) == "Aprovado"


def test_nota_de_corte():
    assert verificar_aprovacao(7.0) == "Aprovado"


def test_reprovado():
    assert verificar_aprovacao(6.9) == "Reprovado"
