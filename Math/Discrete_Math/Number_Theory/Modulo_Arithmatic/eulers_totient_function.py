# Euler's totient function phi(n)
"""Compute Euler's totient function phi(n) via prime factorization."""

MAX_TOTIENT_N = 10**12


def euler_totient(n: int) -> int:
    """
    Compute Euler's totient function phi(n), the count of integers in [1, n]
    that are coprime to n.

    Parameters:
    n (int): Positive integer (1 <= n <= 10^12).

    Returns:
    int: Value of phi(n).

    Examples:
    >>> [euler_totient(i) for i in range(1, 7)]
    [1, 1, 2, 2, 4, 2]
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 1:
        raise ValueError("n must be a positive integer.")
    if n > MAX_TOTIENT_N:
        raise ValueError(f"n exceeds maximum limit of {MAX_TOTIENT_N}.")

    result = n
    rem = n
    factor = 2
    while factor * factor <= rem:
        if rem % factor == 0:
            while rem % factor == 0:
                rem //= factor
            result -= result // factor
        factor += 1 if factor == 2 else 2

    if rem > 1:
        result -= result // rem
    return result
