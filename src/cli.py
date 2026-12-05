"""Interfaz de consola de la calculadora científica."""

from src import calculadora


def mostrar_menu() -> None:
    """Muestra las operaciones disponibles."""
    print("\n" + "=" * 40)
    print("       CALCULADORA CIENTÍFICA")
    print("              UNIR México")
    print("=" * 40)
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Raíz cuadrada")
    print("6. Exponencial (e^x)")
    print("0. Salir")
    print("=" * 40)


def leer_numero(mensaje: str) -> float:
    """Lee y valida un número real finito."""
    numero = float(input(mensaje))

    if not float("-inf") < numero < float("inf"):
        raise ValueError("Introduce un número real finito.")

    return numero


def main() -> None:
    """Ejecuta el menú interactivo de la calculadora."""
    operaciones_binarias = {
        "1": calculadora.sumar,
        "2": calculadora.restar,
        "3": calculadora.multiplicar,
        "4": calculadora.dividir,
    }

    operaciones_unarias = {
        "5": calculadora.raiz_cuadrada,
        "6": calculadora.exponencial,
    }

    while True:
        mostrar_menu()

        try:
            opcion = input("Selecciona una opción: ").strip()

            if opcion == "0":
                print("Hasta pronto")
                break

            if opcion in operaciones_binarias:
                a = leer_numero("Introduce el primer número: ")
                b = leer_numero("Introduce el segundo número: ")
                resultado = operaciones_binarias[opcion](a, b)

            elif opcion in operaciones_unarias:
                numero = leer_numero("Introduce un número: ")
                resultado = operaciones_unarias[opcion](numero)

            else:
                raise ValueError("Opción no válida.")

            if not float("-inf") < resultado < float("inf"):
                raise OverflowError("Resultado fuera del rango numérico.")

            print(f"\nResultado: {resultado}")

        except (ValueError, ZeroDivisionError,
                OverflowError, RuntimeError) as error:
            print(f"\nError: {error}")

        except (KeyboardInterrupt, EOFError):
            print("\nHasta pronto")
            break


if __name__ == "__main__":
    main()
