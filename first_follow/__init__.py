"""Cálculo de conjuntos FIRST y FOLLOW para gramáticas libres de contexto."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from first_follow.constants import END_MARKER, EPSILON
from first_follow.first_sets import FirstResult, compute_first
from first_follow.follow_sets import FollowResult, compute_follow
from first_follow.grammar import Grammar, Production

try:
    __version__ = version("first-follow")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = [
    "END_MARKER",
    "EPSILON",
    "Grammar",
    "Production",
    "FirstResult",
    "FollowResult",
    "compute_first",
    "compute_follow",
    "__version__",
]
