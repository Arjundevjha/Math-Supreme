# 2D and 3D point translation transformations
"""Module for translating 2D and 3D points in analytic geometry."""

from typing import List, Sequence, Tuple, Union

from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
Point2D = Tuple[Number, Number]

MAX_COORD = 1e150
MAX_BATCH_SIZE = 100_000


def _validate_coord(value: object, name: str) -> float:
    """Validate a finite coordinate or offset bounded against overflow."""
    return float(
        validate_real_number(
            value, name=name, min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )


def translate_point_2d(
    x: Number, y: Number, dx: Number, dy: Number
) -> Tuple[float, float]:
    """
    Translate a 2D point (x, y) by displacement (dx, dy).

    Parameters:
    x (Union[int, float]): X-coordinate of the point.
    y (Union[int, float]): Y-coordinate of the point.
    dx (Union[int, float]): Horizontal displacement.
    dy (Union[int, float]): Vertical displacement.

    Returns:
    Tuple[float, float]: Translated point (x + dx, y + dy).

    Examples:
    >>> translate_point_2d(1, 2, 3, -1)
    (4.0, 1.0)
    """
    vx = _validate_coord(x, "x")
    vy = _validate_coord(y, "y")
    vdx = _validate_coord(dx, "dx")
    vdy = _validate_coord(dy, "dy")
    return (vx + vdx, vy + vdy)


def translate_point_3d(
    x: Number,
    y: Number,
    z: Number,
    dx: Number,
    dy: Number,
    dz: Number,
) -> Tuple[float, float, float]:
    """
    Translate a 3D point (x, y, z) by displacement (dx, dy, dz).

    Parameters:
    x, y, z (Union[int, float]): Coordinates of the 3D point.
    dx, dy, dz (Union[int, float]): Displacement along each axis.

    Returns:
    Tuple[float, float, float]: Translated 3D point (x + dx, y + dy, z + dz).

    Examples:
    >>> translate_point_3d(1, 2, 3, -1, 4, 2)
    (0.0, 6.0, 5.0)
    """
    # pylint: disable=too-many-arguments,too-many-positional-arguments
    vx = _validate_coord(x, "x")
    vy = _validate_coord(y, "y")
    vz = _validate_coord(z, "z")
    vdx = _validate_coord(dx, "dx")
    vdy = _validate_coord(dy, "dy")
    vdz = _validate_coord(dz, "dz")
    return (vx + vdx, vy + vdy, vz + vdz)


def validate_points_2d(points: Sequence[Point2D]) -> List[Tuple[float, float]]:
    """Validate a bounded list/tuple of finite 2D (x, y) points."""
    if not isinstance(points, (list, tuple)):
        raise TypeError("points must be a list or tuple of 2D points.")
    if len(points) > MAX_BATCH_SIZE:
        raise ValueError(
            f"points length exceeds maximum allowed limit of {MAX_BATCH_SIZE}."
        )
    validated: List[Tuple[float, float]] = []
    for idx, pt in enumerate(points):
        if not isinstance(pt, (list, tuple)) or len(pt) != 2:
            raise ValueError(f"points[{idx}] must be a 2-element (x, y) pair.")
        px = _validate_coord(pt[0], f"points[{idx}][0]")
        py = _validate_coord(pt[1], f"points[{idx}][1]")
        validated.append((px, py))
    return validated


def translate_points_2d(
    points: Sequence[Point2D], dx: Number, dy: Number
) -> List[Tuple[float, float]]:
    """
    Translate a sequence of 2D points by a shared displacement (dx, dy).

    Parameters:
    points (Sequence[Tuple[Number, Number]]): Sequence of (x, y) points.
    dx (Union[int, float]): Horizontal displacement.
    dy (Union[int, float]): Vertical displacement.

    Returns:
    List[Tuple[float, float]]: List of translated (x, y) points.

    Examples:
    >>> translate_points_2d([(0, 0), (2, 3)], 1, -2)
    [(1.0, -2.0), (3.0, 1.0)]
    """
    validated = validate_points_2d(points)
    vdx = _validate_coord(dx, "dx")
    vdy = _validate_coord(dy, "dy")
    return [(px + vdx, py + vdy) for px, py in validated]
