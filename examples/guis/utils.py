"""Conversion helpers for the 7GUIs-style demo."""

# Rates relative to 1 USD (fixed teaching table — not live FX).
RATES_TO_USD = {
    "USD": 1.0,
    "EUR": 1.08,
    "SAR": 0.2667,
    "EGP": 0.0205,
}


def c_to_f(celsius: float) -> float:
    """Convert Celsius to Fahrenheit.

    >>> round(c_to_f(0), 2)
    32.0
    >>> round(c_to_f(100), 2)
    212.0
    """
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius.

    >>> round(f_to_c(32), 2)
    0.0
    >>> round(f_to_c(212), 2)
    100.0
    """
    return (fahrenheit - 32) * 5 / 9


def convert_currency(amount: float, from_code: str, to_code: str) -> float:
    """Convert amount between currencies using fixed rates to USD.

    >>> round(convert_currency(100, "USD", "USD"), 2)
    100.0
    >>> round(convert_currency(1, "EUR", "USD"), 2)
    1.08
    """
    from_code = from_code.upper()
    to_code = to_code.upper()
    if from_code not in RATES_TO_USD or to_code not in RATES_TO_USD:
        raise ValueError(f"Unknown currency: {from_code} -> {to_code}")
    usd = amount * RATES_TO_USD[from_code]
    return usd / RATES_TO_USD[to_code]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
