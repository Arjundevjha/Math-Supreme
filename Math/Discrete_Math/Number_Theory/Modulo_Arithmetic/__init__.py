"""Modulo arithmetic package: CRT, Euclid, Fermat, totient, modexp."""
# pylint: disable=invalid-name

from .chinese_remainder_theorem import chinese_remainder_theorem
from .euclids_algorithm import are_coprime, euclids_gcd, euclids_steps
from .eulers_totient_function import euler_totient
from .fermat_little_theorem import (
    fermat_modular_inverse,
    fermat_primality_check,
)
from .modular_exponentiation import modular_exponentiation

__all__ = [
    "are_coprime",
    "chinese_remainder_theorem",
    "euclids_gcd",
    "euclids_steps",
    "euler_totient",
    "fermat_modular_inverse",
    "fermat_primality_check",
    "modular_exponentiation",
]
