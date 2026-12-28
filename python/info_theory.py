"""Entropía finita, entropía condicional e información mutua."""

from __future__ import annotations

import math
from collections import Counter
from typing import Iterable, Tuple, TypeVar

T = TypeVar("T")
U = TypeVar("U")


def entropy_bits(probs: Iterable[float]) -> float:
    total = 0.0
    h = 0.0
    for p in probs:
        if p < 0.0:
            raise ValueError("Probabilidad negativa")
        if p > 0.0:
            total += p
            h -= p * math.log2(p)
    if not math.isclose(total, 1.0, rel_tol=1e-9, abs_tol=1e-9):
        raise ValueError(f"Probabilidades no suman 1.0: {total}")
    return h


def conditional_entropy_from_pairs(pairs: Iterable[Tuple[T, U]]) -> float:
    items = list(pairs)
    if not items:
        raise ValueError("Lista vacía")
    n = len(items)
    by_y: dict[U, Counter[T]] = {}
    for x, y in items:
        by_y.setdefault(y, Counter())[x] += 1
    h_xy = 0.0
    for counts in by_y.values():
        m = sum(counts.values())
        h_xy += (m / n) * entropy_bits([c / m for c in counts.values()])
    return h_xy


def mutual_information_from_pairs(pairs: Iterable[Tuple[T, U]]) -> float:
    items = list(pairs)
    if not items:
        raise ValueError("Lista vacía")
    n = len(items)
    x_counts = Counter(x for x, _ in items)
    hx = entropy_bits([c / n for c in x_counts.values()])
    return max(0.0, hx - conditional_entropy_from_pairs(items))
