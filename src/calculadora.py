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


def raiz_cuadrada(numero: float) -> float:
    """Calcula la raíz cuadrada mediante Newton-Raphson.

    Reutiliza las cuatro operaciones básicas sin emplear
    bibliotecas matemáticas.

    Raises:
        ValueError: Si el número es negativo o no finito.
        RuntimeError: Si el algoritmo no converge.
    """
    if not 0 <= numero < float("inf"):
        raise ValueError(
            "La raíz requiere un número real finito no negativo."
        )

    if numero == 0:
        return 0.0

    aproximacion = numero if numero >= 1 else 1.0
    tolerancia = 1e-10

    for _ in range(1100):
        cociente = dividir(numero, aproximacion)
        suma = sumar(aproximacion, cociente)
        siguiente = multiplicar(0.5, suma)
        diferencia = restar(aproximacion, siguiente)

        if siguiente >= aproximacion:
            return aproximacion

        if diferencia < tolerancia:
            return siguiente

        aproximacion = siguiente

    raise RuntimeError("El algoritmo no ha convergido.")
