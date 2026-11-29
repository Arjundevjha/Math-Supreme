"""Unit tests for Discrete Math combinatorics and number theory modules."""
import pytest

from Math.Discrete_Math.Combinatorics.catalan_numbers import (
    catalan_number,
    catalan_sequence,
)
from Math.Discrete_Math.Combinatorics.derangements import derangements
from Math.Discrete_Math.Combinatorics.stirling_numbers import (
    stirling_first_kind,
    stirling_second_kind,
)
from Math.Discrete_Math.Number_Theory.extended_euclidean_algorithm import (
    extended_gcd,
    modular_inverse,
)
from Math.Discrete_Math.Number_Theory.legendre_symbol import legendre_symbol
from Math.Discrete_Math.Number_Theory.miller_rabin_primality import (
    is_probable_prime,
)


def test_derangements():
    assert [derangements(i) for i in range(7)] == [1, 0, 1, 2, 9, 44, 265]
    with pytest.raises(ValueError):
        derangements(-1)
    with pytest.raises(TypeError):
        derangements(True)
    with pytest.raises(ValueError):
        derangements(10001)


def test_stirling_numbers():
    # Sum of c(n, k) for k=0..n equals n!
    assert sum(stirling_first_kind(5, k) for k in range(6)) == 120
    assert stirling_first_kind(4, 2) == 11
    assert stirling_first_kind(0, 0) == 1
    assert stirling_first_kind(3, 5) == 0

    # S(n, 2) = 2^(n-1) - 1
    assert stirling_second_kind(4, 2) == 7
    assert stirling_second_kind(5, 2) == 15
    assert stirling_second_kind(0, 0) == 1
    assert stirling_second_kind(3, 0) == 0

    with pytest.raises(TypeError):
        stirling_first_kind(True, 1)
    with pytest.raises(ValueError):
        stirling_second_kind(-1, 1)


def test_catalan_numbers():
    expected = [1, 1, 2, 5, 14, 42, 132, 429]
    assert [catalan_number(i) for i in range(8)] == expected
    assert catalan_sequence(8) == expected
    assert catalan_sequence(0) == []

    with pytest.raises(ValueError):
        catalan_number(-1)
    with pytest.raises(TypeError):
        catalan_sequence(True)


def test_extended_euclidean_and_modular_inverse():
    for a, b in [(30, 20), (240, 46), (-35, 15), (0, 7)]:
        g, x, y = extended_gcd(a, b)
        assert g >= 0
        assert a * x + b * y == g

    inv = modular_inverse(3, 11)
    assert inv == 4
    assert (3 * inv) % 11 == 1

    inv_neg = modular_inverse(-3, 11)
    assert (-3 * inv_neg) % 11 == 1

    with pytest.raises(ValueError):
        modular_inverse(6, 9)
    with pytest.raises(ValueError):
        modular_inverse(2, 1)
    with pytest.raises(TypeError):
        extended_gcd(True, 5)


def test_miller_rabin_primality():
    primes = [2, 3, 5, 7, 11, 13, 997, 104729, 2147483647]
    for p in primes:
        assert is_probable_prime(p) is True

    # Composites including Carmichael numbers 561, 1105, 1729, 41041
    composites = [-5, 0, 1, 4, 9, 15, 561, 1105, 1729, 41041, 1000001]
    for c in composites:
        assert is_probable_prime(c) is False

    with pytest.raises(TypeError):
        is_probable_prime(True)
    with pytest.raises(ValueError):
        is_probable_prime(10**101)


def test_legendre_symbol():
    # Modulo 7: quadratic residues are {1, 2, 4}
    assert [legendre_symbol(a, 7) for a in range(7)] == [0, 1, 1, -1, 1, -1, -1]
    assert legendre_symbol(14, 7) == 0
    assert legendre_symbol(-1, 5) == 1
    assert legendre_symbol(-1, 7) == -1

    with pytest.raises(ValueError):
        legendre_symbol(3, 2)
    with pytest.raises(ValueError):
        legendre_symbol(3, 9)
    with pytest.raises(TypeError):
        legendre_symbol(True, 7)
