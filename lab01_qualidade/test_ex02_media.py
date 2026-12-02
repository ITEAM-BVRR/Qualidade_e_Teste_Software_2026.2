from ex02_media import calcular_media, verificar_aprovacao


def test_calcular_media():
    assert calcular_media(8, 6) == 7.0


def test_aprovado_com_media_alta():
    assert verificar_aprovacao(8.5) == "Aprovado"


def test_aprovado_na_nota_exata_de_corte():
    assert verificar_aprovacao(7.0) == "Aprovado"


def test_reprovado_logo_abaixo_do_corte():
    assert verificar_aprovacao(6.9) == "Reprovado"
