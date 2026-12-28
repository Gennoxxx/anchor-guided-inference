"""CLI reproducible para verificar núcleos [TEO] del artículo."""

from __future__ import annotations

import argparse
import json
import math
import random

from .core import (
    Curve,
    bsgs,
    is_prime,
    mertens_product,
    segmented_sieve,
    semiprime,
    sha256_short,
    sieve,
    wheel30_residues,
)
from .info_theory import entropy_bits, mutual_information_from_pairs


def build_report(seed: int = 20261228, semiprime_bits: int = 64) -> dict:
    rng = random.Random(seed)
    primes_31 = sieve(31)
    gaps_31 = [primes_31[i + 1] - primes_31[i] for i in range(len(primes_31) - 1)]
    wheel = wheel30_residues()
    m13 = mertens_product(13)

    E = Curve(17, 2, 2)
    P = (5, 1)
    Q = (7, 6)
    k = bsgs(E, P, Q, 19)

    N = semiprime(semiprime_bits, rng, bound=1000)
    mi_wheel = mutual_information_from_pairs(
        [(is_prime(n), n % 30 in wheel) for n in range(2, 32)]
    )

    return {
        "seed": seed,
        "primes_le_31": primes_31,
        "pi_31": len(primes_31),
        "gaps_1_31": gaps_31,
        "gaps_sum": sum(gaps_31),
        "survivors_2_31_B31": segmented_sieve(2, 31, primes_31),
        "wheel30_residues": list(wheel),
        "mertens_13": m13,
        "mertens_13_neg_log2_bits": -math.log2(m13),
        "h_prior_1_31_bits": entropy_bits([11 / 31, 20 / 31]),
        "mi_prime_wheel30_2_31_bits": mi_wheel,
        "f17_9P_eq_Q": E.mul(9, P) == Q,
        "f17_order19_inf": E.mul(19, P) is None,
        "f17_bsgs_k": k,
        "semiprime_bits": semiprime_bits,
        "semiprime_sha256_16": sha256_short(N),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Anchor-Guided Inference verifier CLI")
    parser.add_argument("--seed", type=int, default=20261228)
    parser.add_argument("--semiprime-bits", type=int, default=64)
    args = parser.parse_args()
    print(json.dumps(build_report(seed=args.seed, semiprime_bits=args.semiprime_bits), indent=2))


if __name__ == "__main__":
    main()
