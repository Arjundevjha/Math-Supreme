# Extended Euclidean Algorithm and modular multiplicative inverse
"""Extended Euclidean algorithm (Bezout coefficients) and modular inverse."""
from typing import Tuple

MAX_INT_BOUND = 10**100


def _validate_bounded_int(value: int, name: str) -> int:
    """Validate that value is an integer within [-10^100, 10^100]."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if abs(value) > MAX_INT_BOUND:
        raise ValueError(f"{name} exceeds maximum magnitude of 10^100.")
    return value


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """
    Compute (g, x, y) such that g = gcd(a, b) >= 0 and a*x + b*y = g.

    Parameters:
    a (int): First integer.
    b (int): Second integer.

    Returns:
    Tuple[int, int, int]: Tuple (gcd, x, y) satisfying Bezout's identity.

    Examples:
    >>> extended_gcd(30, 20)
    (10, 1, -1)
    """
    a_val = _validate_bounded_int(a, "a")
    b_val = _validate_bounded_int(b, "b")

    old_r, r = abs(a_val), abs(b_val)
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t

    x = -old_s if a_val < 0 else old_s
    y = -old_t if b_val < 0 else old_t
    return old_r, x, y


def modular_inverse(a: int, m: int) -> int:
    """
    Compute the modular multiplicative inverse x in [0, m - 1] such that
    (a * x) % m == 1.

    Parameters:
    a (int): Integer to invert.
    m (int): Modulus (integer > 1).

    Returns:
    int: Modular inverse of a modulo m.

    Examples:
    >>> modular_inverse(3, 11)
    4
    """
    a_val = _validate_bounded_int(a, "a")
    m_val = _validate_bounded_int(m, "m")
    if m_val <= 1:
        raise ValueError("Modulus m must be greater than 1.")

    gcd_val, x, _ = extended_gcd(a_val % m_val, m_val)
    if gcd_val != 1:
        raise ValueError(
            f"Modular inverse does not exist since gcd({a_val}, {m_val}) != 1."
        )
    return x % m_val
