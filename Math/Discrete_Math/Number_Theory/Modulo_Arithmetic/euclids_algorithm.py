"""Euclid's algorithm for GCD, division-step trace, and coprimality checks."""
from typing import List, Tuple

from Math.utils.math_utils import validate_integer

MAX_INT_BOUND = 10**100


def _validate_euclid_pair(a: int, b: int) -> Tuple[int, int]:
    """Validate bounded integers and return their non-negative magnitudes."""
    a_val = validate_integer(
        a, "a", min_value=-MAX_INT_BOUND, max_value=MAX_INT_BOUND
    )
    b_val = validate_integer(
        b, "b", min_value=-MAX_INT_BOUND, max_value=MAX_INT_BOUND
    )
    return abs(a_val), abs(b_val)


def euclids_steps(a: int, b: int) -> List[Tuple[int, int, int, int]]:
    """
    Record each division step of Euclid's algorithm on |a| and |b|.

    Each step is returned as ``(dividend, divisor, quotient, remainder)``
    satisfying ``dividend == divisor * quotient + remainder``.

    Parameters:
    a (int): First integer (|a| <= 10^100).
    b (int): Second integer (|b| <= 10^100).

    Returns:
    List[Tuple[int, int, int, int]]: Ordered Euclidean division steps.

    Examples:
    >>> euclids_steps(252, 105)
    [(252, 105, 2, 42), (105, 42, 2, 21), (42, 21, 2, 0)]
    """
    dividend, divisor = _validate_euclid_pair(a, b)
    steps: List[Tuple[int, int, int, int]] = []
    while divisor != 0:
        quotient, remainder = divmod(dividend, divisor)
        steps.append((dividend, divisor, quotient, remainder))
        dividend, divisor = divisor, remainder
    return steps


def euclids_gcd(a: int, b: int) -> int:
    """
    Compute the non-negative greatest common divisor of ``a`` and ``b``.

    Parameters:
    a (int): First integer (|a| <= 10^100).
    b (int): Second integer (|b| <= 10^100).

    Returns:
    int: Non-negative greatest common divisor (``0`` when both are ``0``).

    Examples:
    >>> euclids_gcd(48, 18)
    6
    """
    dividend, divisor = _validate_euclid_pair(a, b)
    while divisor != 0:
        dividend, divisor = divisor, dividend % divisor
    return dividend


def are_coprime(a: int, b: int) -> bool:
    """
    Return ``True`` if integers ``a`` and ``b`` are coprime (gcd == 1).

    Parameters:
    a (int): First integer (|a| <= 10^100).
    b (int): Second integer (|b| <= 10^100).

    Returns:
    bool: ``True`` when ``gcd(a, b) == 1``, else ``False``.

    Examples:
    >>> are_coprime(14, 15)
    True
    """
    return euclids_gcd(a, b) == 1
