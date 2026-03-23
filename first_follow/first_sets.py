"""
Conjuntos FIRST (Dragon Book §4.4.2): punto fijo hasta convergencia.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from first_follow.constants import EPSILON
from first_follow.grammar import Grammar, Production


def _apply_first_production(sets: dict[str, set[str]], prod: Production) -> None:
    lhs = prod.lhs
    rhs = prod.rhs

    if rhs == (EPSILON,):
        sets[lhs].add(EPSILON)
        return

    all_have_epsilon = True
    for symbol in rhs:
        symbol_first = sets.get(symbol, set())
        sets[lhs] |= symbol_first - {EPSILON}
        if EPSILON not in symbol_first:
            all_have_epsilon = False
            break

    if all_have_epsilon:
        sets[lhs].add(EPSILON)


@dataclass(frozen=True, slots=True)
class FirstResult:
    """Resultado inmutable del cálculo de FIRST; incluye terminales y ε en el mapa."""

    _sets: Mapping[str, frozenset[str]]
    trace: tuple[str, ...]

    def of_symbol(self, symbol: str) -> frozenset[str]:
        return self._sets.get(symbol, frozenset())

    def of_string(self, symbols: tuple[str, ...]) -> frozenset[str]:
        """FIRST(α) para α = X₁ … Xₙ."""
        result: set[str] = set()
        all_have_epsilon = True
        for symbol in symbols:
            sym_first = set(self.of_symbol(symbol))
            result |= sym_first - {EPSILON}
            if EPSILON not in sym_first:
                all_have_epsilon = False
                break
        if all_have_epsilon:
            result.add(EPSILON)
        return frozenset(result)

    @property
    def sets(self) -> Mapping[str, frozenset[str]]:
        return self._sets


def compute_first(grammar: Grammar, *, trace: bool = False) -> FirstResult:
    """Calcula FIRST para todos los símbolos (terminales, no terminales y ε como clave)."""
    sets: dict[str, set[str]] = {}
    trace_lines: list[str] = []

    for t in grammar.terminals:
        sets[t] = {t}
    sets[EPSILON] = {EPSILON}
    for nt in grammar.non_terminals:
        sets[nt] = set()

    iteration = 0
    changed = True
    while changed:
        changed = False
        iteration += 1
        for prod in grammar.productions:
            before = frozenset(sets[prod.lhs])
            _apply_first_production(sets, prod)
            if sets[prod.lhs] != before:
                changed = True
                if trace:
                    added = sets[prod.lhs] - before
                    trace_lines.append(
                        f"  Iter {iteration}: {prod}  →  "
                        f"se añade {{ {', '.join(sorted(added))} }} a FIRST({prod.lhs})"
                    )

    frozen = {k: frozenset(v) for k, v in sets.items()}
    return FirstResult(_sets=frozen, trace=tuple(trace_lines))
