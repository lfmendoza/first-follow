"""Interfaz de línea de comandos."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from first_follow import __version__
from first_follow.first_sets import FirstResult, compute_first
from first_follow.follow_sets import FollowResult, compute_follow
from first_follow.grammar import Grammar
from first_follow.printer import print_first_sets, print_follow_sets, print_grammar, print_separator


def _configure_stdio_utf8() -> None:
    """Evita UnicodeEncodeError en consolas Windows (cp1252) con símbolos y tablas Unicode."""
    for stream in (sys.stdout, sys.stderr):
        if stream is None:
            continue
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError, TypeError, AttributeError):
            pass


def _grammar_to_json_dict(
    grammar: Grammar,
    first: FirstResult,
    follow: FollowResult,
    *,
    label: str | None = None,
) -> dict:
    out: dict = {
        "version": __version__,
        "grammar": {
            "start": grammar.start_symbol,
            "non_terminals": sorted(grammar.non_terminals),
            "terminals": sorted(grammar.terminals),
            "productions": [str(p) for p in grammar.productions],
        },
        "first": {k: sorted(v) for k, v in sorted(first.sets.items())},
        "follow": {k: sorted(v) for k, v in sorted(follow.sets.items())},
    }
    if label is not None:
        out["label"] = label
    return out


def analyze_grammar(
    productions: list[str],
    *,
    label: str = "",
    trace: bool = False,
    json_out: bool = False,
) -> tuple[Grammar, FirstResult, FollowResult]:
    if label and not json_out:
        print()
        print(f"{'#' * 70}")
        print(f"#  {label}")
        print(f"{'#' * 70}")

    grammar = Grammar(productions)
    first = compute_first(grammar, trace=trace)
    follow = compute_follow(grammar, first, trace=trace)

    if json_out:
        payload = {
            "version": __version__,
            "grammar": {
                "start": grammar.start_symbol,
                "non_terminals": sorted(grammar.non_terminals),
                "terminals": sorted(grammar.terminals),
                "productions": [str(p) for p in grammar.productions],
            },
            "first": {k: sorted(v) for k, v in sorted(first.sets.items())},
            "follow": {k: sorted(v) for k, v in sorted(follow.sets.items())},
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print_grammar(grammar)
        print_first_sets(grammar, first)
        print_follow_sets(grammar, follow)
        print_separator("═")

    return grammar, first, follow


def _read_lines_from_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return [line for line in text.splitlines() if line.strip()]


def run_examples(trace: bool, json_out: bool) -> None:
    examples: list[tuple[str, list[str]]] = [
        (
            "Ejemplo 1: Expresiones aritméticas (Dragon Book §4.4)",
            [
                "E  -> T EP",
                "EP -> + T EP | ε",
                "T  -> F TP",
                "TP -> * F TP | ε",
                "F  -> ( E ) | id",
            ],
        ),
        (
            "Ejemplo 2: Gramática simple con ε-producciones",
            [
                "S -> A B",
                "A -> a | ε",
                "B -> b | ε",
            ],
        ),
        (
            "Ejemplo 3: Gramática con recursión",
            [
                "S -> A a | b",
                "A -> A c | S d | ε",
            ],
        ),
    ]
    if json_out:
        batch = []
        for label, prods in examples:
            grammar = Grammar(prods)
            first = compute_first(grammar, trace=False)
            follow = compute_follow(grammar, first, trace=False)
            batch.append(_grammar_to_json_dict(grammar, first, follow, label=label))
        print(json.dumps(batch, ensure_ascii=False, indent=2))
        return

    for label, prods in examples:
        analyze_grammar(prods, label=label, trace=trace, json_out=False)


def run_interactive(trace: bool, json_out: bool) -> None:
    if not json_out:
        print()
        print_separator("═")
        print("  MODO INTERACTIVO")
        print("  Ingrese sus producciones (una por línea).")
        print("  Formato: A -> α β | γ δ")
        print("  Use 'ε' para epsilon. Línea vacía para finalizar.")
        print_separator("═")
        print()

    user: list[str] = []
    while True:
        try:
            line = input("  > ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line.strip():
            break
        user.append(line)

    if user:
        analyze_grammar(user, label="Gramática del usuario", trace=trace, json_out=json_out)
    elif not json_out:
        print("  No se ingresaron producciones. Fin del programa.")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="first-follow",
        description="Calcula conjuntos FIRST y FOLLOW (GLC, punto fijo).",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument(
        "-g",
        "--grammar",
        type=Path,
        metavar="FILE",
        help="Archivo de texto con una producción por línea.",
    )
    p.add_argument(
        "-t",
        "--trace",
        action="store_true",
        help="Incluir traza del algoritmo de punto fijo.",
    )
    p.add_argument(
        "--json",
        action="store_true",
        help="Salida en JSON (sin tablas ASCII).",
    )
    p.add_argument(
        "--examples",
        action="store_true",
        help="Ejecutar los ejemplos incluidos (Dragon Book y otros).",
    )
    p.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Leer producciones desde stdin tras el prompt.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    _configure_stdio_utf8()
    args = build_parser().parse_args(argv)

    if args.grammar is not None:
        if not args.grammar.is_file():
            print(f"Error: no existe el archivo: {args.grammar}", file=sys.stderr)
            return 1
        lines = _read_lines_from_file(args.grammar)
        analyze_grammar(lines, label=args.grammar.name, trace=args.trace, json_out=args.json)
        return 0

    if args.interactive:
        run_interactive(trace=args.trace, json_out=args.json)
        return 0

    if args.examples:
        run_examples(trace=args.trace, json_out=args.json)
        return 0

    run_examples(trace=args.trace, json_out=args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
