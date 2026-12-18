# 2D point reflection transformations across axes, origin, and arbitrary lines
"""Module for reflecting 2D points across axes, the origin, or any line."""

from typing import List, Sequence, Tuple

from Math.Geometry.Analytic_Geometry.transformations.translate import (
    MAX_COORD,
    Number,
    Point2D,
    validate_points_2d,
)
from Math.utils.math_utils import validate_real_number


def _validate_value(value: object, name: str) -> float:
    """Validate a finite coordinate or line coefficient within safe bounds."""
    return float(
        validate_real_number(
            value, name=name, min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )


def reflect_across_x_axis(x: Number, y: Number) -> Tuple[float, float]:
    """
    Reflect a 2D point (x, y) across the x-axis.

    Parameters:
    x (Union[int, float]): X-coordinate of the point.
    y (Union[int, float]): Y-coordinate of the point.

    Returns:
    Tuple[float, float]: Reflected point (x, -y).

    Examples:
    >>> reflect_across_x_axis(3, 4)
    (3.0, -4.0)
    """
    vx = _validate_value(x, "x")
    vy = _validate_value(y, "y")
    return (vx, 0.0 if vy == 0.0 else -vy)


def reflect_across_y_axis(x: Number, y: Number) -> Tuple[float, float]:
    """
    Reflect a 2D point (x, y) across the y-axis.

    Parameters:
    x (Union[int, float]): X-coordinate of the point.
    y (Union[int, float]): Y-coordinate of the point.

    Returns:
    Tuple[float, float]: Reflected point (-x, y).

    Examples:
    >>> reflect_across_y_axis(3, 4)
    (-3.0, 4.0)
    """
    vx = _validate_value(x, "x")
    vy = _validate_value(y, "y")
    return (0.0 if vx == 0.0 else -vx, vy)


def reflect_across_origin(x: Number, y: Number) -> Tuple[float, float]:
    """
    Reflect a 2D point (x, y) across the origin (0, 0).

    Parameters:
    x (Union[int, float]): X-coordinate of the point.
    y (Union[int, float]): Y-coordinate of the point.

    Returns:
    Tuple[float, float]: Reflected point (-x, -y).

    Examples:
    >>> reflect_across_origin(3, -4)
    (-3.0, 4.0)
    """
    vx = _validate_value(x, "x")
    vy = _validate_value(y, "y")
    return (0.0 if vx == 0.0 else -vx, 0.0 if vy == 0.0 else -vy)


def reflect_across_line(
    x: Number, y: Number, a: Number, b: Number, c: Number = 0.0
) -> Tuple[float, float]:
    """
    Reflect a 2D point (x, y) across the line ax + by + c = 0.

    Uses the closed-form reflection:
        x' = x - 2a(ax + by + c) / (a^2 + b^2)
        y' = y - 2b(ax + by + c) / (a^2 + b^2)

    Parameters:
    x, y (Union[int, float]): Coordinates of the point to reflect.
    a, b, c (Union[int, float]): Coefficients of line ax + by + c = 0.

    Returns:
    Tuple[float, float]: Reflected point (x', y').

    Examples:
    >>> reflect_across_line(2, 0, 1, -1, 0)
    (0.0, 2.0)
    """
    vx = _validate_value(x, "x")
    vy = _validate_value(y, "y")
    va = _validate_value(a, "a")
    vb = _validate_value(b, "b")
    vc = _validate_value(c, "c")

    denom = va * va + vb * vb
    if denom == 0.0:
        raise ValueError("Line coefficients a and b cannot both be zero.")

    factor = 2.0 * (va * vx + vb * vy + vc) / denom
    return (vx - va * factor, vy - vb * factor)


def reflect_points_across_line(
    points: Sequence[Point2D], a: Number, b: Number, c: Number = 0.0
) -> List[Tuple[float, float]]:
    """
    Reflect a sequence of 2D points across the line ax + by + c = 0.

    Precomputes 2 / (a^2 + b^2) once for the entire batch.

    Parameters:
    points (Sequence[Tuple[Number, Number]]): Sequence of (x, y) points.
    a, b, c (Union[int, float]): Coefficients of line ax + by + c = 0.

    Returns:
    List[Tuple[float, float]]: Reflected points.

    Examples:
    >>> reflect_points_across_line([(2, 0), (0, 3)], 1, -1, 0)
    [(0.0, 2.0), (3.0, 0.0)]
    """
    validated = validate_points_2d(points)
    va = _validate_value(a, "a")
    vb = _validate_value(b, "b")
    vc = _validate_value(c, "c")

    denom = va * va + vb * vb
    if denom == 0.0:
        raise ValueError("Line coefficients a and b cannot both be zero.")
    two_over_denom = 2.0 / denom

    result: List[Tuple[float, float]] = []
    for px, py in validated:
        factor = (va * px + vb * py + vc) * two_over_denom
        result.append((px - va * factor, py - vb * factor))
    return result
