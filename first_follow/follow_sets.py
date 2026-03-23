"""
Conjuntos FOLLOW (Dragon Book §4.4.2).

Invariante: en producciones A → α B β, si β es la tupla solo con ε, se trata como
sufijo “vacío” en el sentido práctico: se aplica la propagación FOLLOW(A) → FOLLOW(B),
coherente con FIRST((ε)) = {ε}.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from first_follow.constants import END_MARKER, EPSILON
from first_follow.first_sets import FirstResult
from first_follow.grammar import Grammar, Production


@dataclass(frozen=True, slots=True)
class FollowResult:
    _sets: Mapping[str, frozenset[str]]
    trace: tuple[str, ...]

    def of(self, non_terminal: str) -> frozenset[str]:
        return self._sets.get(non_terminal, frozenset())

    @property
    def sets(self) -> Mapping[str, frozenset[str]]:
        return self._sets


def compute_follow(
    grammar: Grammar,
    first: FirstResult,
    *,
    trace: bool = False,
) -> FollowResult:
    sets: dict[str, set[str]] = {nt: set() for nt in grammar.non_terminals}
    trace_lines: list[str] = []

    start = grammar.start_symbol
    if start is None:
        raise RuntimeError("Gramática sin símbolo inicial.")
    sets[start].add(END_MARKER)
    if trace:
        trace_lines.append(
            f"  Regla 1: Se añade {END_MARKER} a "
            f"FOLLOW({start}) [símbolo inicial]"
        )

    iteration = 0
    changed = True
    while changed:
        changed = False
        iteration += 1
        for prod in grammar.productions:
            if _apply_follow_production(grammar, first, sets, prod, iteration, trace, trace_lines):
                changed = True

    frozen = {k: frozenset(v) for k, v in sets.items()}
    return FollowResult(_sets=frozen, trace=tuple(trace_lines))


def _apply_follow_production(
    grammar: Grammar,
    first: FirstResult,
    sets: dict[str, set[str]],
    prod: Production,
    iteration: int,
    trace: bool,
    trace_lines: list[str],
) -> bool:
    any_changed = False
    rhs = prod.rhs

    for i, symbol in enumerate(rhs):
        if not grammar.is_non_terminal(symbol):
            continue

        b = symbol
        beta = rhs[i + 1 :]
        before = frozenset(sets[b])

        if beta and beta != (EPSILON,):
            first_beta = first.of_string(beta)
            sets[b] |= first_beta - {EPSILON}
            if EPSILON in first_beta:
                sets[b] |= sets[prod.lhs]
        else:
            sets[b] |= sets[prod.lhs]

        if sets[b] != before:
            any_changed = True
            if trace:
                added = sets[b] - before
                if beta and beta != (EPSILON,):
                    ctx = (
                        f"{prod.lhs} → …{b} {' '.join(beta)}: "
                        f"FIRST({' '.join(beta)}) aporta a FOLLOW({b})"
                    )
                else:
                    ctx = (
                        f"{prod.lhs} → …{b} [final]: "
                        f"FOLLOW({prod.lhs}) se propaga a FOLLOW({b})"
                    )
                trace_lines.append(
                    f"  Iter {iteration}: {ctx}  →  "
                    f"se añade {{ {', '.join(sorted(added))} }}"
                )

    return any_changed
