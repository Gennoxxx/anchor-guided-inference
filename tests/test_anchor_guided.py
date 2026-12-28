"""Pruebas unitarias (unittest y compatibles con pytest)."""

from __future__ import annotations

import math
import random
import unittest

from python.core import (
    Curve,
    bsgs,
    fail_closed_verify,
    mertens_product,
    segmented_sieve,
    semiprime,
    sieve,
    verify_divisor,
    wheel30_residues,
)
from python.info_theory import conditional_entropy_from_pairs, entropy_bits, mutual_information_from_pairs


class TestAnchorGuided(unittest.TestCase):
    def test_primes_31_and_gaps(self) -> None:
        ps = sieve(31)
        self.assertEqual(ps, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
        gaps = [ps[i + 1] - ps[i] for i in range(len(ps) - 1)]
        self.assertEqual(gaps, [1, 2, 2, 4, 2, 4, 2, 4, 6, 2])
        self.assertEqual(sum(gaps), 29)

    def test_wheel_and_mertens13(self) -> None:
        self.assertEqual(wheel30_residues(), (1, 7, 11, 13, 17, 19, 23, 29))
        m13 = mertens_product(13)
        self.assertAlmostEqual(-math.log2(m13), 2.3823, places=3)

    def test_segmented_sieve_bounds(self) -> None:
        self.assertEqual(segmented_sieve(2, 31, sieve(31)), sieve(31))
        self.assertEqual(segmented_sieve(10, 5, [2]), [])

    def test_fail_closed(self) -> None:
        self.assertFalse(fail_closed_verify(0, lambda _: 1 / 0 == 0))  # type: ignore[misc]
        self.assertTrue(verify_divisor(91, 7))
        self.assertFalse(verify_divisor(91, 1))
        self.assertFalse(verify_divisor(91, 91))

    def test_semiprime_determinism(self) -> None:
        n1 = semiprime(64, random.Random(20261228))
        n2 = semiprime(64, random.Random(20261228))
        self.assertEqual(n1, n2)

    def test_f17_ec_and_bsgs(self) -> None:
        E = Curve(17, 2, 2)
        P = (5, 1)
        Q = (7, 6)
        self.assertTrue(E.is_on_curve(P))
        self.assertTrue(E.is_on_curve(Q))
        self.assertEqual(E.mul(9, P), Q)
        self.assertIsNone(E.mul(19, P))
        self.assertEqual(bsgs(E, P, Q, 19), 9)

    def test_entropy_and_dpi(self) -> None:
        self.assertAlmostEqual(entropy_bits([11 / 31, 20 / 31]), 0.9383, places=3)
        pairs = [(i % 2, i % 4) for i in range(40)]
        self.assertAlmostEqual(conditional_entropy_from_pairs(pairs), 0.0, places=9)
        post = [(x, y // 2) for x, y in pairs]
        self.assertLessEqual(
            mutual_information_from_pairs(post),
            mutual_information_from_pairs(pairs) + 1e-12,
        )


if __name__ == "__main__":
    unittest.main()
