import pytest

from src import cli


@pytest.mark.parametrize(
    "entradas, esperado",
    [
        (["1", "5", "3", "0"], "8.0"),
        (["2", "8", "3", "0"], "5.0"),
        (["3", "5", "3", "0"], "15.0"),
        (["4", "5", "2", "0"], "2.5"),
        (["5", "25", "0"], "5.0"),
        (["6", "0", "0"], "1.0"),
    ],
)
def test_cli_operaciones(monkeypatch, capsys, entradas, esperado):
    # Arrange
    datos = iter(entradas)
    monkeypatch.setattr(
        "builtins.input", lambda _: next(datos)
    )

    # Act
    cli.main()

    # Assert
    salida = capsys.readouterr().out
    assert f"Resultado: {esperado}" in salida


@pytest.mark.parametrize(
    "entradas",
    [
        ["9", "0"],
        ["1", "abc", "0"],
        ["4", "7", "0", "0"],
        ["5", "-4", "0"],
        ["6", "inf", "0"],
    ],
)
def test_cli_errores(monkeypatch, capsys, entradas):
    # Arrange
    datos = iter(entradas)
    monkeypatch.setattr(
        "builtins.input", lambda _: next(datos)
    )

    # Act
    cli.main()

    # Assert
    salida = capsys.readouterr().out
    assert "Error:" in salida
    assert "Resultado:" not in salida


def test_cli_salir(monkeypatch, capsys):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: "0")

    # Act
    cli.main()

    # Assert
    assert "Hasta pronto" in capsys.readouterr().out
