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
