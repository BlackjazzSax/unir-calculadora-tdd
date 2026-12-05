import pytest

from src import calculadora


def test_suma_positivos():
    # Arrange
    a, b = 5, 3

    # Act
    resultado = calculadora.sumar(a, b)

    # Assert
    assert resultado == 8


def test_suma_negativos():
    # Arrange
    a, b = -5, -3

    # Act
    resultado = calculadora.sumar(a, b)

    # Assert
    assert resultado == -8


def test_suma_decimales():
    # Arrange
    a, b = 2.5, 1.3

    # Act
    resultado = calculadora.sumar(a, b)

    # Assert
    assert resultado == pytest.approx(3.8)


def test_suma_elemento_neutro():
    # Arrange
    a, b = 7, 0

    # Act
    resultado = calculadora.sumar(a, b)

    # Assert
    assert resultado == 7


def test_suma_conmutativa():
    # Arrange
    a, b = 4, 7

    # Act
    resultado_ab = calculadora.sumar(a, b)
    resultado_ba = calculadora.sumar(b, a)

    # Assert
    assert resultado_ab == resultado_ba


def test_resta_positivos():
    # Arrange
    a, b = 8, 3

    # Act
    resultado = calculadora.restar(a, b)

    # Assert
    assert resultado == 5


def test_resta_negativos():
    # Arrange
    a, b = -8, -3

    # Act
    resultado = calculadora.restar(a, b)

    # Assert
    assert resultado == -5


def test_resta_decimales():
    # Arrange
    a, b = 5.5, 2.3

    # Act
    resultado = calculadora.restar(a, b)

    # Assert
    assert resultado == pytest.approx(3.2)


def test_resta_elemento_neutro():
    # Arrange
    a, b = 7, 0

    # Act
    resultado = calculadora.restar(a, b)

    # Assert
    assert resultado == 7


def test_resta_resultado_negativo():
    # Arrange
    a, b = 3, 8

    # Act
    resultado = calculadora.restar(a, b)

    # Assert
    assert resultado == -5


def test_resta_no_conmutativa():
    # Arrange
    a, b = 8, 3

    # Act
    resultado_ab = calculadora.restar(a, b)
    resultado_ba = calculadora.restar(b, a)

    # Assert
    assert resultado_ab != resultado_ba


def test_multiplicacion_positivos():
    # Arrange
    a, b = 5, 3

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == 15


def test_multiplicacion_negativos():
    # Arrange
    a, b = -5, -3

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == 15


def test_multiplicacion_signos_diferentes():
    # Arrange
    a, b = -5, 3

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == -15


def test_multiplicacion_decimales():
    # Arrange
    a, b = 2.5, 1.2

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == pytest.approx(3.0)


def test_multiplicacion_elemento_neutro():
    # Arrange
    a, b = 7, 1

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == 7


def test_multiplicacion_por_cero():
    # Arrange
    a, b = 7, 0

    # Act
    resultado = calculadora.multiplicar(a, b)

    # Assert
    assert resultado == 0


def test_multiplicacion_conmutativa():
    # Arrange
    a, b = 4, 7

    # Act
    resultado_ab = calculadora.multiplicar(a, b)
    resultado_ba = calculadora.multiplicar(b, a)

    # Assert
    assert resultado_ab == resultado_ba


def test_division_positivos():
    # Arrange
    a, b = 15, 3

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == 5


def test_division_negativos():
    # Arrange
    a, b = -15, -3

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == 5


def test_division_signos_diferentes():
    # Arrange
    a, b = -15, 3

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == -5


def test_division_decimales():
    # Arrange
    a, b = 7.5, 2.5

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == pytest.approx(3.0)


def test_division_real():
    # Arrange
    a, b = 5, 2

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == pytest.approx(2.5)


def test_division_elemento_neutro():
    # Arrange
    a, b = 7, 1

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == 7


def test_division_numerador_cero():
    # Arrange
    a, b = 0, 7

    # Act
    resultado = calculadora.dividir(a, b)

    # Assert
    assert resultado == 0


def test_division_entre_cero():
    # Arrange
    a, b = 7, 0

    # Act & Assert
    with pytest.raises(ZeroDivisionError):
        calculadora.dividir(a, b)


def test_division_cero_entre_cero():
    # Arrange
    a, b = 0, 0

    # Act & Assert
    with pytest.raises(ZeroDivisionError):
        calculadora.dividir(a, b)


@pytest.mark.parametrize(
    "numero, esperado",
    [
        (25, 5),
        (2, 1.414213562373),
        (3, 1.732050807569),
        (0, 0),
        (1, 1),
        (2.25, 1.5),
        (0.04, 0.2),
        (1000000, 1000),
        (0.000001, 0.001),
    ],
)
def test_raiz_cuadrada_precision(numero, esperado):
    # Arrange
    tolerancia = 0.001

    # Act
    resultado = calculadora.raiz_cuadrada(numero)

    # Assert
    assert abs(resultado - esperado) < tolerancia


def test_raiz_cuadrada_negativa():
    # Arrange
    numero = -4

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.raiz_cuadrada(numero)


@pytest.mark.parametrize(
    "numero",
    [float("inf"), float("-inf"), float("nan")],
)
def test_raiz_cuadrada_no_finita(numero):
    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.raiz_cuadrada(numero)


@pytest.mark.parametrize(
    "numero, esperado",
    [
        (0, 1.0),
        (1, 2.718281828459045),
        (-1, 0.3678794411714423),
        (2, 7.389056098930650),
        (-2, 0.1353352832366127),
        (0.5, 1.648721270700128),
        (-0.5, 0.6065306597126334),
        (5, 148.4131591025766),
        (-5, 0.006737946999085467),
        (10, 22026.465794806718),
        (-10, 0.00004539992976248485),
        (20, 485165195.4097903),
        (-20, 0.000000002061153622438558),
    ],
)
def test_exponencial_precision(numero, esperado):
    # Arrange
    tolerancia = 0.001

    # Act
    resultado = calculadora.exponencial(numero)

    # Assert
    assert abs(resultado - esperado) < tolerancia
    assert resultado == pytest.approx(
        esperado, rel=1e-9, abs=0
    )


@pytest.mark.parametrize(
    "numero",
    [float("inf"), float("-inf"), float("nan")],
)
def test_exponencial_no_finita(numero):
    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.exponencial(numero)
