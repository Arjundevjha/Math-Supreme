# Finite and infinite geometric series summation
"""Finite and infinite geometric series summation formulas."""
from typing import Union

from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_sequence import (
    NEG_INF,
    POS_INF,
    validate_index,
    validate_real_param,
)

Number = Union[int, float]
MAX_GEOM_N = 10000


def geometric_series_sum(
    first_term: Number, common_ratio: Number, n: int
) -> float:
    """
    Calculate the sum of the first n terms of a geometric series:
    S_n = n * a_1 if r == 1 else a_1 * (1 - r^n) / (1 - r).

    Parameters:
    first_term (Number): First term a_1.
    common_ratio (Number): Common ratio r.
    n (int): Number of terms (0 <= n <= 10000).

    Returns:
    float: Sum S_n of the first n terms.

    Examples:
    >>> geometric_series_sum(1, 2, 5)
    31.0
    """
    a1 = validate_real_param(first_term, "first_term")
    ratio = validate_real_param(common_ratio, "common_ratio")
    num = validate_index(n, "n", min_val=0, max_val=MAX_GEOM_N)
    if num == 0:
        return 0.0
    if ratio == 1.0:
        return a1 * num
    try:
        total = a1 * (1.0 - ratio ** num) / (1.0 - ratio)
    except OverflowError as exc:
        raise ValueError("Geometric series sum overflows float range.") from exc
    if not NEG_INF < total < POS_INF:
        raise ValueError("Geometric series sum overflows float range.")
    return float(total)


def infinite_geometric_series_sum(
    first_term: Number, common_ratio: Number
) -> float:
    """
    Calculate the sum of a convergent infinite geometric series (|r| < 1):
    S_inf = a_1 / (1 - r).

    Parameters:
    first_term (Number): First term a_1.
    common_ratio (Number): Common ratio r with |r| < 1.

    Returns:
    float: Convergent sum a_1 / (1 - r).

    Examples:
    >>> infinite_geometric_series_sum(1, 0.5)
    2.0
    """
    a1 = validate_real_param(first_term, "first_term")
    ratio = validate_real_param(common_ratio, "common_ratio")
    if abs(ratio) >= 1.0:
        raise ValueError(
            "Infinite geometric series diverges unless |common_ratio| < 1."
        )
    return a1 / (1.0 - ratio)
