# Legendre symbol (a / p) via Euler's criterion
"""Compute the Legendre symbol (a / p) for an integer a and odd prime p."""
from Math.Discrete_Math.Number_Theory.miller_rabin_primality import (
    is_probable_prime,
)

MAX_INT_BOUND = 10**100


def legendre_symbol(a: int, p: int) -> int:
    """
    Compute the Legendre symbol (a / p) for an odd prime p using Euler's
    criterion: a^((p - 1) / 2) mod p.

    Parameters:
    a (int): Integer numerator.
    p (int): Odd prime modulus (p >= 3).

    Returns:
    int: 0 if p divides a, 1 if a is a quadratic residue mod p, -1 otherwise.

    Examples:
    >>> [legendre_symbol(a, 7) for a in range(7)]
    [0, 1, 1, -1, 1, -1, -1]
    """
    if (
        isinstance(a, bool)
        or isinstance(p, bool)
        or not isinstance(a, int)
        or not isinstance(p, int)
    ):
        raise TypeError("a and p must be integers.")
    if abs(a) > MAX_INT_BOUND or abs(p) > MAX_INT_BOUND:
        raise ValueError("Inputs exceed maximum magnitude of 10^100.")
    if p < 3 or p % 2 == 0 or not is_probable_prime(p):
        raise ValueError("p must be an odd prime.")

    reduced = a % p
    if reduced == 0:
        return 0
    res = pow(reduced, (p - 1) // 2, p)
    return -1 if res == p - 1 else res
