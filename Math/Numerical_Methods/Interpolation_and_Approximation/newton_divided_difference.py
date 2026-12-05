# Newton divided difference interpolation
"""Newton divided difference table and polynomial evaluation."""
from typing import List, Sequence

from Math.Numerical_Methods.Interpolation_and_Approximation.lagrange_interpolation import (
    Number,
    validate_points,
    validate_real_param,
)


def divided_difference_table(
    x_points: Sequence[Number], y_points: Sequence[Number]
) -> List[List[float]]:
    """
    Construct the Newton divided difference table.

    Parameters:
    x_points (Sequence[Number]): Distinct x-coordinates of nodes.
    y_points (Sequence[Number]): Corresponding y-coordinates.

    Returns:
    List[List[float]]: Lower-triangular table where table[i][j] is the
        j-th order divided difference starting at index i - j.

    Examples:
    >>> divided_difference_table([0, 1, 2], [1, 3, 7])
    [[1.0], [3.0, 2.0], [7.0, 4.0, 1.0]]
    """
    xs, ys = validate_points(x_points, y_points, min_points=1)
    n = len(xs)
    table: List[List[float]] = [[y] for y in ys]

    for order in range(1, n):
        for row in range(order, n):
            numerator = table[row][order - 1] - table[row - 1][order - 1]
            denominator = xs[row] - xs[row - order]
            table[row].append(numerator / denominator)
    return table


def newton_interpolate(
    x_points: Sequence[Number], y_points: Sequence[Number], x: Number
) -> float:
    """
    Evaluate Newton's interpolating polynomial at x via Horner's method.

    Parameters:
    x_points (Sequence[Number]): Distinct x-coordinates of nodes.
    y_points (Sequence[Number]): Corresponding y-coordinates.
    x (Number): Evaluation point.

    Returns:
    float: Interpolated value P(x).

    Examples:
    >>> newton_interpolate([0, 1, 2], [1, 3, 7], 1.5)
    4.75
    """
    xs, _ = validate_points(x_points, y_points, min_points=1)
    target_x = validate_real_param(x, "x")
    table = divided_difference_table(xs, y_points)
    n = len(xs)

    # Diagonal entries table[i][i] are the Newton basis coefficients
    result = table[n - 1][n - 1]
    for i in range(n - 2, -1, -1):
        result = result * (target_x - xs[i]) + table[i][i]
    return result
