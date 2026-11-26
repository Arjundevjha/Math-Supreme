# Descartes' Rule of Signs for bounding positive and negative real roots
"""Descartes' Rule of Signs for bounding real root counts."""
from typing import Dict, List, Sequence, Union

from Math.Algebra.Polynomials.polynomial import trim_polynomial

Number = Union[int, float]


def _count_sign_changes(coeffs: Sequence[Number]) -> int:
    """Count sign changes across non-zero coefficients."""
    non_zero = [c for c in coeffs if c != 0]
    if len(non_zero) < 2:
        return 0
    changes = 0
    prev_sign = 1 if non_zero[0] > 0 else -1
    for coeff in non_zero[1:]:
        curr_sign = 1 if coeff > 0 else -1
        if curr_sign != prev_sign:
            changes += 1
            prev_sign = curr_sign
    return changes


def descartes_sign_changes(poly: Sequence[Number]) -> int:
    """
    Count the number of sign changes in the non-zero coefficients of P(x).

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn].

    Returns:
    int: Number of sign changes in P(x).

    Examples:
    >>> descartes_sign_changes([-1, 0, 1, -1, 1])
    3
    """
    coeffs = trim_polynomial(poly)
    if not coeffs:
        raise ValueError("Zero polynomial has infinitely many roots.")
    return _count_sign_changes(coeffs)


def descartes_root_bounds(poly: Sequence[Number]) -> Dict[str, List[int]]:
    """
    Compute possible counts of positive, negative, and zero real roots using
    Descartes' Rule of Signs.

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn].

    Returns:
    Dict[str, List[int]]: Dictionary with keys 'positive', 'negative', and
        'zero' mapping to possible root counts.

    Examples:
    >>> descartes_root_bounds([6, -11, 6, -1])
    {'positive': [3, 1], 'negative': [0], 'zero': [0]}
    """
    coeffs = trim_polynomial(poly)
    if not coeffs:
        raise ValueError("Zero polynomial has infinitely many roots.")

    zero_mult = 0
    while zero_mult < len(coeffs) and coeffs[zero_mult] == 0:
        zero_mult += 1

    pos_changes = _count_sign_changes(coeffs)
    neg_coeffs = [
        -c if idx % 2 == 1 else c for idx, c in enumerate(coeffs)
    ]
    neg_changes = _count_sign_changes(neg_coeffs)

    return {
        "positive": list(range(pos_changes, -1, -2)),
        "negative": list(range(neg_changes, -1, -2)),
        "zero": [zero_mult],
    }
