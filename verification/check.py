"""Finite checks for the flagged qutrit source. Run with Python 3.10+."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate
from math import comb, log2, prod
import unittest

A, B = (12, 3, 3), (9, 8, 1)  # numerators over 18


def power(row, s):
    return sum(Fraction(x, 18) ** s for x in row)


@lru_cache(None)
def expanded(n, k):
    """Direct tensor product, retaining every entry including ties."""
    entries = [1]
    for row in [A] * k + [B] * (n - k):
        entries = [x * y for x in entries for y in row]
    return sorted(entries, reverse=True)


def prefixes(n, k, ell, b):
    """Nielsen's test. Beyond the target rank its cumulative mass is one."""
    copies = 1 << b
    source = (x for x in expanded(n, k) for _ in range(copies))
    target = (copies * y for y in expanded(n, ell))
    return all(u <= v for u, v in zip(accumulate(source), accumulate(target)))


@lru_cache(None)
def bins(n, k):
    """Independent multinomial counts for A's 12 and B's 9 and 8."""
    counts = Counter()
    m = n - k
    for i in range(k + 1):
        for j in range(m + 1):
            for h in range(m - j + 1):
                w = 12**i * 3**(k-i) * 9**j * 8**h
                counts[w] += (comb(k, i) * 2**(k-i)
                              * comb(m, j) * comb(m-j, h))
    return counts


def cdf_tests(n, k, ell, b):
    """Compare smoothed and raw CDFs at all knots in units 1/(2^b 18^n)."""
    copies = 1 << b
    # A Bell factor splits every input weight into 'copies' equal pieces.
    delta = Counter({x: copies * m for x, m in bins(n, k).items()})
    delta.subtract({copies * y: m for y, m in bins(n, ell).items()})
    rank = mass = 0
    smooth = raw = True
    for w in sorted(delta, reverse=True):
        # Excess mass is piecewise linear. At a knot, ties contribute zero.
        smooth &= mass - w * rank <= 0
        rank += delta[w]
        mass += w * delta[w]
        # Include ties for Pr[-log2(p_I) <= t], with p_I = w/(2^b 18^n).
        raw &= mass <= 0
    return smooth, raw


class Checks(unittest.TestCase):
    def test_spectra(self):
        # Exact equality of entropies after multiplying by 18 and exponentiating.
        self.assertEqual(prod(x**x for x in A), prod(x**x for x in B))
        g = log2(3)
        for row, variance, powers in [
            (A, 8/9, (Fraction(1, 2), Fraction(11, 36))),
            (B, g*g - 8*g/3 + 20/9, (Fraction(73, 162), Fraction(23, 108))),
        ]:
            p = [x/18 for x in row]
            mean = -sum(x * log2(x) for x in p)
            self.assertEqual(power(row, 1), 1)
            self.assertAlmostEqual(mean, g - 1/3, places=14)
            self.assertAlmostEqual(sum(x * (log2(x) + mean)**2 for x in p),
                                   variance, places=14)
            self.assertEqual((power(row, 2), power(row, 3)), powers)
        for s in range(2, 10):
            self.assertGreater(power(A, s), power(B, s))

    def test_type_resampling(self):
        # Joint counts of two words under type resampling versus independence.
        for n in range(1, 25):
            sizes = [comb(n, k) for k in range(n + 1)]
            total = 1 << n
            twice_tv = sum(abs((total * u if k == ell else 0) - u * v)
                           for k, u in enumerate(sizes)
                           for ell, v in enumerate(sizes))
            self.assertEqual(twice_tv, 2 * (total**2 - comb(2*n, n)))

    def test_all_small_conversions(self):
        for n in range(1, 7):
            for k in range(n + 1):
                self.assertEqual(bins(n, k), Counter(expanded(n, k)))
                for ell in range(n + 1):
                    for b in range(2*n + 1):
                        with self.subTest(n=n, k=k, ell=ell, b=b):
                            exact = prefixes(n, k, ell, b)
                            smooth, raw = cdf_tests(n, k, ell, b)
                            self.assertEqual(exact, smooth)
                            self.assertTrue(not raw or exact)
                            if b == 0:
                                self.assertEqual(exact, k == ell)
                            if b == 2*n:
                                self.assertTrue(raw)

    def test_shifted_raw_bound(self):
        # For feasible conversions, F_in(t) <= F_out(t+a) + 2^(-a).
        # Check every input jump using integer scales and the raw tensor lists.
        for n in range(1, 5):
            for k in range(n + 1):
                for ell in range(n + 1):
                    b = next(b for b in range(2*n + 1) if prefixes(n, k, ell, b))
                    source, target = expanded(n, k), expanded(n, ell)
                    for w in set(source):
                        left = sum(x for x in source if x >= w)
                        for a in (0, 1, 2, 4):
                            right = sum(y for y in target if y << (a+b) >= w)
                            self.assertLessEqual((left - right) << a, 18**n)

    def test_raw_order_is_stronger(self):
        for k in (0, 1):
            self.assertEqual(cdf_tests(1, k, 1-k, 1), (True, False))
            self.assertEqual(cdf_tests(1, k, 1-k, 2), (True, True))

    def test_interior_obstruction(self):
        # B^n with one Bell pair to A^n. The leading entry alone always fits.
        for n in range(1, 14):
            self.assertTrue(cdf_tests(n, 0, n, 1)[0])
        self.assertFalse(cdf_tests(14, 0, 14, 1)[0])
        threshold = 39_182_082_048
        def excess(k, c):
            return sum(m * (2//c) * max(c*x - threshold, 0)
                       for x, m in bins(14, k).items())
        self.assertEqual(excess(0, 1) - excess(14, 2), 2_214_792_305_011_668)
        self.assertTrue(cdf_tests(14, 0, 14, 2)[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
