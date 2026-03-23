# Referencia FIRST / FOLLOW

## Expresiones (Dragon Book §4.4)

Producciones:

- `E  -> T EP`
- `EP -> + T EP | ε`
- `T  -> F TP`
- `TP -> * F TP | ε`
- `F  -> ( E ) | id`

### FIRST

| NT | FIRST |
|----|--------|
| E | `(`, `id` |
| EP | `+`, ε |
| T | `(`, `id` |
| TP | `*`, ε |
| F | `(`, `id` |

### FOLLOW

(`$` = fin de entrada.)

| NT | FOLLOW |
|----|----------|
| E | `)`, `$` |
| EP | `)`, `$` |
| T | `+`, `)`, `$` |
| TP | `+`, `)`, `$` |
| F | `*`, `+`, `)`, `$` |

## Gramática con ε

- `S -> A B`, `A -> a | ε`, `B -> b | ε`

FIRST(A) = {a, ε}, FIRST(B) = {b, ε}, FIRST(S) = {a, b, ε}.  
FOLLOW(S) = {$}, FOLLOW(A) = {b, $}, FOLLOW(B) = {$}.
