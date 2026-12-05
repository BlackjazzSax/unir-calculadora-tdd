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


def exponencial(numero: float) -> float:
    """Calcula e elevado a un número real mediante Taylor.

    Utiliza reducción del argumento y reutiliza las cuatro
    operaciones básicas sin bibliotecas matemáticas.

    Raises:
        ValueError: Si el número no es finito.
        OverflowError: Si el resultado excede el rango float.
    """
    if not float("-inf") < numero < float("inf"):
        raise ValueError("El exponente debe ser un número real finito.")

    negativo = numero < 0
    argumento = restar(0.0, numero) if negativo else numero

    reducciones = 0

    while argumento > 0.5:
        argumento = dividir(argumento, 2.0)
        reducciones = sumar(reducciones, 1)

    resultado = 1.0
    termino = 1.0

    for n in range(1, 19):
        termino = dividir(multiplicar(termino, argumento), n)
        siguiente = sumar(resultado, termino)

        if restar(siguiente, resultado) == 0:
            break

        resultado = siguiente

    if negativo:
        resultado = dividir(1.0, resultado)

    for _ in range(reducciones):
        resultado = multiplicar(resultado, resultado)

        if resultado == float("inf"):
            raise OverflowError("El resultado excede el rango numérico.")

    return resultado
