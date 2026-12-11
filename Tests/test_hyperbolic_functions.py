"""Tests for hyperbolic and inverse hyperbolic functions."""
import pytest

from Math.Geometry.Trigonometry.Hyperbolic_Functions import (
    acosh,
    asinh,
    atanh,
    cosh,
    coth,
    csch,
    sech,
    sinh,
    tanh,
)


def test_sinh_cosh_at_zero_and_symmetry():
    """sinh(0) == 0, cosh(0) == 1, and odd/even symmetry holds."""
    assert sinh(0) == 0.0
    assert cosh(0) == 1.0
    for x in (0.5, 1.25, 3.5):
        assert sinh(-x) == pytest.approx(-sinh(x), rel=1e-12)
        assert cosh(-x) == pytest.approx(cosh(x), rel=1e-12)
        assert cosh(x) ** 2 - sinh(x) ** 2 == pytest.approx(1.0, rel=1e-10)


def test_tanh_and_reciprocals():
    """tanh, sech, csch, coth satisfy identities and asymptotic bounds."""
    assert tanh(0) == 0.0
    assert sech(0) == 1.0
    for x in (-2.0, -0.7, 0.7, 2.0):
        assert tanh(x) == pytest.approx(sinh(x) / cosh(x), rel=1e-12)
        assert sech(x) == pytest.approx(1.0 / cosh(x), rel=1e-12)
        assert csch(x) == pytest.approx(1.0 / sinh(x), rel=1e-12)
        assert coth(x) == pytest.approx(cosh(x) / sinh(x), rel=1e-12)

    assert tanh(50) == 1.0
    assert tanh(-50) == -1.0
    assert coth(50) == 1.0
    assert coth(-50) == -1.0
    assert sech(800) == 0.0
    assert csch(-800) == 0.0


def test_inverse_hyperbolic_round_trips():
    """asinh, acosh, and atanh invert sinh, cosh, and tanh."""
    for x in (-4.2, -1.0, 0.0, 0.75, 5.0):
        assert asinh(sinh(x)) == pytest.approx(x, abs=1e-10)

    assert acosh(1) == 0.0
    for x in (0.5, 2.0, 4.5):
        assert acosh(cosh(x)) == pytest.approx(x, rel=1e-10, abs=1e-10)

    assert atanh(0) == 0.0
    for x in (-0.9, -0.3, 0.4, 0.85):
        assert atanh(tanh(x)) == pytest.approx(x, rel=1e-10, abs=1e-10)


def test_hyperbolic_domain_and_type_errors():
    """Invalid types, bools, NaN/inf, and out-of-domain inputs raise errors."""
    with pytest.raises(TypeError):
        sinh(True)
    with pytest.raises(TypeError):
        tanh("1")
    with pytest.raises(ValueError):
        sinh(float("nan"))
    with pytest.raises(ValueError):
        cosh(701)
    with pytest.raises(ValueError):
        csch(0)
    with pytest.raises(ValueError):
        coth(0)
    with pytest.raises(ValueError):
        acosh(0.999)
    with pytest.raises(ValueError):
        atanh(1.0)
    with pytest.raises(ValueError):
        atanh(-1.0)
