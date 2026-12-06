"""Unit tests for first-order, Euler, RK4, and second-order ODE solvers."""
import pytest

from Math.Calculus.Differential_Equations.euler_method import euler_method
from Math.Calculus.Differential_Equations.first_order_ode import (
    E_CONST,
    solve_linear_first_order_constant,
    solve_separable_exponential,
)
from Math.Calculus.Differential_Equations.runge_kutta_4th_order import (
    runge_kutta_4,
)
from Math.Calculus.Differential_Equations.second_order_homogeneous import (
    characteristic_roots,
    solve_second_order_homogeneous,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine


def test_first_order_ode_solvers():
    assert solve_separable_exponential(1, 0, 2, 1) == pytest.approx(
        2.0 * E_CONST
    )
    assert solve_separable_exponential(-0.5, 2, 10, 2) == pytest.approx(10.0)
    assert solve_linear_first_order_constant(0, 3, 1, 2, 5) == pytest.approx(
        14.0
    )
    # y' + 2y = 4, y(0) = 1 -> y(x) = 2 - e^(-2x)
    expected = 2.0 - (E_CONST ** -2.0)
    assert solve_linear_first_order_constant(2, 4, 0, 1, 1) == pytest.approx(
        expected
    )


def test_euler_and_rk4_methods():
    euler_pts = euler_method(lambda x, y: y, 0, 1, 0.5, 2)
    assert euler_pts == [(0.0, 1.0), (0.5, 1.5), (1.0, 2.25)]
    assert euler_method(lambda x, y: x + y, 1, 2, 0.1, 0) == [(1.0, 2.0)]

    rk4_pts = runge_kutta_4(lambda x, y: y, 0, 1, 0.1, 10)
    assert len(rk4_pts) == 11
    assert rk4_pts[-1][0] == pytest.approx(1.0)
    assert rk4_pts[-1][1] == pytest.approx(E_CONST, rel=1e-5)

    # y' = cos(x), y(0) = 0 -> y(1) = sin(1)
    rk4_trig = runge_kutta_4(lambda x, y: cosine(x), 0, 0, 0.1, 10)
    assert rk4_trig[-1][1] == pytest.approx(sine(1.0), rel=1e-5)


def test_second_order_homogeneous():
    # Distinct real: y'' - 3y' + 2y = 0, y(0)=2, y'(0)=3 -> e^x + e^(2x)
    kind, roots = characteristic_roots(1, -3, 2)
    assert kind == "distinct_real"
    assert roots == pytest.approx((2.0, 1.0))
    assert solve_second_order_homogeneous(1, -3, 2, 2, 3, 1) == pytest.approx(
        E_CONST + (E_CONST ** 2)
    )

    # Repeated real: y'' - 2y' + y = 0, y(0)=1, y'(0)=2 -> (1 + x) * e^x
    kind_rep, roots_rep = characteristic_roots(1, -2, 1)
    assert kind_rep == "repeated_real"
    assert roots_rep == pytest.approx((1.0,))
    assert solve_second_order_homogeneous(1, -2, 1, 1, 2, 1) == pytest.approx(
        2.0 * E_CONST
    )

    # Complex conjugate: y'' + y = 0, y(0)=1, y'(0)=0 -> cos(x)
    kind_cmp, roots_cmp = characteristic_roots(1, 0, 1)
    assert kind_cmp == "complex_conjugate"
    assert roots_cmp[0] == pytest.approx(complex(0.0, 1.0))
    assert solve_second_order_homogeneous(
        1, 0, 1, 1, 0, 1.0
    ) == pytest.approx(cosine(1.0))


def test_differential_equations_validation():
    with pytest.raises(TypeError):
        solve_separable_exponential(True, 0, 1, 1)
    with pytest.raises(ValueError):
        solve_separable_exponential(1, 0, 1, 1000)
    with pytest.raises(TypeError):
        euler_method("not_callable", 0, 1, 0.1, 5)
    with pytest.raises(ValueError):
        euler_method(lambda x, y: y, 0, 1, 0.0, 5)
    with pytest.raises(ValueError):
        runge_kutta_4(lambda x, y: y, 0, 1, 0.1, -1)
    with pytest.raises(TypeError):
        runge_kutta_4(lambda x, y: y, 0, 1, 0.1, True)
    with pytest.raises(ValueError):
        characteristic_roots(0, 1, 1)
    with pytest.raises(ValueError):
        solve_second_order_homogeneous(1, -3, 2, 1, 0, 1000)
