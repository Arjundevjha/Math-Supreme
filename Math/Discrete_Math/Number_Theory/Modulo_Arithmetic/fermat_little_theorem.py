# Fermat's Little Theorem for modular inverse and primality witness check
"""Fermat's Little Theorem modular inverse and witness check."""
from Math.Discrete_Math.Number_Theory.miller_rabin_primality import (
    is_probable_prime,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmetic.modular_exponentiation import (
    _validate_int_bound,
    modular_exponentiation,
)


def fermat_modular_inverse(a: int, p: int) -> int:
    """
    Compute the modular inverse of a modulo prime p using Fermat's Little
    Theorem: a^(p - 2) mod p.

    Parameters:
    a (int): Integer not divisible by p.
    p (int): Prime modulus (p >= 2).

    Returns:
    int: Modular inverse x in [1, p - 1] such that (a * x) % p == 1.

    Examples:
    >>> fermat_modular_inverse(3, 11)
    4
    """
    a_val = _validate_int_bound(a, "a")
    p_val = _validate_int_bound(p, "p")
    if p_val < 2 or not is_probable_prime(p_val):
        raise ValueError("p must be a prime number >= 2.")
    if a_val % p_val == 0:
        raise ValueError("a must not be divisible by p.")

    return modular_exponentiation(a_val, p_val - 2, p_val)


def fermat_primality_check(a: int, p: int) -> bool:
    """
    Check whether a^(p - 1) === 1 (mod p) for witness 1 <= a < p.

    Parameters:
    a (int): Witness integer with 1 <= a < p.
    p (int): Candidate integer >= 2.

    Returns:
    bool: True if Fermat's congruence holds, False otherwise.

    Examples:
    >>> fermat_primality_check(2, 17)
    True
    """
    a_val = _validate_int_bound(a, "a")
    p_val = _validate_int_bound(p, "p")
    if p_val < 2:
        raise ValueError("p must be an integer >= 2.")
    if not 1 <= a_val < p_val:
        raise ValueError("Witness a must satisfy 1 <= a < p.")

    return modular_exponentiation(a_val, p_val - 1, p_val) == 1
