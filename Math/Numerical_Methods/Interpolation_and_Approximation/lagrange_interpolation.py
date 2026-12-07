# Lagrange polynomial interpolation
"""Lagrange basis and polynomial interpolation."""
from typing import List, Sequence, Tuple, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_POINTS = 1000


def validate_real_param(value: Number, name: str) -> float:
    """
    Validate that value is a finite int or float (rejecting bool).

    Parameters:
    value (Number): Numeric value to validate.
    name (str): Parameter name for error messages.

    Returns:
    float: Validated floating-point value.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def validate_points(
    x_points: Sequence[Number],
    y_points: Sequence[Number],
    min_points: int = 1,
) -> Tuple[List[float], List[float]]:
    """
    Validate paired (x, y) data points for interpolation.

    Parameters:
    x_points (Sequence[Number]): Sequence of x-coordinates.
    y_points (Sequence[Number]): Sequence of y-coordinates.
    min_points (int): Minimum required number of points (default: 1).

    Returns:
    Tuple[List[float], List[float]]: Validated float lists (xs, ys).
    """
    if not isinstance(x_points, (list, tuple)):
        raise TypeError("x_points must be a list or tuple.")
    if not isinstance(y_points, (list, tuple)):
        raise TypeError("y_points must be a list or tuple.")
    if len(x_points) != len(y_points):
        raise ValueError("x_points and y_points must have the same length.")
    if len(x_points) < min_points:
        raise ValueError(
            f"At least {min_points} point(s) are required for interpolation."
        )
    if len(x_points) > MAX_POINTS:
        raise ValueError(
            f"Number of points must not exceed {MAX_POINTS}."
        )

    xs = [validate_real_param(val, "x_points element") for val in x_points]
    ys = [validate_real_param(val, "y_points element") for val in y_points]

    if len(set(xs)) != len(xs):
        raise ValueError("x_points must contain distinct values.")
    return xs, ys


def lagrange_basis(
    x_points: Sequence[Number], index: int, x: Number
) -> float:
    """
    Evaluate the i-th Lagrange basis polynomial L_i(x) at x.

    Parameters:
    x_points (Sequence[Number]): Distinct x-coordinates of nodes.
    index (int): Basis index i in [0, len(x_points) - 1].
    x (Number): Evaluation point.

    Returns:
    float: Value of L_index(x).

    Examples:
    >>> lagrange_basis([0, 1, 2], 1, 0.5)
    0.75
    """
    if not isinstance(x_points, (list, tuple)):
        raise TypeError("x_points must be a list or tuple.")
    if not x_points or len(x_points) > MAX_POINTS:
        raise ValueError(
            f"x_points length must be between 1 and {MAX_POINTS}."
        )
    xs = [validate_real_param(val, "x_points element") for val in x_points]
    if len(set(xs)) != len(xs):
        raise ValueError("x_points must contain distinct values.")

    if isinstance(index, bool) or not isinstance(index, int):
        raise TypeError("index must be an integer.")
    if not 0 <= index < len(xs):
        raise ValueError(
            f"index must be between 0 and {len(xs) - 1}."
        )
    target_x = validate_real_param(x, "x")

    xi = xs[index]
    result = 1.0
    for j, xj in enumerate(xs):
        if j != index:
            result *= (target_x - xj) / (xi - xj)
    return result


def lagrange_interpolate(
    x_points: Sequence[Number], y_points: Sequence[Number], x: Number
) -> float:
    """
    Interpolate y(x) using the Lagrange interpolating polynomial.

    Parameters:
    x_points (Sequence[Number]): Distinct x-coordinates of nodes.
    y_points (Sequence[Number]): Corresponding y-coordinates.
    x (Number): Evaluation point.

    Returns:
    float: Interpolated value P(x).

    Examples:
    >>> lagrange_interpolate([0, 1, 2], [1, 3, 7], 1.5)
    4.75
    """
    xs, ys = validate_points(x_points, y_points, min_points=1)
    target_x = validate_real_param(x, "x")

    total = 0.0
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        basis = 1.0
        for j, xj in enumerate(xs):
            if j != i:
                basis *= (target_x - xj) / (xi - xj)
        total += yi * basis
    return total
