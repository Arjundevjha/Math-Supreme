# Tests for Calculus definite integral and geometric area module
"""Unit tests for Math.Calculus.Integration.definite_integral_area."""

import pytest

from Math.Calculus.Integration.definite_integral_area import (
    area_between_curves,
    area_under_curve,
    average_value_of_function,
    definite_integral,
    definite_integral_polynomial,
)


def test_definite_integral_methods() -> None:
    """Verify Simpson, trapezoidal, and midpoint rules on polynomial curves."""
    assert definite_integral(
        lambda x: x**3, 0, 2, n=100, method="simpson"
    ) == pytest.approx(4.0, rel=1e-9)
    assert definite_integral(
        lambda x: x**2, 0, 3, n=1000, method="trapezoidal"
    ) == pytest.approx(9.0, rel=1e-5)
    assert definite_integral(
        lambda x: x**2, 0, 3, n=1000, method="midpoint"
    ) == pytest.approx(9.0, rel=1e-5)
    # Reversed bounds negate the signed integral; equal bounds give 0
    assert definite_integral(lambda x: x, 2, 0, n=20) == pytest.approx(-2.0)
    assert definite_integral(lambda x: x, 5, 5, n=20) == pytest.approx(0.0)


def test_area_under_curve() -> None:
    """Verify unsigned geometric area for sign-changing functions."""
    assert area_under_curve(lambda x: x, -2, 2, n=200) == pytest.approx(
        4.0, rel=1e-4
    )
    assert area_under_curve(lambda x: -3.0, 4, 1, n=10) == pytest.approx(9.0)
    assert area_under_curve(lambda x: x, 2, 2, n=10) == pytest.approx(0.0)


def test_area_between_curves() -> None:
    """Verify geometric area between intersecting and non-intersecting curves."""
    # Area between y = x and y = x^2 on [0, 1] is 1/6
    assert area_between_curves(
        lambda x: x, lambda x: x * x, 0, 1, n=200
    ) == pytest.approx(1.0 / 6.0, rel=1e-6)
    # Reversed limits give same positive area
    assert area_between_curves(
        lambda x: x, lambda x: x * x, 1, 0, n=200
    ) == pytest.approx(1.0 / 6.0, rel=1e-6)
    # Identical curves have zero area between them
    assert area_between_curves(
        lambda x: x + 1, lambda x: x + 1, 0, 5, n=20
    ) == pytest.approx(0.0)


def test_average_value_of_function() -> None:
    """Verify mean value of a function on an interval."""
    assert average_value_of_function(
        lambda x: x * x, 0, 3, n=100
    ) == pytest.approx(3.0, rel=1e-9)
    assert average_value_of_function(
        lambda x: 5.0, -2, 7, n=10
    ) == pytest.approx(5.0)
    with pytest.raises(ValueError):
        average_value_of_function(lambda x: x, 2, 2)


def test_definite_integral_polynomial() -> None:
    """Verify exact polynomial definite integration via antiderivative."""
    # Integral of (1 + 2x + 3x^2) from 0 to 2 is [x + x^2 + x^3]_0^2 = 14
    assert definite_integral_polynomial([1, 2, 3], 0, 2) == pytest.approx(14.0)
    assert definite_integral_polynomial([1, 2, 3], 2, 0) == pytest.approx(
        -14.0
    )
    assert definite_integral_polynomial([0, 0], 0, 5) == pytest.approx(0.0)
    assert definite_integral_polynomial([1, 2], 3, 3) == pytest.approx(0.0)


def test_definite_integral_validation() -> None:
    """Verify strict validation for callables, bounds, n, and method."""
    with pytest.raises(TypeError):
        definite_integral("not callable", 0, 1)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        definite_integral(lambda x: x, True, 1)
    with pytest.raises(ValueError):
        definite_integral(lambda x: x, 0, float("inf"))
    with pytest.raises(ValueError):
        definite_integral(lambda x: x, 0, 1, n=3, method="simpson")
    with pytest.raises(ValueError):
        definite_integral(lambda x: x, 0, 1, n=0)
    with pytest.raises(ValueError):
        definite_integral(lambda x: x, 0, 1, n=200_001)
    with pytest.raises(ValueError):
        definite_integral(lambda x: x, 0, 1, method="unknown")
    with pytest.raises(ValueError):
        definite_integral(lambda _: float("nan"), 0, 1, n=10)
