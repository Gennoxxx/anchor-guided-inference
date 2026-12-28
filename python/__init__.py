"""Núcleo verificable de Anchor-Guided Inference."""

from .core import (
    Curve,
    bsgs,
    fail_closed_verify,
    is_prime,
    mertens_product,
    segmented_sieve,
    semiprime,
    sha256_short,
    sieve,
    verify_divisor,
    wheel30_residues,
)
from .info_theory import (
    conditional_entropy_from_pairs,
    entropy_bits,
    mutual_information_from_pairs,
)

__all__ = [
    "Curve",
    "bsgs",
    "conditional_entropy_from_pairs",
    "entropy_bits",
    "fail_closed_verify",
    "is_prime",
    "mertens_product",
    "mutual_information_from_pairs",
    "segmented_sieve",
    "semiprime",
    "sha256_short",
    "sieve",
    "verify_divisor",
    "wheel30_residues",
]
