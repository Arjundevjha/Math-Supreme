# Fibonacci sequence and O(log n) fast-doubling nth Fibonacci number
"""Fibonacci nth term (fast doubling) and sequence generation."""
from typing import List, Tuple

from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_sequence import (
    validate_index,
)

MAX_FIB_N = 100000
MAX_FIB_SEQ = 10000


def _fib_fast_doubling(n: int) -> Tuple[int, int]:
    """Return (F(n), F(n + 1)) using O(log n) fast doubling."""
    if n == 0:
        return (0, 1)
    a, b = _fib_fast_doubling(n >> 1)
    c = a * (2 * b - a)
    d = a * a + b * b
    if n & 1:
        return (d, c + d)
    return (c, d)


def fibonacci_nth(n: int) -> int:
    """
    Compute the n-th Fibonacci number F(n) where F(0) = 0, F(1) = 1
    in O(log n) time using fast doubling.

    Parameters:
    n (int): Non-negative index (0 <= n <= 100000).

    Returns:
    int: The n-th Fibonacci number F(n).

    Examples:
    >>> [fibonacci_nth(i) for i in range(8)]
    [0, 1, 1, 2, 3, 5, 8, 13]
    """
    idx = validate_index(n, "n", min_val=0, max_val=MAX_FIB_N)
    return _fib_fast_doubling(idx)[0]


def fibonacci_sequence(count: int) -> List[int]:
    """
    Generate the first `count` Fibonacci numbers [F(0), ..., F(count - 1)].

    Parameters:
    count (int): Number of terms to generate (0 <= count <= 10000).

    Returns:
    List[int]: List of the first `count` Fibonacci numbers.

    Examples:
    >>> fibonacci_sequence(6)
    [0, 1, 1, 2, 3, 5]
    """
    num = validate_index(count, "count", min_val=0, max_val=MAX_FIB_SEQ)
    if num == 0:
        return []
    if num == 1:
        return [0]

    seq: List[int] = [0, 1]
    for _ in range(2, num):
        seq.append(seq[-1] + seq[-2])
    return seq
