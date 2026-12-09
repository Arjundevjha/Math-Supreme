"""Unit tests for Multivariable Calculus and Series Expansion modules."""
import pytest

from Math.Calculus.Multivariable_Calculus import (
    curl_3d,
    directional_derivative,
    divergence,
    double_integral_general,
    double_integral_rectangular,
    gradient_magnitude,
    gradient_vector,
    hessian_matrix,
    partial_derivative,
    second_partial_derivative,
    solve_lagrange_multiplier,
)
from Math.Calculus.Series_Expansion import (
    evaluate_fourier_series,
    fourier_coefficients,
    maclaurin_cos,
    maclaurin_exp,
    maclaurin_ln_one_plus_x,
    maclaurin_polynomial,
    maclaurin_sin,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import PI, POS_INF


def test_partials_hessian_gradient_and_directional():
    """Verify partials, symmetric Hessian, gradient, and directional deriv."""
    def func(pt):
        return pt[0] ** 3 + 2.0 * pt[0] * pt[1] + pt[1] ** 2

    assert partial_derivative(func, [1.0, 2.0], 0) == pytest.approx(
        7.0, abs=1e-5
    )
    assert partial_derivative(func, [1.0, 2.0], 1) == pytest.approx(
        6.0, abs=1e-5
    )
    assert second_partial_derivative(func, [1.0, 2.0], 0, 1) == pytest.approx(
        2.0, abs=1e-4
    )

    hess = hessian_matrix(func, [1.0, 2.0])
    assert hess[0] == pytest.approx([6.0, 2.0], abs=1e-3)
    assert hess[1] == pytest.approx([2.0, 2.0], abs=1e-3)

    grad = gradient_vector(func, [1.0, 2.0])
    assert grad == pytest.approx([7.0, 6.0], abs=1e-5)
    assert gradient_magnitude(func, [1.0, 2.0]) == pytest.approx(
        (7.0 ** 2 + 6.0 ** 2) ** 0.5, rel=1e-5
    )
    # Unit direction (3/5, 4/5) -> (7*3 + 6*4)/5 = 45/5 = 9.0
    assert directional_derivative(
        func, [1.0, 2.0], [3.0, 4.0]
    ) == pytest.approx(9.0, abs=1e-5)


def test_divergence_and_curl_identities():
    """Verify divergence, 3D curl, div(curl(F))=0, and curl(grad(f))=0."""
    assert divergence(
        lambda p: [p[0] ** 2, p[1] * p[2], p[2] ** 3], [2.0, 1.0, -1.0]
    ) == pytest.approx(4.0 - 1.0 + 3.0, abs=1e-5)

    assert curl_3d(lambda p: [-p[1], p[0], 0.0], [1.0, 2.0, 3.0]) == (
        pytest.approx([0.0, 0.0, 2.0], abs=1e-5)
    )

    # Curl of a gradient field vanishes: F = grad(x*y^2*z)
    def scalar_pot(pt):
        return pt[0] * (pt[1] ** 2) * pt[2]

    curl_of_grad = curl_3d(
        lambda pt: gradient_vector(scalar_pot, pt, step=1e-5),
        [1.5, -2.0, 0.8],
        step=1e-4,
    )
    assert curl_of_grad == pytest.approx([0.0, 0.0, 0.0], abs=1e-4)

    # Divergence of a curl field vanishes
    def vec_field(pt):
        return [pt[1] * pt[2], pt[0] * pt[2] ** 2, pt[0] ** 2 * pt[1]]

    div_of_curl = divergence(
        lambda pt: curl_3d(vec_field, pt, step=1e-4),
        [1.0, -1.5, 2.0],
        step=1e-3,
    )
    assert div_of_curl == pytest.approx(0.0, abs=1e-4)


def test_double_integrals_and_lagrange_multipliers():
    """Verify double integrals and KKT Lagrange multiplier solver."""
    rect = double_integral_rectangular(
        lambda x, y: x * y, [0.0, 2.0], [0.0, 3.0], nx=40, ny=40
    )
    assert rect == pytest.approx(9.0, rel=1e-6)

    # Area of unit quarter disk int_0^1 int_0^sqrt(1-x^2) 1 dy dx = pi / 4
    tri = double_integral_general(
        lambda x, y: x + y,
        [0.0, 1.0],
        (lambda x: 0.0, lambda x: x),
        nx=60,
        ny=60,
    )
    assert tri == pytest.approx(0.5, rel=1e-6)

    # Min x^2 + y^2 subject to x + y - 2 = 0 -> (1, 1)
    res1 = solve_lagrange_multiplier(
        lambda p: p[0] ** 2 + p[1] ** 2,
        lambda p: p[0] + p[1] - 2.0,
        [0.2, 0.5],
    )
    assert res1["converged"] is True
    assert res1["point"] == pytest.approx([1.0, 1.0], abs=1e-5)
    assert res1["objective_value"] == pytest.approx(2.0, abs=1e-5)

    # Max x + y on unit circle x^2 + y^2 - 1 = 0 -> (sqrt(2)/2, sqrt(2)/2)
    inv_s2 = 1.0 / (2.0 ** 0.5)
    res2 = solve_lagrange_multiplier(
        lambda p: p[0] + p[1],
        lambda p: p[0] ** 2 + p[1] ** 2 - 1.0,
        [0.8, 0.6],
        initial_lambda=0.5,
    )
    assert res2["converged"] is True
    assert res2["point"] == pytest.approx([inv_s2, inv_s2], abs=1e-5)


def test_maclaurin_and_fourier_series():
    """Verify Maclaurin and Fourier series against internal math functions."""
    assert maclaurin_polynomial([1, 2, 6], 2.0) == pytest.approx(17.0)
    assert maclaurin_exp(1.5, terms=25) == pytest.approx(
        exp_real(1.5), rel=1e-11
    )
    assert maclaurin_sin(0.8, terms=15) == pytest.approx(
        sine(0.8), rel=1e-11
    )
    assert maclaurin_cos(0.8, terms=15) == pytest.approx(
        cosine(0.8), rel=1e-11
    )
    assert maclaurin_ln_one_plus_x(0.4, terms=60) == pytest.approx(
        natural_log(1.4), rel=1e-10
    )

    # Fourier series of f(x) = cos(x) + 2*sin(2*x) on [-pi, pi]
    a0, a_c, b_c = fourier_coefficients(
        lambda x: cosine(x) + 2.0 * sine(2.0 * x),
        half_period=PI,
        num_harmonics=4,
        num_subintervals=100,
    )
    assert a0 == pytest.approx(0.0, abs=1e-6)
    assert a_c[0] == pytest.approx(1.0, abs=1e-5)
    assert b_c[1] == pytest.approx(2.0, abs=1e-5)
    val = evaluate_fourier_series(0.7, a0, a_c, b_c, half_period=PI)
    assert val == pytest.approx(cosine(0.7) + 2.0 * sine(1.4), abs=1e-5)


def test_multivariable_and_series_validation():
    """Verify bounds, typing, dimension, and domain enforcement."""
    with pytest.raises(ValueError):
        partial_derivative(lambda p: p[0], [1.0, 2.0], 2)
    with pytest.raises(ValueError):
        directional_derivative(lambda p: p[0], [1.0], [0.0])
    with pytest.raises(ValueError):
        curl_3d(lambda p: p, [1.0, 2.0])
    with pytest.raises(ValueError):
        double_integral_rectangular(
            lambda x, y: x + y, [0.0, 1.0], [0.0, 1.0], nx=5
        )
    with pytest.raises(ValueError):
        double_integral_general(
            lambda x, y: x, [0.0, 1.0], (lambda x: 0.0,)
        )
    with pytest.raises(ValueError):
        solve_lagrange_multiplier(
            lambda p: p[0], lambda p: p[0], [POS_INF]
        )

    with pytest.raises(ValueError):
        maclaurin_ln_one_plus_x(-1.0)
    with pytest.raises(ValueError):
        maclaurin_ln_one_plus_x(1.5)
    with pytest.raises(ValueError):
        fourier_coefficients(lambda x: x, half_period=0.0)
    with pytest.raises(ValueError):
        fourier_coefficients(lambda x: x, num_subintervals=11)
    with pytest.raises(ValueError):
        evaluate_fourier_series(0.0, 0.0, [1.0, 2.0], [1.0])
