# Vieta's formulas relating polynomial coefficients and roots
"""Vieta's formulas for elementary symmetric sums and root reconstruction."""
from typing import List, Sequence, Union

from Math.Algebra.Polynomials.polynomial import (
    multiply_polynomials,
    trim_polynomial,
)
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_ROOTS = 10000


def vieta_relations(poly: Sequence[Number]) -> List[float]:
    """
    Compute elementary symmetric polynomials [e_1, e_2, ..., e_n] of the roots
    of a polynomial P(x) = c0 + c1*x + ... + cn*x^n using Vieta's formulas.

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn] with
        degree >= 1.

    Returns:
    List[float]: List [e_1, e_2, ..., e_n] where e_k is the k-th elementary
        symmetric polynomial of the roots.

    Examples:
    >>> vieta_relations([6, -5, 1])
    [5.0, 6.0]
    """
    coeffs = trim_polynomial(poly)
    if len(coeffs) < 2:
        raise ValueError(
            "Polynomial must have degree at least 1 for Vieta's formulas."
        )

    degree = len(coeffs) - 1
    leading = float(coeffs[-1])
    relations: List[float] = []
    for k in range(1, degree + 1):
        sign = -1.0 if k % 2 == 1 else 1.0
        relations.append(sign * float(coeffs[degree - k]) / leading)
    return relations


def polynomial_from_roots(
    roots: Sequence[Number], leading_coeff: Number = 1
) -> List[float]:
    """
    Reconstruct a dense polynomial from its roots and leading coefficient.

    Parameters:
    roots (Sequence[Number]): Sequence of roots [r_1, r_2, ..., r_n].
    leading_coeff (Number): Non-zero leading coefficient (default: 1).

    Returns:
    List[float]: Dense polynomial coefficient list [c0, c1, ..., cn].

    Examples:
    >>> polynomial_from_roots([2, 3])
    [6.0, -5.0, 1.0]
    """
    if not isinstance(roots, (list, tuple)):
        raise TypeError("roots must be a list or tuple of numbers.")
    if len(roots) > MAX_ROOTS:
        raise ValueError(f"Number of roots exceeds limit of {MAX_ROOTS}.")
    if isinstance(leading_coeff, bool) or not isinstance(
        leading_coeff, (int, float)
    ):
        raise TypeError("leading_coeff must be a numeric value.")
    if not NEG_INF < leading_coeff < POS_INF or leading_coeff == 0:
        raise ValueError("leading_coeff must be finite and non-zero.")

    for root in roots:
        if isinstance(root, bool) or not isinstance(root, (int, float)):
            raise TypeError("All roots must be numeric values (int or float).")
        if not NEG_INF < root < POS_INF:
            raise ValueError("All roots must be finite numbers.")

    poly: List[Number] = [float(leading_coeff)]
    for root in roots:
        poly = multiply_polynomials(poly, [-float(root), 1.0])
    return [float(c) for c in poly]
