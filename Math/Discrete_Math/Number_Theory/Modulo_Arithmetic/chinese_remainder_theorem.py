# Chinese Remainder Theorem for systems of linear congruences
"""Chinese Remainder Theorem solver for pairwise coprime moduli."""
from typing import Sequence, Tuple

from Math.Discrete_Math.Number_Theory.extended_euclidean_algorithm import (
    extended_gcd,
    modular_inverse,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmetic.modular_exponentiation import (
    _validate_int_bound,
)

MAX_CONGRUENCES = 1000


def chinese_remainder_theorem(
    remainders: Sequence[int], moduli: Sequence[int]
) -> Tuple[int, int]:
    """
    Solve the system of congruences x === r_i (mod m_i) for pairwise coprime
    positive moduli m_i.

    Parameters:
    remainders (Sequence[int]): Sequence of integer remainders r_i.
    moduli (Sequence[int]): Sequence of pairwise coprime moduli m_i >= 2.

    Returns:
    Tuple[int, int]: Tuple (x, M) where 0 <= x < M and M = prod(m_i).

    Examples:
    >>> chinese_remainder_theorem([2, 3, 2], [3, 5, 7])
    (23, 105)
    """
    if not isinstance(remainders, (list, tuple)) or not isinstance(
        moduli, (list, tuple)
    ):
        raise TypeError("remainders and moduli must be lists or tuples.")
    if not remainders or len(remainders) != len(moduli):
        raise ValueError(
            "remainders and moduli must be non-empty and of equal length."
        )
    if len(moduli) > MAX_CONGRUENCES:
        raise ValueError(
            f"Number of congruences exceeds limit of {MAX_CONGRUENCES}."
        )

    rems = [_validate_int_bound(r, "remainder") for r in remainders]
    mods = [_validate_int_bound(m, "modulus") for m in moduli]
    for mod in mods:
        if mod < 2:
            raise ValueError("All moduli must be integers >= 2.")

    # Verify pairwise coprimality and compute total product M
    total_mod = 1
    for i, mod_i in enumerate(mods):
        for mod_j in mods[i + 1:]:
            gcd_val, _, _ = extended_gcd(mod_i, mod_j)
            if gcd_val != 1:
                raise ValueError("Moduli must be pairwise coprime.")
        total_mod *= mod_i

    solution = 0
    for rem_i, mod_i in zip(rems, mods):
        partial = total_mod // mod_i
        inv = modular_inverse(partial, mod_i)
        solution = (solution + rem_i * partial * inv) % total_mod

    return (solution, total_mod)
