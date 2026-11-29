"""Unit tests for Bisection, Newton-Raphson, Trapezoidal, and Simpson rules."""
import pytest

from Math.Numerical_Methods.Integration.simpson_rule import (
    simpson_rule,
    simpson_three_eighths,
)
from Math.Numerical_Methods.Integration.trapezoidal_rule import (
    trapezoidal_from_points,
    trapezoidal_rule,
)
from Math.Numerical_Methods.Root_Finding.bisection_method import (
    bisection_method,
)
from Math.Numerical_Methods.Root_Finding.newton_raphson import newton_raphson


def test_bisection_method():
    root = bisection_method(lambda x: x * x - 2.0, 1.0, 2.0, tol=1e-12)
    assert root == pytest.approx(2.0 ** 0.5, abs=1e-10)

    # Exact endpoint roots
    assert bisection_method(lambda x: x - 1.0, 1.0, 3.0) == pytest.approx(1.0)
    assert bisection_method(lambda x: x - 3.0, 1.0, 3.0) == pytest.approx(3.0)


def test_bisection_validation():
    with pytest.raises(TypeError):
        bisection_method("not_callable", 0, 1)
    with pytest.raises(ValueError):
        bisection_method(lambda x: x, 2, 1)
    with pytest.raises(ValueError):
        bisection_method(lambda x: x * x + 1, -1, 1)
    with pytest.raises(TypeError):
        bisection_method(lambda x: x, True, 2)


def test_newton_raphson():
    # Analytical derivative
    root_exact = newton_raphson(
        lambda x: x * x - 9.0, 2.0, derivative=lambda x: 2.0 * x
    )
    assert root_exact == pytest.approx(3.0, abs=1e-10)

    # Numerical finite-difference derivative
    root_num = newton_raphson(lambda x: x ** 3 - 27.0, 2.5)
    assert root_num == pytest.approx(3.0, abs=1e-9)


def test_newton_raphson_errors():
    with pytest.raises(ValueError):
        newton_raphson(lambda x: x * x + 1.0, 0.0, derivative=lambda x: 2.0 * x)
    with pytest.raises(ValueError):
        newton_raphson(lambda x: x * x + 1.0, 1.0, max_iter=5)
    with pytest.raises(TypeError):
        newton_raphson(lambda x: x, False)


def test_trapezoidal_rule():
    # Integral of x^2 from 0 to 1 is 1/3
    approx = trapezoidal_rule(lambda x: x * x, 0, 1, n=2000)
    assert approx == pytest.approx(1.0 / 3.0, abs=1e-6)
    assert trapezoidal_rule(lambda x: x, 2, 2, n=10) == 0.0

    # Discrete points: y = 2x over [0, 3] => area = 9.0
    assert trapezoidal_from_points([0, 1, 3], [0, 2, 6]) == pytest.approx(9.0)

    with pytest.raises(ValueError):
        trapezoidal_from_points([0, 2, 1], [0, 2, 1])
    with pytest.raises(ValueError):
        trapezoidal_rule(lambda x: x, 0, 1, n=0)


def test_simpson_rules():
    # Simpson 1/3 and 3/8 are exact for cubics: int_0^2 x^3 dx = 4.0
    assert simpson_rule(lambda x: x ** 3, 0, 2, n=10) == pytest.approx(
        4.0, abs=1e-12
    )
    assert simpson_three_eighths(
        lambda x: x ** 3, 0, 2, n=9
    ) == pytest.approx(4.0, abs=1e-12)

    # 4 * int_0^1 1/(1 + x^2) dx = pi
    pi_approx = 4.0 * simpson_rule(lambda x: 1.0 / (1.0 + x * x), 0, 1, n=200)
    assert pi_approx == pytest.approx(3.141592653589793, abs=1e-10)

    with pytest.raises(ValueError):
        simpson_rule(lambda x: x, 0, 1, n=3)
    with pytest.raises(ValueError):
        simpson_three_eighths(lambda x: x, 0, 1, n=4)
    with pytest.raises(TypeError):
        simpson_rule(lambda x: x, 0, 1, n=True)
