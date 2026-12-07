# Arithmetic sequence nth term and sequence generation
"""Arithmetic sequence term calculation and generation."""
from typing import List, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_INDEX = 10**9
MAX_SEQ_COUNT = 100000


def validate_real_param(value: Number, name: str) -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def validate_index(
    value: int, name: str, min_val: int = 1, max_val: int = MAX_INDEX
) -> int:
    """Validate an integer index or count within [min_val, max_val]."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if not min_val <= value <= max_val:
        raise ValueError(
            f"{name} must be between {min_val} and {max_val}."
        )
    return value


def arithmetic_nth_term(
    first_term: Number, common_diff: Number, n: int
) -> float:
    """
    Calculate the n-th term (1-indexed) of an arithmetic sequence:
    a_n = a_1 + (n - 1) * d.

    Parameters:
    first_term (Number): First term a_1.
    common_diff (Number): Common difference d.
    n (int): 1-based term index (1 <= n <= 10^9).

    Returns:
    float: The n-th term a_n.

    Examples:
    >>> arithmetic_nth_term(3, 5, 4)
    18.0
    """
    a1 = validate_real_param(first_term, "first_term")
    diff = validate_real_param(common_diff, "common_diff")
    idx = validate_index(n, "n", min_val=1, max_val=MAX_INDEX)
    return a1 + (idx - 1) * diff


def arithmetic_sequence(
    first_term: Number, common_diff: Number, count: int
) -> List[float]:
    """
    Generate the first `count` terms of an arithmetic sequence.

    Parameters:
    first_term (Number): First term a_1.
    common_diff (Number): Common difference d.
    count (int): Number of terms to generate (0 <= count <= 100000).

    Returns:
    List[float]: Sequence [a_1, a_2, ..., a_count].

    Examples:
    >>> arithmetic_sequence(2, 3, 4)
    [2.0, 5.0, 8.0, 11.0]
    """
    a1 = validate_real_param(first_term, "first_term")
    diff = validate_real_param(common_diff, "common_diff")
    num = validate_index(count, "count", min_val=0, max_val=MAX_SEQ_COUNT)
    return [a1 + i * diff for i in range(num)]
