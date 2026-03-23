"""Modelo de gramática libre de contexto G = (N, T, P, S)."""

from __future__ import annotations

from dataclasses import dataclass

from first_follow.constants import EPSILON


@dataclass(frozen=True, slots=True)
class Production:
    """Producción A → α; α es una secuencia de símbolos (tokens separados por espacios)."""

    lhs: str
    rhs: tuple[str, ...]

    def __repr__(self) -> str:
        return f"{self.lhs} → {' '.join(self.rhs)}"


class Grammar:
    """Gramática construida desde líneas de texto 'A -> α | β' (símbolos separados por espacios)."""

    def __init__(self, raw_productions: list[str]) -> None:
        self.productions: list[Production] = []
        self.non_terminals: set[str] = set()
        self.terminals: set[str] = set()
        self.start_symbol: str | None = None

        self._parse(raw_productions)
        self._classify_symbols()
        self._validate()

    def _parse(self, raw_productions: list[str]) -> None:
        for line in raw_productions:
            line = line.strip()
            if not line or line.startswith("//"):
                continue

            if "->" in line:
                lhs, rhs_text = line.split("->", 1)
            elif "→" in line:
                lhs, rhs_text = line.split("→", 1)
            else:
                msg = f"Producción inválida (falta '->' o '→'): {line}"
                raise ValueError(msg)

            lhs = lhs.strip()
            if not lhs:
                raise ValueError(f"Lado izquierdo vacío en: {line}")

            if self.start_symbol is None:
                self.start_symbol = lhs

            self.non_terminals.add(lhs)

            for alt in rhs_text.split("|"):
                symbols = tuple(alt.strip().split())
                if not symbols:
                    raise ValueError(f"Alternativa vacía en producción: {line}")
                self.productions.append(Production(lhs, symbols))

    def _classify_symbols(self) -> None:
        for prod in self.productions:
            for symbol in prod.rhs:
                if symbol != EPSILON and symbol not in self.non_terminals:
                    self.terminals.add(symbol)

    def _validate(self) -> None:
        if not self.productions:
            raise ValueError("La gramática no tiene producciones.")
        if self.start_symbol is None:
            raise ValueError("No se pudo determinar el símbolo inicial.")

    def is_terminal(self, symbol: str) -> bool:
        return symbol in self.terminals

    def is_non_terminal(self, symbol: str) -> bool:
        return symbol in self.non_terminals

    def productions_for(self, non_terminal: str) -> list[Production]:
        return [p for p in self.productions if p.lhs == non_terminal]

    def __repr__(self) -> str:
        lines = [
            "Gramática Libre de Contexto",
            f"  Símbolo inicial : {self.start_symbol}",
            f"  No terminales   : {{ {', '.join(sorted(self.non_terminals))} }}",
            f"  Terminales      : {{ {', '.join(sorted(self.terminals))} }}",
            "  Producciones    :",
        ]
        for i, p in enumerate(self.productions, 1):
            lines.append(f"    {i}. {p}")
        return "\n".join(lines)
