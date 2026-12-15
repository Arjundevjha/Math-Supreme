# 2D point and batch rotation transformations using internal trigonometry
"""Module for rotating 2D points and constructing 2D rotation matrices."""

from typing import List, Sequence, Tuple

from Math.Geometry.Analytic_Geometry.transformations.translate import (
    MAX_COORD,
    Number,
    Point2D,
    validate_points_2d,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import PI, validate_real_number

DEG_TO_RAD = PI / 180.0


def _validate_angle_radians(angle: Number, degrees: bool) -> float:
    """Validate angle and convert to radians if specified in degrees."""
    if not isinstance(degrees, bool):
        raise TypeError("degrees must be a boolean.")
    valid_angle = float(
        validate_real_number(
            angle, name="angle", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    return valid_angle * DEG_TO_RAD if degrees else valid_angle


def _validate_origin(origin: object) -> Tuple[float, float]:
    """Validate a 2D pivot origin (ox, oy)."""
    if not isinstance(origin, (list, tuple)) or len(origin) != 2:
        raise ValueError("origin must be a 2-element (ox, oy) pair.")
    ox = float(
        validate_real_number(
            origin[0], name="origin[0]", min_value=-MAX_COORD,
            max_value=MAX_COORD
        )
    )
    oy = float(
        validate_real_number(
            origin[1], name="origin[1]", min_value=-MAX_COORD,
            max_value=MAX_COORD
        )
    )
    return (ox, oy)


def rotation_matrix_2d(
    angle: Number, *, degrees: bool = False
) -> List[List[float]]:
    """
    Return the 2x2 counterclockwise rotation matrix for the given angle.

    Parameters:
    angle (Union[int, float]): Rotation angle (radians by default).
    degrees (bool): If True, interpret angle in degrees.

    Returns:
    List[List[float]]: 2x2 rotation matrix [[cos, -sin], [sin, cos]].

    Examples:
    >>> mat = rotation_matrix_2d(90, degrees=True)
    >>> [[round(v, 6) for v in row] for row in mat]
    [[0.0, -1.0], [1.0, 0.0]]
    """
    radians = _validate_angle_radians(angle, degrees)
    cos_a = cosine(radians)
    sin_a = sine(radians)
    return [[cos_a, -sin_a], [sin_a, cos_a]]


def rotate_point_2d(
    x: Number,
    y: Number,
    angle: Number,
    origin: Point2D = (0.0, 0.0),
    *,
    degrees: bool = False,
) -> Tuple[float, float]:
    """
    Rotate a 2D point (x, y) counterclockwise about a pivot origin.

    Parameters:
    x, y (Union[int, float]): Coordinates of the point to rotate.
    angle (Union[int, float]): Counterclockwise rotation angle.
    origin (Tuple[Number, Number]): Pivot point (ox, oy). Defaults to (0, 0).
    degrees (bool): If True, interpret angle in degrees.

    Returns:
    Tuple[float, float]: Rotated point (x', y').

    Examples:
    >>> tuple(round(v, 6) for v in rotate_point_2d(1, 0, 90, degrees=True))
    (0.0, 1.0)
    """
    vx = float(
        validate_real_number(
            x, name="x", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    vy = float(
        validate_real_number(
            y, name="y", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    ox, oy = _validate_origin(origin)
    radians = _validate_angle_radians(angle, degrees)

    cos_a = cosine(radians)
    sin_a = sine(radians)
    dx = vx - ox
    dy = vy - oy
    return (ox + dx * cos_a - dy * sin_a, oy + dx * sin_a + dy * cos_a)


def rotate_points_2d(
    points: Sequence[Point2D],
    angle: Number,
    origin: Point2D = (0.0, 0.0),
    *,
    degrees: bool = False,
) -> List[Tuple[float, float]]:
    """
    Rotate a batch of 2D points counterclockwise about a pivot origin.

    Precomputes cosine(angle) and sine(angle) once outside the loop so
    transforming N points avoids redundant Taylor series evaluations.

    Parameters:
    points (Sequence[Tuple[Number, Number]]): Sequence of (x, y) points.
    angle (Union[int, float]): Counterclockwise rotation angle.
    origin (Tuple[Number, Number]): Pivot point (ox, oy). Defaults to (0, 0).
    degrees (bool): If True, interpret angle in degrees.

    Returns:
    List[Tuple[float, float]]: List of rotated (x', y') points.

    Examples:
    >>> pts = rotate_points_2d([(1, 0), (0, 1)], 90, degrees=True)
    >>> [(round(x, 6), round(y, 6)) for x, y in pts]
    [(0.0, 1.0), (-1.0, 0.0)]
    """
    validated = validate_points_2d(points)
    ox, oy = _validate_origin(origin)
    radians = _validate_angle_radians(angle, degrees)

    # Hoist trig evaluations once for the whole batch.
    cos_a = cosine(radians)
    sin_a = sine(radians)

    return [
        (
            ox + (px - ox) * cos_a - (py - oy) * sin_a,
            oy + (px - ox) * sin_a + (py - oy) * cos_a,
        )
        for px, py in validated
    ]
