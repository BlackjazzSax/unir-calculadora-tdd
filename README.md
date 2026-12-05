# Calculadora científica TDD

## Información académica

- Universidad: UNIR México.
- Asignatura: Metodologías de Desarrollo de Software.
- Actividad: Calidad del software.
- Profesor: Daniel Sánchez Osnaya.
- Autor: Juan Pablo Hernández Álvarez.
- Versión: 1.0.0.

## Descripción

Calculadora científica desarrollada en Python aplicando
Test-Driven Development (TDD) y el patrón de pruebas AAA
(Arrange, Act, Assert).

## Funcionalidades

- Suma de números reales.
- Resta de números reales.
- Multiplicación.
- División real.
- Raíz cuadrada mediante Newton-Raphson.
- Exponencial de base e mediante la serie de Taylor.
- Interfaz interactiva de consola.
- Manejo de excepciones y validación de entradas.

Los algoritmos científicos reutilizan las cuatro operaciones
básicas sin utilizar bibliotecas matemáticas.

## Tecnologías

- Python 3.12.
- pytest 9.2.0.
- Git.
- Gitea y GitHub.

## Instalación

```bash
git clone https://github.com/BlackjazzSax/unir-calculadora-tdd.git
cd unir-calculadora-tdd
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows, utilizar `python -m venv .venv` para crear el
entorno y `.venv\Scripts\Activate.ps1` para activarlo antes
de instalar las dependencias.

## Ejecución

```bash
python -m src.cli
```

## Pruebas automatizadas

```bash
python -m pytest -v
```

| Categoría | Pruebas superadas |
|---|---:|
| Suma | 5 |
| Resta | 6 |
| Multiplicación | 7 |
| División | 9 |
| Raíz cuadrada | 13 |
| Exponencial | 16 |
| Interfaz de consola | 12 |
| Robustez y límites | 7 |
| Total | 75 |

Resultado verificado: 75 de 75 pruebas satisfactorias.

## Metodología TDD

El desarrollo siguió ciclos incrementales:

1. RED: escribir y ejecutar pruebas que inicialmente fallan.
2. GREEN: implementar la funcionalidad necesaria.
3. REFACTOR: revisar y mejorar el código cuando sea necesario.

El historial Git conserva los commits de cada ciclo.

## Precisión numérica

Se realizaron 1414 comprobaciones adicionales.

| Algoritmo | Comprobaciones | Error absoluto máximo |
|---|---:|---:|
| Raíz cuadrada | 1013 | 1.136868377216e-13 |
| Exponencial | 401 | 4.947185516357e-06 |

La tolerancia requerida es inferior a 0.001.

La raíz cuadrada se evaluó con valores entre 0 y 1000000,
incluyendo valores positivos muy pequeños.

La exponencial se evaluó entre -20 y 20, con pasos de 0.1.

La biblioteca math se utilizó exclusivamente como referencia
externa para verificar los resultados, no en la implementación.

## Robustez y limitaciones

- Control de división entre cero.
- Rechazo de raíces cuadradas negativas.
- Validación de números no finitos en la interfaz y las
  funciones científicas.
- Manejo de desbordamiento numérico en la interfaz.
- Recuperación después de errores.
- Cierre controlado de la aplicación.

La precisión está limitada por la representación float.
El subdesbordamiento de la exponencial puede producir 0.0.
La precisión experimental corresponde a los valores evaluados
y no constituye una garantía para todos los números reales.

## Estructura

- src/calculadora.py: motor matemático.
- src/cli.py: interfaz de usuario.
- tests/test_calculadora.py: pruebas matemáticas.
- tests/test_cli.py: pruebas de interfaz.
- tests/test_limites.py: pruebas de robustez.
- requirements.txt: dependencias.

## Repositorio público

https://github.com/BlackjazzSax/unir-calculadora-tdd

Proyecto desarrollado con fines académicos.
