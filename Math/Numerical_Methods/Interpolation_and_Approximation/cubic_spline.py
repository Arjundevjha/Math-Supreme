# Natural cubic spline interpolation
"""Natural cubic spline coefficient computation and evaluation."""
from typing import List, Sequence, Tuple

from Math.Numerical_Methods.Interpolation_and_Approximation.lagrange_interpolation import (
    Number,
    validate_points,
    validate_real_param,
)


def _validate_sorted_points(
    x_points: Sequence[Number], y_points: Sequence[Number]
) -> Tuple[List[float], List[float]]:
    """Validate at least 2 strictly increasing x_points and matching y."""
    xs, ys = validate_points(x_points, y_points, min_points=2)
    for i in range(len(xs) - 1):
        if xs[i] >= xs[i + 1]:
            raise ValueError(
                "x_points must be strictly increasing for cubic splines."
            )
    return xs, ys


def _solve_tridiagonal_c(
    xs: List[float], ys: List[float], hs: List[float]
) -> List[float]:
    """Solve the natural cubic spline tridiagonal system for c_i."""
    n = len(hs)
    alpha = [0.0] * (n + 1)
    for i in range(1, n):
        alpha[i] = (
            3.0 * (ys[i + 1] - ys[i]) / hs[i]
            - 3.0 * (ys[i] - ys[i - 1]) / hs[i - 1]
        )

    diag_l = [1.0] + [0.0] * n
    mu = [0.0] * (n + 1)
    z_vec = [0.0] * (n + 1)

    for i in range(1, n):
        diag_l[i] = 2.0 * (xs[i + 1] - xs[i - 1]) - hs[i - 1] * mu[i - 1]
        mu[i] = hs[i] / diag_l[i]
        z_vec[i] = (alpha[i] - hs[i - 1] * z_vec[i - 1]) / diag_l[i]

    diag_l[n] = 1.0
    c_vals = [0.0] * (n + 1)
    for j in range(n - 1, -1, -1):
        c_vals[j] = z_vec[j] - mu[j] * c_vals[j + 1]
    return c_vals


def natural_cubic_spline_coefficients(
    x_points: Sequence[Number], y_points: Sequence[Number]
) -> List[Tuple[float, float, float, float]]:
    """
    Compute natural cubic spline coefficients (a_i, b_i, c_i, d_i) for
    each interval [x_i, x_{i+1}], where:
    S_i(x) = a_i + b_i*(x - x_i) + c_i*(x - x_i)^2 + d_i*(x - x_i)^3.

    Parameters:
    x_points (Sequence[Number]): Strictly increasing x-coordinates (>= 2).
    y_points (Sequence[Number]): Corresponding y-coordinates.

    Returns:
    List[Tuple[float, float, float, float]]: Coefficients per interval.

    Examples:
    >>> natural_cubic_spline_coefficients([0, 1, 2], [0, 1, 0])
    [(0.0, 1.5, 0.0, -0.5), (1.0, 0.0, -1.5, 0.5)]
    """
    xs, ys = _validate_sorted_points(x_points, y_points)
    n = len(xs) - 1
    hs = [xs[i + 1] - xs[i] for i in range(n)]

    if n == 1:
        slope = (ys[1] - ys[0]) / hs[0]
        return [(ys[0], slope, 0.0, 0.0)]

    c_vals = _solve_tridiagonal_c(xs, ys, hs)
    b_vals = [0.0] * n
    d_vals = [0.0] * n

    for j in range(n - 1, -1, -1):
        b_vals[j] = (
            (ys[j + 1] - ys[j]) / hs[j]
            - hs[j] * (c_vals[j + 1] + 2.0 * c_vals[j]) / 3.0
        )
        d_vals[j] = (c_vals[j + 1] - c_vals[j]) / (3.0 * hs[j])

    return [(ys[i], b_vals[i], c_vals[i], d_vals[i]) for i in range(n)]


def cubic_spline_evaluate(
    x_points: Sequence[Number], y_points: Sequence[Number], x: Number
) -> float:
    """
    Evaluate the natural cubic spline at point x within [x_0, x_n].

    Parameters:
    x_points (Sequence[Number]): Strictly increasing x-coordinates (>= 2).
    y_points (Sequence[Number]): Corresponding y-coordinates.
    x (Number): Evaluation point in [x_points[0], x_points[-1]].

    Returns:
    float: Interpolated spline value S(x).

    Examples:
    >>> cubic_spline_evaluate([0, 1, 2], [0, 1, 0], 0.5)
    0.6875
    """
    xs, ys = _validate_sorted_points(x_points, y_points)
    target_x = validate_real_param(x, "x")

    if target_x < xs[0] or target_x > xs[-1]:
        raise ValueError(
            f"x must be within [{xs[0]}, {xs[-1]}] for spline interpolation."
        )

    coeffs = natural_cubic_spline_coefficients(xs, ys)
    idx = len(coeffs) - 1
    for i in range(len(coeffs)):
        if xs[i] <= target_x <= xs[i + 1]:
            idx = i
            break

    a_i, b_i, c_i, d_i = coeffs[idx]
    dx = target_x - xs[idx]
    return a_i + dx * (b_i + dx * (c_i + dx * d_i))
