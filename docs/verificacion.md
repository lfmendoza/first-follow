# Verificación de FIRST y FOLLOW

Este documento complementa el [README](../README.md) con **resultados esperados** para contrastar manualmente (o en exámenes) con la salida del programa.

## Cómo verificar

1. Active el venv e instale el proyecto: `pip install -e ".[dev]"`.
2. Ejecute `pytest -q` — todas las pruebas deben pasar.
3. Opcional: ejecute `python -m first_follow --grammar examples/expr.txt` y compare con las tablas siguientes.

## Ejemplo: expresiones aritméticas (Dragon Book §4.4)

Gramática (símbolos como en el código: `EP`, `TP`, terminales `+`, `*`, `(`, `)`, `id`):

- `E  -> T EP`
- `EP -> + T EP | ε`
- `T  -> F TP`
- `TP -> * F TP | ε`
- `F  -> ( E ) | id`

### FIRST (no terminales)

| No terminal | FIRST |
|-------------|--------|
| E | `(`, `id` |
| EP | `+`, ε |
| T | `(`, `id` |
| TP | `*`, ε |
| F | `(`, `id` |

### FOLLOW

| No terminal | FOLLOW |
|-------------|--------|
| E | `)`, `$` |
| EP | `)`, `$` |
| T | `+`, `)`, `$` |
| TP | `+`, `)`, `$` |
| F | `*`, `+`, `)`, `$` |

Nota: en el código, el marcador de fin de entrada es `$` (`END_MARKER`).

## Ejemplo con ε-producciones

- `S -> A B`
- `A -> a | ε`
- `B -> b | ε`

**FIRST:** `FIRST(A) = {a, ε}`, `FIRST(B) = {b, ε}`, `FIRST(S) = {a, b, ε}`.

**FOLLOW:** `FOLLOW(S) = {$}`, `FOLLOW(A) = {b, $}`, `FOLLOW(B) = {$}`.

## Invariantes del algoritmo

- Tras convergencia, **una iteración adicional** no modifica ningún conjunto (comprobado en tests mediante dos llamadas independientes a `compute_first` sobre la misma gramática).
- Para todo no terminal `A`, los elementos de `FOLLOW(A)` son terminales o `$`.
