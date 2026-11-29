# Miller-Rabin primality test (deterministic for all 64-bit integers)
"""Miller-Rabin primality testing for integers."""
from typing import Optional, Sequence, Tuple

MAX_INT_BOUND = 10**100
DETERMINISTIC_BASES_64: Tuple[int, ...] = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37
)


def _check_witness(n: int, d: int, r: int, base: int) -> bool:
    """Return True if `base` passes the Miller-Rabin witness check for n."""
    if isinstance(base, bool) or not isinstance(base, int):
        raise TypeError("All witness bases must be integers.")
    a = base % n
    if a == 0:
        return True
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(r - 1):
        x = (x * x) % n
        if x == n - 1:
            return True
    return False


def is_probable_prime(
    n: int, witnesses: Optional[Sequence[int]] = None
) -> bool:
    """
    Determine whether integer n is prime using the Miller-Rabin test.
    Deterministic for all n < 2^64 with the default witness bases.

    Parameters:
    n (int): Integer to test for primality (|n| <= 10^100).
    witnesses (Optional[Sequence[int]]): Optional witness bases.

    Returns:
    bool: True if n is prime (or probable prime for n >= 2^64), else False.

    Examples:
    >>> [is_probable_prime(x) for x in (2, 17, 561, 997)]
    [True, True, False, True]
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if abs(n) > MAX_INT_BOUND:
        raise ValueError("n exceeds maximum magnitude of 10^100.")
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    bases = DETERMINISTIC_BASES_64 if witnesses is None else witnesses
    if not isinstance(bases, (list, tuple)) or not bases:
        raise ValueError("witnesses must be a non-empty list or tuple.")

    # Write n - 1 = d * 2^r with d odd
    r = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        r += 1

    return all(_check_witness(n, d, r, base) for base in bases)
