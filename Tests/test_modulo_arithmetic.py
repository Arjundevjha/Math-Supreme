"""Unit tests for Modulo Arithmetic modules."""
import pytest

from Math.Discrete_Math.Number_Theory.Modulo_Arithmatic.chinese_remainder_theorem import (
    chinese_remainder_theorem,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmatic.eulers_totient_function import (
    euler_totient,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmatic.fermat_little_theorem import (
    fermat_modular_inverse,
    fermat_primality_check,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmatic.modular_exponentiation import (
    modular_exponentiation,
)


def test_modular_exponentiation():
    assert modular_exponentiation(2, 10, 1000) == 24
    assert modular_exponentiation(5, 0, 7) == 1
    assert modular_exponentiation(5, 0, 1) == 0
    assert modular_exponentiation(-3, 3, 5) == 3

    with pytest.raises(ValueError):
        modular_exponentiation(2, -1, 5)
    with pytest.raises(ValueError):
        modular_exponentiation(2, 3, 0)
    with pytest.raises(TypeError):
        modular_exponentiation(True, 2, 5)


def test_chinese_remainder_theorem():
    x, mod = chinese_remainder_theorem([2, 3, 2], [3, 5, 7])
    assert (x, mod) == (23, 105)
    assert x % 3 == 2 and x % 5 == 3 and x % 7 == 2

    with pytest.raises(ValueError):
        chinese_remainder_theorem([1, 2], [4, 6])
    with pytest.raises(ValueError):
        chinese_remainder_theorem([1], [1])
    with pytest.raises(ValueError):
        chinese_remainder_theorem([], [])


def test_fermat_little_theorem():
    inv = fermat_modular_inverse(3, 11)
    assert inv == 4
    assert (3 * inv) % 11 == 1
    assert fermat_primality_check(2, 17) is True
    assert fermat_primality_check(2, 15) is False

    with pytest.raises(ValueError):
        fermat_modular_inverse(11, 11)
    with pytest.raises(ValueError):
        fermat_modular_inverse(2, 9)
    with pytest.raises(ValueError):
        fermat_primality_check(5, 5)


def test_euler_totient():
    assert [euler_totient(i) for i in range(1, 11)] == [
        1, 1, 2, 2, 4, 2, 6, 4, 6, 4
    ]
    # Multiplicativity for coprime 5 and 7: phi(35) == phi(5) * phi(7)
    assert euler_totient(35) == euler_totient(5) * euler_totient(7)

    with pytest.raises(ValueError):
        euler_totient(0)
    with pytest.raises(TypeError):
        euler_totient(True)
    with pytest.raises(ValueError):
        euler_totient(10**13)
