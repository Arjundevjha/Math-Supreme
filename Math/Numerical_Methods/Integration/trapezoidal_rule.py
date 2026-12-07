# Numerical integration using the composite Trapezoidal rule
"""Composite Trapezoidal rule for functions and discrete sample points."""
# pylint: disable=duplicate-code
from typing import Callable, Sequence, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_SUBINTERVALS = 1000000


def _ensure_finite(value: Number, name: str) -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def trapezoidal_rule(
    func: Callable[[float], Number],
    a: Number,
    b: Number,
    n: int = 1000,
) -> float:
    """
    Approximate the definite integral of func(x) over [a, b] using the
    composite Trapezoidal rule with n subintervals.

    Parameters:
    func (Callable[[float], Number]): Integrand function.
    a (Number): Lower limit of integration.
    b (Number): Upper limit of integration.
    n (int): Number of equal subintervals (default: 1000).

    Returns:
    float: Approximate value of the definite integral.

    Examples:
    >>> round(trapezoidal_rule(lambda x: x * x, 0, 1, n=1000), 5)
    0.33333
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    lower = _ensure_finite(a, "a")
    upper = _ensure_finite(b, "b")

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if not 1 <= n <= MAX_SUBINTERVALS:
        raise ValueError(f"n must be between 1 and {MAX_SUBINTERVALS}.")

    if lower == upper:
        return 0.0

    h = (upper - lower) / n
    total = 0.5 * (
        _ensure_finite(func(lower), "func(a)")
        + _ensure_finite(func(upper), "func(b)")
    )
    for i in range(1, n):
        total += _ensure_finite(func(lower + i * h), "func(x)")
    return total * h


def trapezoidal_from_points(
    x_values: Sequence[Number], y_values: Sequence[Number]
) -> float:
    """
    Approximate the definite integral from discrete (x, y) sample points
    using the Trapezoidal rule.

    Parameters:
    x_values (Sequence[Number]): Strictly increasing x coordinates.
    y_values (Sequence[Number]): Corresponding y = f(x) values.

    Returns:
    float: Approximate integral over [x_values[0], x_values[-1]].

    Examples:
    >>> trapezoidal_from_points([0, 1, 2], [0, 1, 4])
    3.0
    """
    if not isinstance(x_values, (list, tuple)) or not isinstance(
        y_values, (list, tuple)
    ):
        raise TypeError("x_values and y_values must be lists or tuples.")
    if len(x_values) != len(y_values):
        raise ValueError("x_values and y_values must have the same length.")
    if len(x_values) < 2:
        raise ValueError("At least two sample points are required.")
    if len(x_values) > MAX_SUBINTERVALS + 1:
        raise ValueError(
            f"Number of points exceeds limit of {MAX_SUBINTERVALS + 1}."
        )

    xs = [_ensure_finite(x, "x_values") for x in x_values]
    ys = [_ensure_finite(y, "y_values") for y in y_values]

    area = 0.0
    for i in range(len(xs) - 1):
        dx = xs[i + 1] - xs[i]
        if dx <= 0.0:
            raise ValueError("x_values must be strictly increasing.")
        area += 0.5 * (ys[i] + ys[i + 1]) * dx
    return area
