# Geometric sequence nth term and sequence generation
"""Geometric sequence term calculation and generation."""
from typing import List, Union

from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_sequence import (
    NEG_INF,
    POS_INF,
    validate_index,
    validate_real_param,
)

Number = Union[int, float]
MAX_GEOM_N = 10000


def geometric_nth_term(
    first_term: Number, common_ratio: Number, n: int
) -> float:
    """
    Calculate the n-th term (1-indexed) of a geometric sequence:
    a_n = a_1 * r^(n - 1).

    Parameters:
    first_term (Number): First term a_1.
    common_ratio (Number): Common ratio r.
    n (int): 1-based term index (1 <= n <= 10000).

    Returns:
    float: The n-th term a_n.

    Examples:
    >>> geometric_nth_term(2, 3, 4)
    54.0
    """
    a1 = validate_real_param(first_term, "first_term")
    ratio = validate_real_param(common_ratio, "common_ratio")
    idx = validate_index(n, "n", min_val=1, max_val=MAX_GEOM_N)
    try:
        val = a1 * (ratio ** (idx - 1))
    except OverflowError as exc:
        raise ValueError("Geometric term overflows float range.") from exc
    if not NEG_INF < val < POS_INF:
        raise ValueError("Geometric term overflows float range.")
    return float(val)


def geometric_sequence(
    first_term: Number, common_ratio: Number, count: int
) -> List[float]:
    """
    Generate the first `count` terms of a geometric sequence.

    Parameters:
    first_term (Number): First term a_1.
    common_ratio (Number): Common ratio r.
    count (int): Number of terms to generate (0 <= count <= 10000).

    Returns:
    List[float]: Sequence [a_1, a_1*r, ..., a_1*r^(count-1)].

    Examples:
    >>> geometric_sequence(2, 3, 4)
    [2.0, 6.0, 18.0, 54.0]
    """
    a1 = validate_real_param(first_term, "first_term")
    ratio = validate_real_param(common_ratio, "common_ratio")
    num = validate_index(count, "count", min_val=0, max_val=MAX_GEOM_N)
    if num == 0:
        return []

    seq: List[float] = [a1]
    for _ in range(1, num):
        nxt = seq[-1] * ratio
        if not NEG_INF < nxt < POS_INF:
            raise ValueError("Geometric sequence overflows float range.")
        seq.append(nxt)
    return seq
