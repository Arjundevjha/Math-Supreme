# Rational Root Theorem for integer-coefficient polynomials
"""Rational Root Theorem candidate generation and root finding."""
from typing import List, Sequence, Set, Tuple

from Math.Algebra.Polynomials.horner_scheme import horner_evaluate
from Math.Algebra.Polynomials.polynomial import trim_polynomial
from Math.Discrete_Math.Number_Theory.gcd import compute_gcd

MAX_COEFF_FOR_DIVISORS = 10**6


def _validate_integer_polynomial(poly: Sequence[int]) -> List[int]:
    """Validate that a polynomial has integer coefficients."""
    coeffs = trim_polynomial(poly)
    for coeff in coeffs:
        if isinstance(coeff, bool) or not isinstance(coeff, int):
            raise TypeError(
                "Rational Root Theorem requires integer coefficients."
            )
    return [int(c) for c in coeffs]


def _positive_divisors(n: int) -> List[int]:
    """Return sorted positive divisors of a non-zero integer n."""
    target = abs(n)
    if target > MAX_COEFF_FOR_DIVISORS:
        raise ValueError(
            "Constant/leading coefficient magnitude exceeds limit of 10^6."
        )
    small: List[int] = []
    large: List[int] = []
    limit = int(target ** 0.5)
    for d in range(1, limit + 1):
        if target % d == 0:
            small.append(d)
            other = target // d
            if other != d:
                large.append(other)
    return small + list(reversed(large))


def _reduce_fraction(p: int, q: int) -> Tuple[int, int]:
    """Reduce p/q to lowest terms with q > 0."""
    if p == 0:
        return (0, 1)
    divisor = compute_gcd(abs(p), q)
    return (p // divisor, q // divisor)


def rational_root_candidates(poly: Sequence[int]) -> List[Tuple[int, int]]:
    """
    Generate all possible rational root candidates p/q via Rational Root
    Theorem.

    Parameters:
    poly (Sequence[int]): Dense integer coefficient list [c0, c1, ..., cn].

    Returns:
    List[Tuple[int, int]]: Sorted unique reduced (p, q) pairs with q > 0.

    Examples:
    >>> rational_root_candidates([-2, 1, 2])
    [(-2, 1), (-1, 1), (-1, 2), (1, 2), (1, 1), (2, 1)]
    """
    coeffs = _validate_integer_polynomial(poly)
    if not coeffs:
        raise ValueError("Zero polynomial has infinitely many roots.")
    if len(coeffs) == 1:
        return []

    # Strip factors of x^k if c0 == 0 to apply theorem on non-zero constant
    has_zero_root = coeffs[0] == 0
    idx = 0
    while idx < len(coeffs) and coeffs[idx] == 0:
        idx += 1
    reduced_poly = coeffs[idx:]

    if len(reduced_poly) == 1:
        return [(0, 1)] if has_zero_root else []

    p_divs = _positive_divisors(reduced_poly[0])
    q_divs = _positive_divisors(reduced_poly[-1])

    candidates: Set[Tuple[int, int]] = set()
    if has_zero_root:
        candidates.add((0, 1))
    for p in p_divs:
        for q in q_divs:
            candidates.add(_reduce_fraction(p, q))
            candidates.add(_reduce_fraction(-p, q))

    return sorted(candidates, key=lambda pair: (pair[0] / pair[1], pair[1]))


def find_rational_roots(poly: Sequence[int]) -> List[Tuple[int, int]]:
    """
    Find all distinct rational roots of an integer-coefficient polynomial.

    Parameters:
    poly (Sequence[int]): Dense integer coefficient list [c0, c1, ..., cn].

    Returns:
    List[Tuple[int, int]]: Sorted list of reduced (p, q) rational roots.

    Examples:
    >>> find_rational_roots([6, -11, 6, -1])
    [(1, 1), (2, 1), (3, 1)]
    """
    coeffs = _validate_integer_polynomial(poly)
    candidates = rational_root_candidates(coeffs)

    roots: List[Tuple[int, int]] = []
    for p, q in candidates:
        if abs(horner_evaluate(coeffs, p / q)) <= 1e-12:
            roots.append((p, q))
    return roots
