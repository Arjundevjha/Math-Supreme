# Catalan numbers and sequence generation
"""Compute Catalan numbers C_n and Catalan sequences."""
from typing import List

from Math.Discrete_Math.Combinatorics.combination import nCr

MAX_CATALAN_N = 50000
MAX_SEQUENCE_COUNT = 10000


def catalan_number(n: int) -> int:
    """
    Compute the n-th Catalan number C_n = (2n choose n) / (n + 1).

    Parameters:
    n (int): Non-negative integer index (0 <= n <= 50000).

    Returns:
    int: The n-th Catalan number C_n.

    Examples:
    >>> [catalan_number(i) for i in range(6)]
    [1, 1, 2, 5, 14, 42]
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n > MAX_CATALAN_N:
        raise ValueError(f"n exceeds maximum limit of {MAX_CATALAN_N}.")

    return nCr(2 * n, n) // (n + 1)


def catalan_sequence(count: int) -> List[int]:
    """
    Generate the first `count` Catalan numbers [C_0, C_1, ..., C_{count-1}].

    Parameters:
    count (int): Number of Catalan terms to generate (0 <= count <= 10000).

    Returns:
    List[int]: List of the first `count` Catalan numbers.

    Examples:
    >>> catalan_sequence(5)
    [1, 1, 2, 5, 14]
    """
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("count must be an integer.")
    if count < 0:
        raise ValueError("count must be non-negative.")
    if count > MAX_SEQUENCE_COUNT:
        raise ValueError(
            f"count exceeds maximum limit of {MAX_SEQUENCE_COUNT}."
        )
    if count == 0:
        return []

    seq: List[int] = [1]
    for k in range(count - 1):
        next_val = seq[-1] * 2 * (2 * k + 1) // (k + 2)
        seq.append(next_val)
    return seq
