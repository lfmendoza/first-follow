"""Salida en consola para gramática, FIRST y FOLLOW."""

from __future__ import annotations

from collections.abc import Iterable

from first_follow.first_sets import FirstResult
from first_follow.follow_sets import FollowResult
from first_follow.grammar import Grammar


def format_set(s: Iterable[str]) -> str:
    lst = sorted(s)
    if not lst:
        return "{ }"
    return "{ " + ", ".join(lst) + " }"


def print_separator(char: str = "─", width: int = 70) -> None:
    print(char * width)


def print_header(title: str) -> None:
    print()
    print_separator("═")
    print(f"  {title}")
    print_separator("═")


def print_grammar(grammar: Grammar) -> None:
    print_header("GRAMÁTICA LIBRE DE CONTEXTO")
    print("  G = (N, Σ, P, S)")
    print()
    print(f"  S (Símbolo inicial) : {grammar.start_symbol}")
    print(f"  N (No terminales)   : {format_set(grammar.non_terminals)}")
    print(f"  Σ (Terminales)      : {format_set(grammar.terminals)}")
    print()
    print("  P (Producciones):")
    for i, p in enumerate(grammar.productions, 1):
        print(f"    {i:>3}. {p}")
    print()


def print_first_sets(grammar: Grammar, first: FirstResult) -> None:
    print_header("CONJUNTOS FIRST")
    print()

    nts = sorted(grammar.non_terminals)
    max_nt = max(len(nt) for nt in nts)
    col_w = max(max_nt, 12)

    print(f"  {'No Terminal':<{col_w}}  │  FIRST")
    print(f"  {'─' * col_w}──┼──{'─' * 30}")

    for nt in nts:
        print(f"  {nt:<{col_w}}  │  {format_set(first.of_symbol(nt))}")

    print()

    if first.trace:
        print("  Traza del algoritmo (punto fijo):")
        for step in first.trace:
            print(f"  {step}")
        print()


def print_follow_sets(grammar: Grammar, follow: FollowResult) -> None:
    print_header("CONJUNTOS FOLLOW")
    print()

    nts = sorted(grammar.non_terminals)
    max_nt = max(len(nt) for nt in nts)
    col_w = max(max_nt, 12)

    print(f"  {'No Terminal':<{col_w}}  │  FOLLOW")
    print(f"  {'─' * col_w}──┼──{'─' * 30}")

    for nt in nts:
        print(f"  {nt:<{col_w}}  │  {format_set(follow.of(nt))}")

    print()

    if follow.trace:
        print("  Traza del algoritmo (punto fijo):")
        for step in follow.trace:
            print(f"  {step}")
        print()
