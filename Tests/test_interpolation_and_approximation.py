"""Unit tests for Lagrange, Newton divided difference, and cubic splines."""
import pytest

from Math.Numerical_Methods.Interpolation_and_Approximation.cubic_spline import (
    cubic_spline_evaluate,
    natural_cubic_spline_coefficients,
)
from Math.Numerical_Methods.Interpolation_and_Approximation.lagrange_interpolation import (
    lagrange_basis,
    lagrange_interpolate,
)
from Math.Numerical_Methods.Interpolation_and_Approximation.newton_divided_difference import (
    divided_difference_table,
    newton_interpolate,
)


def test_lagrange_interpolation():
    assert lagrange_basis([0, 1, 2], 1, 1.0) == pytest.approx(1.0)
    assert lagrange_basis([0, 1, 2], 1, 0.0) == pytest.approx(0.0)
    assert lagrange_basis([0, 1, 2], 1, 0.5) == pytest.approx(0.75)

    # Exact recovery of quadratic f(x) = x^2 + x + 1
    xs = [0, 1, 2]
    ys = [1, 3, 7]
    assert lagrange_interpolate(xs, ys, 1.5) == pytest.approx(4.75)
    assert lagrange_interpolate(xs, ys, 3.0) == pytest.approx(13.0)

    # Single point constant interpolation
    assert lagrange_interpolate([5], [42], 10) == pytest.approx(42.0)


def test_newton_divided_difference_interpolation():
    xs = [0, 1, 2, 3]
    # f(x) = 2x^3 - x + 1 -> [1, 2, 15, 52]
    ys = [2 * (x ** 3) - x + 1 for x in xs]
    table = divided_difference_table(xs, ys)
    assert table[0][0] == pytest.approx(1.0)
    assert table[3][3] == pytest.approx(2.0)

    for test_x in [-0.5, 0.5, 1.5, 2.5, 4.0]:
        expected = 2 * (test_x ** 3) - test_x + 1
        assert newton_interpolate(xs, ys, test_x) == pytest.approx(expected)
        assert lagrange_interpolate(xs, ys, test_x) == pytest.approx(expected)


def test_natural_cubic_spline():
    xs = [0, 1, 2]
    ys = [0, 1, 0]
    coeffs = natural_cubic_spline_coefficients(xs, ys)
    assert len(coeffs) == 2
    assert coeffs[0] == pytest.approx((0.0, 1.5, 0.0, -0.5))
    assert coeffs[1] == pytest.approx((1.0, 0.0, -1.5, 0.5))

    for xi, yi in zip(xs, ys):
        assert cubic_spline_evaluate(xs, ys, xi) == pytest.approx(yi)
    assert cubic_spline_evaluate(xs, ys, 0.5) == pytest.approx(0.6875)
    assert cubic_spline_evaluate(xs, ys, 1.5) == pytest.approx(0.6875)

    # Two-point linear spline
    assert natural_cubic_spline_coefficients([0, 2], [1, 5]) == [
        (1.0, 2.0, 0.0, 0.0)
    ]
    assert cubic_spline_evaluate([0, 2], [1, 5], 1.0) == pytest.approx(3.0)


def test_interpolation_validation():
    with pytest.raises(TypeError):
        lagrange_interpolate("bad", [1, 2], 0)
    with pytest.raises(TypeError):
        lagrange_interpolate([True, 1], [1, 2], 0)
    with pytest.raises(TypeError):
        lagrange_basis([0, 1], True, 0.5)
    with pytest.raises(ValueError):
        lagrange_interpolate([0, 1], [1], 0.5)
    with pytest.raises(ValueError):
        lagrange_interpolate([1, 1], [2, 3], 1.0)
    with pytest.raises(ValueError):
        lagrange_interpolate([0, 1], [1, float("nan")], 0.5)
    with pytest.raises(ValueError):
        cubic_spline_evaluate([0, 2, 1], [0, 1, 2], 1.0)
    with pytest.raises(ValueError):
        cubic_spline_evaluate([0, 1, 2], [0, 1, 0], 2.5)
    with pytest.raises(ValueError):
        cubic_spline_evaluate([0], [1], 0.0)
