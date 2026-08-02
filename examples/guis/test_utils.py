from utils import c_to_f, convert_currency, f_to_c


def test_c_to_f():
    assert round(c_to_f(0), 2) == 32.0
    assert round(c_to_f(100), 2) == 212.0


def test_f_to_c():
    assert round(f_to_c(32), 2) == 0.0
    assert round(f_to_c(212), 2) == 100.0


def test_convert_currency_identity():
    assert round(convert_currency(50, "SAR", "SAR"), 2) == 50.0


def test_convert_currency_eur_to_usd():
    assert round(convert_currency(1, "EUR", "USD"), 2) == 1.08
