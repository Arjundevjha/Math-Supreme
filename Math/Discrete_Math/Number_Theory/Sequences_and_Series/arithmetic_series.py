# Arithmetic series summation formulas
"""Arithmetic series summation using difference or endpoint formulas."""
from typing import Union

from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_sequence import (
    MAX_INDEX,
    validate_index,
    validate_real_param,
)

Number = Union[int, float]


def arithmetic_series_sum(
    first_term: Number, common_diff: Number, n: int
) -> float:
    """
    Calculate the sum of the first n terms of an arithmetic series:
    S_n = (n / 2) * (2 * a_1 + (n - 1) * d).

    Parameters:
    first_term (Number): First term a_1.
    common_diff (Number): Common difference d.
    n (int): Number of terms (0 <= n <= 10^9).

    Returns:
    float: Sum S_n of the first n terms.

    Examples:
    >>> arithmetic_series_sum(1, 1, 10)
    55.0
    """
    a1 = validate_real_param(first_term, "first_term")
    diff = validate_real_param(common_diff, "common_diff")
    num = validate_index(n, "n", min_val=0, max_val=MAX_INDEX)
    if num == 0:
        return 0.0
    return 0.5 * num * (2.0 * a1 + (num - 1) * diff)


def arithmetic_series_sum_endpoints(
    first_term: Number, last_term: Number, n: int
) -> float:
    """
    Calculate the sum of an arithmetic series from its endpoints:
    S_n = (n / 2) * (a_1 + a_n).

    Parameters:
    first_term (Number): First term a_1.
    last_term (Number): Last term a_n.
    n (int): Number of terms (0 <= n <= 10^9).

    Returns:
    float: Sum S_n of the series.

    Examples:
    >>> arithmetic_series_sum_endpoints(1, 100, 100)
    5050.0
    """
    a1 = validate_real_param(first_term, "first_term")
    an = validate_real_param(last_term, "last_term")
    num = validate_index(n, "n", min_val=0, max_val=MAX_INDEX)
    if num == 0:
        return 0.0
    return 0.5 * num * (a1 + an)
