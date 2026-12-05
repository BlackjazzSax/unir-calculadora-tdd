import pytest

from src import calculadora, cli


def test_exponencial_desbordamiento():
    with pytest.raises(OverflowError):
        calculadora.exponencial(710)


def test_exponencial_subdesbordamiento():
    resultado = calculadora.exponencial(-1000)
    assert resultado == 0.0


@pytest.mark.parametrize(
    "entradas",
    [
        ["1", "1e308", "1e308", "0"],
        ["3", "1e308", "2", "0"],
        ["6", "710", "0"],
    ],
)
def test_cli_desbordamiento(monkeypatch, capsys, entradas):
    datos = iter(entradas)
    monkeypatch.setattr(
        "builtins.input", lambda _: next(datos)
    )

    cli.main()

    salida = capsys.readouterr().out
    assert "Error:" in salida
    assert "Resultado:" not in salida


def test_cli_recuperacion_despues_de_error(monkeypatch, capsys):
    datos = iter(["4", "7", "0", "1", "5", "3", "0"])
    monkeypatch.setattr(
        "builtins.input", lambda _: next(datos)
    )

    cli.main()

    salida = capsys.readouterr().out
    assert "Error:" in salida
    assert "Resultado: 8.0" in salida
    assert "Hasta pronto" in salida


def test_cli_fin_de_entrada(monkeypatch, capsys):
    def finalizar_entrada(_):
        raise EOFError

    monkeypatch.setattr(
        "builtins.input", finalizar_entrada
    )

    cli.main()

    assert "Hasta pronto" in capsys.readouterr().out
