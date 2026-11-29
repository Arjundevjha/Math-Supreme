# Modular exponentiation via iterative binary squaring
"""Fast modular exponentiation (base^exponent mod modulus)."""

MAX_INT_BOUND = 10**100


def _validate_int_bound(value: int, name: str) -> int:
    """Validate that value is an integer within [-10^100, 10^100]."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if abs(value) > MAX_INT_BOUND:
        raise ValueError(f"{name} exceeds maximum magnitude of 10^100.")
    return value


def modular_exponentiation(base: int, exponent: int, modulus: int) -> int:
    """
    Compute (base ** exponent) % modulus using iterative binary squaring.

    Parameters:
    base (int): Integer base.
    exponent (int): Non-negative integer exponent.
    modulus (int): Positive integer modulus (>= 1).

    Returns:
    int: Result in [0, modulus - 1].

    Examples:
    >>> modular_exponentiation(2, 10, 1000)
    24
    """
    b_val = _validate_int_bound(base, "base")
    e_val = _validate_int_bound(exponent, "exponent")
    m_val = _validate_int_bound(modulus, "modulus")

    if e_val < 0:
        raise ValueError("exponent must be non-negative.")
    if m_val < 1:
        raise ValueError("modulus must be at least 1.")
    if m_val == 1:
        return 0

    result = 1
    cur = b_val % m_val
    exp = e_val
    while exp > 0:
        if exp % 2 == 1:
            result = (result * cur) % m_val
        cur = (cur * cur) % m_val
        exp //= 2
    return result
