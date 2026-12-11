"""Educational pure-Python Diffie-Hellman key exchange.

Note: Intended solely for educational exploration of Diffie-Hellman math.
Do NOT use this implementation for production cryptography.
"""
import secrets
from typing import Dict, Optional, Tuple

from Math.Discrete_Math.Number_Theory.Modulo_Arithmetic.modular_exponentiation import (  # noqa: E501
    modular_exponentiation,
)
from Math.Discrete_Math.Number_Theory.miller_rabin_primality import (
    is_probable_prime,
)
from Math.utils.math_utils import validate_integer

MAX_DH_INT = 10**100


def _validate_dh_prime(p: int) -> int:
    """Validate that prime modulus ``p`` is a bounded prime >= 5."""
    p_val = validate_integer(p, "p", min_value=5, max_value=MAX_DH_INT)
    if not is_probable_prime(p_val):
        raise ValueError("p must be a prime number >= 5.")
    return p_val


def validate_dh_parameters(p: int, g: int) -> Tuple[int, int]:
    """
    Validate Diffie-Hellman prime modulus ``p`` and generator ``g``.

    Parameters:
    p (int): Prime modulus (p >= 5).
    g (int): Base generator (2 <= g < p).

    Returns:
    Tuple[int, int]: Validated ``(p, g)`` pair.

    Examples:
    >>> validate_dh_parameters(23, 5)
    (23, 5)
    """
    p_val = _validate_dh_prime(p)
    g_val = validate_integer(g, "g", min_value=2, max_value=p_val - 1)
    return p_val, g_val


def generate_private_key(p: int) -> int:
    """
    Generate a cryptographically random private key in ``[2, p - 2]``.

    Parameters:
    p (int): Prime modulus (p >= 5).

    Returns:
    int: Random private exponent in ``[2, p - 2]``.

    Examples:
    >>> 2 <= generate_private_key(23) <= 21
    True
    """
    p_val = _validate_dh_prime(p)
    return 2 + secrets.randbelow(p_val - 3)


def compute_public_key(private_key: int, p: int, g: int) -> int:
    """
    Compute public key ``g ** private_key mod p``.

    Parameters:
    private_key (int): Private exponent in ``[2, p - 2]``.
    p (int): Prime modulus (p >= 5).
    g (int): Generator in ``[2, p - 1]``.

    Returns:
    int: Public key in ``[1, p - 1]``.

    Examples:
    >>> compute_public_key(6, 23, 5)
    8
    """
    p_val, g_val = validate_dh_parameters(p, g)
    priv_val = validate_integer(
        private_key, "private_key", min_value=2, max_value=p_val - 2
    )
    return modular_exponentiation(g_val, priv_val, p_val)


def compute_shared_secret(
    other_public_key: int, private_key: int, p: int
) -> int:
    """
    Compute shared secret ``other_public_key ** private_key mod p``.

    Parameters:
    other_public_key (int): Peer public key in ``[2, p - 1]``.
    private_key (int): Own private exponent in ``[2, p - 2]``.
    p (int): Prime modulus (p >= 5).

    Returns:
    int: Shared secret integer modulo ``p``.

    Examples:
    >>> compute_shared_secret(19, 6, 23)
    2
    """
    p_val = _validate_dh_prime(p)
    priv_val = validate_integer(
        private_key, "private_key", min_value=2, max_value=p_val - 2
    )
    pub_val = validate_integer(
        other_public_key,
        "other_public_key",
        min_value=2,
        max_value=p_val - 1,
    )
    return modular_exponentiation(pub_val, priv_val, p_val)


def _generate_keypair(p_val: int, g_val: int) -> Tuple[int, int]:
    """Generate a DH (private, public) keypair with public key >= 2."""
    for _ in range(64):
        priv = generate_private_key(p_val)
        pub = compute_public_key(priv, p_val, g_val)
        if pub >= 2:
            return priv, pub
    raise ValueError(
        "Failed to generate a non-trivial public key (>= 2) for (p, g)."
    )


def diffie_hellman_exchange(
    p: int,
    g: int,
    alice_private: Optional[int] = None,
    bob_private: Optional[int] = None,
) -> Dict[str, int]:
    """
    Simulate a complete Diffie-Hellman key exchange between Alice and Bob.

    Parameters:
    p (int): Prime modulus (p >= 5).
    g (int): Generator in ``[2, p - 1]``.
    alice_private (Optional[int]): Optional Alice private key in ``[2, p - 2]``.
    bob_private (Optional[int]): Optional Bob private key in ``[2, p - 2]``.

    Returns:
    Dict[str, int]: Exchange summary with keys, public values, and secret.

    Examples:
    >>> diffie_hellman_exchange(23, 5, 6, 15)["shared_secret"]
    2
    """
    p_val, g_val = validate_dh_parameters(p, g)
    if alice_private is None:
        a_priv, a_pub = _generate_keypair(p_val, g_val)
    else:
        a_priv = validate_integer(
            alice_private, "alice_private", min_value=2, max_value=p_val - 2
        )
        a_pub = compute_public_key(a_priv, p_val, g_val)

    if bob_private is None:
        b_priv, b_pub = _generate_keypair(p_val, g_val)
    else:
        b_priv = validate_integer(
            bob_private, "bob_private", min_value=2, max_value=p_val - 2
        )
        b_pub = compute_public_key(b_priv, p_val, g_val)

    a_shared = compute_shared_secret(b_pub, a_priv, p_val)
    b_shared = compute_shared_secret(a_pub, b_priv, p_val)
    return {
        "p": p_val,
        "g": g_val,
        "alice_private": a_priv,
        "bob_private": b_priv,
        "alice_public": a_pub,
        "bob_public": b_pub,
        "alice_shared": a_shared,
        "bob_shared": b_shared,
        "shared_secret": a_shared,
    }
