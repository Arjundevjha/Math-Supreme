"""Unit tests for Complex Numbers: operations, polar form, and De Moivre."""
import pytest

from Math.Algebra.Complex_Numbers.complex_operations import (
    complex_add,
    complex_conjugate,
    complex_divide,
    complex_modulus,
    complex_multiply,
    complex_subtract,
)
from Math.Algebra.Complex_Numbers.de_moivre_theorem import (
    de_moivre_power,
    de_moivre_roots,
)
from Math.Algebra.Complex_Numbers.polar_form import PI, from_polar, to_polar


def test_complex_arithmetic():
    z1 = (3, 4)
    z2 = (1, -2)
    assert complex_add(z1, z2) == (4.0, 2.0)
    assert complex_subtract(z1, z2) == (2.0, 6.0)
    # (3+4i)(1-2i) = 3 - 6i + 4i + 8 = 11 - 2i
    assert complex_multiply(z1, z2) == (11.0, -2.0)
    # (3+4i)/(1-2i) = (3-8)/5 + (4+6)/5 i = -1 + 2i
    assert complex_divide(z1, z2) == (-1.0, 2.0)
    assert complex_conjugate(z1) == (3.0, -4.0)
    assert complex_modulus(z1) == pytest.approx(5.0)

    with pytest.raises(ValueError):
        complex_divide(z1, (0, 0))
    with pytest.raises(TypeError):
        complex_add((True, 1), (1, 1))


def test_polar_form_all_quadrants():
    cases = [
        (1.0, 1.0),
        (-1.0, 1.0),
        (-1.0, -1.0),
        (1.0, -1.0),
        (3.0, 0.0),
        (-3.0, 0.0),
        (0.0, 2.0),
        (0.0, -2.0),
        (0.0, 0.0),
    ]
    for a, b in cases:
        r, theta = to_polar(a, b)
        ra, rb = from_polar(r, theta)
        assert ra == pytest.approx(a, abs=1e-9)
        assert rb == pytest.approx(b, abs=1e-9)

    with pytest.raises(ValueError):
        from_polar(-1, 0)
    with pytest.raises(TypeError):
        to_polar(True, 1)


def test_de_moivre_theorem():
    # (1 + i)^4 = (sqrt(2) * e^(i*pi/4))^4 = 4 * e^(i*pi) = -4 + 0i
    r, theta = to_polar(1, 1)
    a, b = de_moivre_power(r, theta, 4)
    assert a == pytest.approx(-4.0, abs=1e-9)
    assert b == pytest.approx(0.0, abs=1e-9)

    # 4th roots of unity: 1, i, -1, -i
    roots = de_moivre_roots(1, 0, 4)
    assert len(roots) == 4
    expected = [(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)]
    for (ra, rb), (ea, eb) in zip(roots, expected):
        assert ra == pytest.approx(ea, abs=1e-9)
        assert rb == pytest.approx(eb, abs=1e-9)

    assert de_moivre_power(2, PI / 3, 0) == (1.0, 0.0)
    with pytest.raises(ValueError):
        de_moivre_power(0, 0, -1)
    with pytest.raises(ValueError):
        de_moivre_roots(1, 0, 0)
