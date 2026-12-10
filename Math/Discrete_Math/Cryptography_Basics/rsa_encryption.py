"""Educational pure-Python textbook RSA keygen, encryption, and decryption.

Note: Intended solely for educational exploration of textbook RSA mechanics.
Do NOT use this implementation for production cryptography.
"""
import secrets
from typing import List, Optional, Sequence, Tuple

from Math.Discrete_Math.Number_Theory.Modulo_Arithmetic.modular_exponentiation import (  # noqa: E501
    modular_exponentiation,
)
from Math.Discrete_Math.Number_Theory.extended_euclidean_algorithm import (
    extended_gcd,
    modular_inverse,
)
from Math.Discrete_Math.Number_Theory.miller_rabin_primality import (
    is_probable_prime,
)
from Math.utils.math_utils import validate_integer

DEFAULT_PUBLIC_EXPONENT = 65537
MIN_KEY_BITS = 16
MAX_KEY_BITS = 128
MAX_TEXT_BYTES = 10000
MAX_RSA_INT = 10**100


def _generate_prime_bits(bits: int) -> int:
    """Generate a prime candidate with exact bit length using secrets."""
    high_bit = 1 << (bits - 1)
    while True:
        candidate = secrets.randbits(bits) | high_bit | 1
        if is_probable_prime(candidate):
            return candidate


def _select_exponent(phi: int, exponent: Optional[int]) -> int:
    """Validate an explicit RSA exponent or select a valid coprime one."""
    if exponent is not None:
        exp_val = validate_integer(
            exponent, "e", min_value=2, max_value=phi - 1
        )
        gcd_val, _, _ = extended_gcd(exp_val, phi)
        if gcd_val != 1:
            raise ValueError("Public exponent e must be coprime to phi(n).")
        return exp_val

    if phi > DEFAULT_PUBLIC_EXPONENT:
        gcd_val, _, _ = extended_gcd(DEFAULT_PUBLIC_EXPONENT, phi)
        if gcd_val == 1:
            return DEFAULT_PUBLIC_EXPONENT

    candidate = 3
    while candidate < phi:
        gcd_val, _, _ = extended_gcd(candidate, phi)
        if gcd_val == 1:
            return candidate
        candidate += 2
    raise ValueError("Unable to find a valid public exponent for phi(n).")


def _validate_rsa_key(key: object, name: str) -> Tuple[int, int]:
    """Validate an RSA key pair tuple ``(exponent, modulus)``."""
    if not isinstance(key, (list, tuple)) or len(key) != 2:
        raise TypeError(f"{name} must be a 2-tuple (exponent, modulus).")
    exp_val = validate_integer(
        key[0], f"{name}[0]", min_value=1, max_value=MAX_RSA_INT
    )
    mod_val = validate_integer(
        key[1], f"{name}[1]", min_value=2, max_value=MAX_RSA_INT
    )
    return exp_val, mod_val


def generate_keypair_from_primes(
    p: int, q: int, e: Optional[int] = None
) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """
    Construct educational RSA ``((e, n), (d, n))`` keys from primes p, q.

    Parameters:
    p (int): First prime integer.
    q (int): Second distinct prime integer.
    e (Optional[int]): Optional public exponent coprime to (p - 1)(q - 1).

    Returns:
    Tuple[Tuple[int, int], Tuple[int, int]]: ``(public_key, private_key)``.

    Examples:
    >>> generate_keypair_from_primes(61, 53, e=17)
    ((17, 3233), (2753, 3233))
    """
    p_val = validate_integer(p, "p", min_value=2, max_value=MAX_RSA_INT)
    q_val = validate_integer(q, "q", min_value=2, max_value=MAX_RSA_INT)
    if not is_probable_prime(p_val):
        raise ValueError("p must be a prime number.")
    if not is_probable_prime(q_val):
        raise ValueError("q must be a prime number.")
    if p_val == q_val:
        raise ValueError("p and q must be distinct primes.")

    modulus = p_val * q_val
    phi = (p_val - 1) * (q_val - 1)
    if phi <= 2:
        raise ValueError("phi(n) must exceed 2 to generate an RSA keypair.")

    public_exp = _select_exponent(phi, e)
    private_exp = modular_inverse(public_exp, phi)
    return (public_exp, modulus), (private_exp, modulus)


def generate_keypair(
    bit_length: int = 32,
) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """
    Generate an educational RSA keypair with ``bit_length`` in [16, 128].

    Parameters:
    bit_length (int): Approximate target modulus bit length (default: 32).

    Returns:
    Tuple[Tuple[int, int], Tuple[int, int]]: ``(public_key, private_key)``.

    Examples:
    >>> pub, priv = generate_keypair(32)
    >>> rsa_decrypt_int(rsa_encrypt_int(42, pub), priv)
    42
    """
    bits = validate_integer(
        bit_length,
        "bit_length",
        min_value=MIN_KEY_BITS,
        max_value=MAX_KEY_BITS,
    )
    p_bits = bits // 2
    q_bits = bits - p_bits
    prime_p = _generate_prime_bits(p_bits)
    prime_q = _generate_prime_bits(q_bits)
    while prime_q == prime_p:
        prime_q = _generate_prime_bits(q_bits)
    return generate_keypair_from_primes(prime_p, prime_q)


def rsa_encrypt_int(message: int, public_key: Tuple[int, int]) -> int:
    """
    Encrypt integer ``0 <= message < n`` using educational RSA public key.

    Parameters:
    message (int): Plaintext integer in ``[0, n - 1]``.
    public_key (Tuple[int, int]): RSA public key ``(e, n)``.

    Returns:
    int: Encrypted integer ciphertext.

    Examples:
    >>> rsa_encrypt_int(65, (17, 3233))
    2790
    """
    public_exp, modulus = _validate_rsa_key(public_key, "public_key")
    msg_val = validate_integer(
        message, "message", min_value=0, max_value=modulus - 1
    )
    return modular_exponentiation(msg_val, public_exp, modulus)


def rsa_decrypt_int(ciphertext: int, private_key: Tuple[int, int]) -> int:
    """
    Decrypt integer ``0 <= ciphertext < n`` using educational RSA private key.

    Parameters:
    ciphertext (int): Ciphertext integer in ``[0, n - 1]``.
    private_key (Tuple[int, int]): RSA private key ``(d, n)``.

    Returns:
    int: Decrypted plaintext integer.

    Examples:
    >>> rsa_decrypt_int(2790, (2753, 3233))
    65
    """
    private_exp, modulus = _validate_rsa_key(private_key, "private_key")
    cipher_val = validate_integer(
        ciphertext, "ciphertext", min_value=0, max_value=modulus - 1
    )
    return modular_exponentiation(cipher_val, private_exp, modulus)


def rsa_encrypt_text(
    plaintext: str, public_key: Tuple[int, int]
) -> List[int]:
    """
    Encrypt a UTF-8 string byte-by-byte using an educational RSA public key.

    Parameters:
    plaintext (str): UTF-8 string (up to 10,000 encoded bytes).
    public_key (Tuple[int, int]): RSA public key ``(e, n)`` with ``n > 255``.

    Returns:
    List[int]: List of encrypted integer blocks (one per UTF-8 byte).
    """
    if not isinstance(plaintext, str):
        raise TypeError("plaintext must be a string.")
    _, modulus = _validate_rsa_key(public_key, "public_key")
    if modulus <= 255:
        raise ValueError("Modulus n must exceed 255 to encrypt UTF-8 bytes.")
    raw = plaintext.encode("utf-8")
    if len(raw) > MAX_TEXT_BYTES:
        raise ValueError(
            f"Encoded plaintext exceeds maximum of {MAX_TEXT_BYTES} bytes."
        )
    return [rsa_encrypt_int(byte, public_key) for byte in raw]


def rsa_decrypt_text(
    ciphertext_blocks: Sequence[int], private_key: Tuple[int, int]
) -> str:
    """
    Decrypt integer blocks back into a UTF-8 string using an RSA private key.

    Parameters:
    ciphertext_blocks (Sequence[int]): Sequence of encrypted byte integers.
    private_key (Tuple[int, int]): RSA private key ``(d, n)`` with ``n > 255``.

    Returns:
    str: Decrypted UTF-8 plaintext string.
    """
    if not isinstance(ciphertext_blocks, (list, tuple)):
        raise TypeError("ciphertext_blocks must be a list or tuple.")
    _, modulus = _validate_rsa_key(private_key, "private_key")
    if modulus <= 255:
        raise ValueError("Modulus n must exceed 255 to decrypt UTF-8 bytes.")
    if len(ciphertext_blocks) > MAX_TEXT_BYTES:
        raise ValueError(
            f"ciphertext_blocks exceeds maximum of {MAX_TEXT_BYTES} blocks."
        )
    decoded_bytes = bytearray()
    for block in ciphertext_blocks:
        byte_val = rsa_decrypt_int(block, private_key)
        if not 0 <= byte_val <= 255:
            raise ValueError("Decrypted block is outside valid byte range.")
        decoded_bytes.append(byte_val)
    return bytes(decoded_bytes).decode("utf-8")
