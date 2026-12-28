"""Verificadores exactos fail-closed y rutinas numéricas reproducibles."""

from __future__ import annotations

import hashlib
import math
import random
from typing import Callable, Optional, Tuple

Point = Optional[Tuple[int, int]]


def sieve(limit: int) -> list[int]:
    if limit < 2:
        return []
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0] = 0
    bs[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if bs[i]:
            bs[i * i :: i] = b"\x00" * len(bs[i * i :: i])
    return [i for i, v in enumerate(bs) if v]


def segmented_sieve(lo: int, hi: int, anchors: list[int]) -> list[int]:
    if hi < lo or hi < 2:
        return []
    lo_eff = max(lo, 2)
    size = hi - lo_eff + 1
    alive = bytearray(b"\x01") * size
    for p in anchors:
        if p < 2:
            raise ValueError("Las anclas deben ser enteros >= 2")
        start = max(p * p, ((lo_eff + p - 1) // p) * p)
        if start <= hi:
            offset = start - lo_eff
            alive[offset::p] = b"\x00" * len(alive[offset::p])
    return [lo_eff + i for i, v in enumerate(alive) if v]


def wheel30_residues() -> tuple[int, ...]:
    return tuple(r for r in range(30) if math.gcd(r, 30) == 1)


def mertens_product(bound: int) -> float:
    prod = 1.0
    for p in sieve(bound):
        prod *= (p - 1) / p
    return prod


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_primes:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits: int, rng: random.Random) -> int:
    if bits < 2:
        raise ValueError("bits debe ser >= 2")
    while True:
        candidate = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(candidate):
            return candidate


def semiprime(bits: int, rng: random.Random, bound: int = 1000) -> int:
    if bits < 16:
        raise ValueError("bits debe ser >= 16")
    half_p = bits // 2
    half_q = bits - half_p
    anchors = sieve(bound)
    while True:
        p = random_prime(half_p, rng)
        q = random_prime(half_q, rng)
        if p == q or abs(p - q) < (1 << (bits // 4)):
            continue
        if all(p % a != 0 and q % a != 0 for a in anchors):
            return p * q


def fail_closed_verify(candidate: object, predicate: Callable[[object], bool]) -> bool:
    try:
        ok = predicate(candidate)
    except Exception:
        return False
    return ok is True


def verify_divisor(n: int, d: int) -> bool:
    return fail_closed_verify(
        d, lambda x: isinstance(x, int) and n > 3 and 1 < x < n and (n % x == 0)
    )


class Curve:
    """Curva elíptica corta de Weierstrass: y^2 = x^3 + ax + b (mod p)."""

    def __init__(self, p: int, a: int, b: int) -> None:
        if p <= 3 or not is_prime(p):
            raise ValueError("p debe ser primo > 3")
        if (4 * a * a * a + 27 * b * b) % p == 0:
            raise ValueError("Curva singular")
        self.p = p
        self.a = a % p
        self.b = b % p

    def is_on_curve(self, P: Point) -> bool:
        if P is None:
            return True
        x, y = P
        return (y * y) % self.p == (x * x * x + self.a * x + self.b) % self.p

    def neg(self, P: Point) -> Point:
        return None if P is None else (P[0] % self.p, (-P[1]) % self.p)

    def add(self, P: Point, Q: Point) -> Point:
        if P is None:
            return Q
        if Q is None:
            return P
        x1, y1 = P
        x2, y2 = Q
        p = self.p
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if P == Q:
            lam = ((3 * x1 * x1 + self.a) * pow(2 * y1, -1, p)) % p
        else:
            lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def mul(self, k: int, P: Point) -> Point:
        if k < 0:
            return self.mul(-k, self.neg(P))
        res: Point = None
        acc: Point = P
        while k > 0:
            if k & 1:
                res = self.add(res, acc)
            acc = self.add(acc, acc)
            k >>= 1
        return res


def bsgs(E: Curve, P: Point, Q: Point, n: int) -> Optional[int]:
    if n <= 0:
        raise ValueError("n debe ser positivo")
    m = math.isqrt(n) + 1
    table: dict[Point, int] = {}
    cur: Point = None
    for j in range(m):
        table.setdefault(cur, j)
        cur = E.add(cur, P)
    step = E.neg(E.mul(m, P))
    cur = Q
    for i in range(m + 1):
        if cur in table:
            k = i * m + table[cur]
            if k < n and E.mul(k, P) == Q:
                return k
        cur = E.add(cur, step)
    return None


def sha256_short(value: int, length: int = 16) -> str:
    return hashlib.sha256(str(value).encode("ascii")).hexdigest()[:length]
