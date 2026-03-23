"""Pruebas de FIRST/FOLLOW frente a tablas de referencia y errores de entrada."""

from __future__ import annotations

import pytest
from first_follow.constants import END_MARKER, EPSILON
from first_follow.first_sets import compute_first
from first_follow.follow_sets import compute_follow
from first_follow.grammar import Grammar

EPS = EPSILON


def test_dragon_book_expression_grammar() -> None:
    prods = [
        "E  -> T EP",
        "EP -> + T EP | ε",
        "T  -> F TP",
        "TP -> * F TP | ε",
        "F  -> ( E ) | id",
    ]
    g = Grammar(prods)
    first = compute_first(g)
    follow = compute_follow(g, first)

    assert first.of_symbol("E") == frozenset({"(", "id"})
    assert first.of_symbol("EP") == frozenset({"+", EPS})
    assert first.of_symbol("T") == frozenset({"(", "id"})
    assert first.of_symbol("TP") == frozenset({"*", EPS})
    assert first.of_symbol("F") == frozenset({"(", "id"})

    assert follow.of("E") == frozenset({")", END_MARKER})
    assert follow.of("EP") == frozenset({")", END_MARKER})
    assert follow.of("T") == frozenset({"+", ")", END_MARKER})
    assert follow.of("TP") == frozenset({"+", ")", END_MARKER})
    assert follow.of("F") == frozenset({"*", "+", ")", END_MARKER})


def test_epsilon_grammar() -> None:
    prods = [
        "S -> A B",
        "A -> a | ε",
        "B -> b | ε",
    ]
    g = Grammar(prods)
    first = compute_first(g)
    follow = compute_follow(g, first)

    assert first.of_symbol("A") == frozenset({"a", EPS})
    assert first.of_symbol("B") == frozenset({"b", EPS})
    assert first.of_symbol("S") == frozenset({"a", "b", EPS})

    assert follow.of("S") == frozenset({END_MARKER})
    assert follow.of("A") == frozenset({"b", END_MARKER})
    assert follow.of("B") == frozenset({END_MARKER})


def test_recursive_grammar() -> None:
    prods = [
        "S -> A a | b",
        "A -> A c | S d | ε",
    ]
    g = Grammar(prods)
    first = compute_first(g)
    follow = compute_follow(g, first)

    assert first.of_symbol("S") == frozenset({"a", "b", "c"})
    assert first.of_symbol("A") == frozenset({"a", "b", "c", EPS})

    assert follow.of("S") == frozenset({END_MARKER, "d"})
    assert follow.of("A") == frozenset({"a", "c"})


def test_compute_first_idempotent() -> None:
    g = Grammar(["S -> a"])
    a = compute_first(g)
    b = compute_first(g)
    assert a.sets == b.sets


def test_invalid_production_raises() -> None:
    with pytest.raises(ValueError, match="->"):
        Grammar(["S x a"])


def test_empty_grammar_raises() -> None:
    with pytest.raises(ValueError, match="producciones"):
        Grammar([])


def test_configure_stdio_utf8_is_safe() -> None:
    from first_follow.cli import _configure_stdio_utf8

    _configure_stdio_utf8()


def test_first_of_string_concat() -> None:
    g = Grammar(
        [
            "S -> A B",
            "A -> a | ε",
            "B -> b",
        ]
    )
    first = compute_first(g)
    assert first.of_string(("A", "B")) == frozenset({"a", "b"})
