def sumar(a: float, b: float) -> float:
    """Devuelve la suma de dos números reales."""
    return a + b


def restar(a: float, b: float) -> float:
    """Devuelve la diferencia de dos números reales."""
    return a - b


def multiplicar(a: float, b: float) -> float:
    """Devuelve el producto de dos números reales."""
    return a * b


def dividir(a: float, b: float) -> float:
    """Devuelve el cociente real de dos números.

    Raises:
        ZeroDivisionError: Si el divisor es cero.
    """
    return a / b
