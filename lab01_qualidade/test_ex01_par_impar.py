from ex01_par_impar import eh_par


def test_numero_par():
    assert eh_par(4) is True


def test_numero_impar():
    assert eh_par(7) is False


def test_zero_eh_par():
    assert eh_par(0) is True
