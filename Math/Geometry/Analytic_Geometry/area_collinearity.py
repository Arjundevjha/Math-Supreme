# Analytic geometry area and collinearity checks in 2D and 3D
"""Area computation (triangles, polygons) and 2D/3D collinearity checks."""

from typing import List, Sequence, Tuple, Union

from Math.Linear_Algebra.Vectors.cross_product import cross_product
from Math.Linear_Algebra.Vectors.magnitude import vector_magnitude
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
Point2D = Sequence[Number]
Point3D = Sequence[Number]

MAX_COORD = 1e100
MAX_POINTS = 100_000


def _validate_coord(value: object, name: str) -> float:
    """Validate a finite real coordinate within [-MAX_COORD, MAX_COORD]."""
    return float(
        validate_real_number(
            value, name=name, min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )


def _validate_point_2d(point: object, name: str) -> Tuple[float, float]:
    """Validate a 2D point as a 2-element (x, y) list or tuple."""
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError(f"{name} must be a 2-element (x, y) sequence.")
    return (
        _validate_coord(point[0], f"{name}[0]"),
        _validate_coord(point[1], f"{name}[1]"),
    )


def _validate_point_3d(point: object, name: str) -> Tuple[float, float, float]:
    """Validate a 3D point as a 3-element (x, y, z) list or tuple."""
    if not isinstance(point, (list, tuple)) or len(point) != 3:
        raise ValueError(f"{name} must be a 3-element (x, y, z) sequence.")
    return (
        _validate_coord(point[0], f"{name}[0]"),
        _validate_coord(point[1], f"{name}[1]"),
        _validate_coord(point[2], f"{name}[2]"),
    )


def _validate_tolerance(tol: object) -> float:
    """Validate a non-negative finite tolerance in [0.0, 1.0]."""
    return float(
        validate_real_number(tol, name="tol", min_value=0.0, max_value=1.0)
    )


def triangle_area_2d(p1: Point2D, p2: Point2D, p3: Point2D) -> float:
    """
    Calculate the area of a triangle in 2D using the determinant formula.

    Parameters:
    p1 (Point2D): First vertex (x1, y1).
    p2 (Point2D): Second vertex (x2, y2).
    p3 (Point2D): Third vertex (x3, y3).

    Returns:
    float: Non-negative area of the triangle (0.0 if points are collinear).

    Examples:
    >>> triangle_area_2d((0, 0), (4, 0), (0, 3))
    6.0
    >>> triangle_area_2d((0, 0), (1, 1), (2, 2))
    0.0
    """
    x1, y1 = _validate_point_2d(p1, "p1")
    x2, y2 = _validate_point_2d(p2, "p2")
    x3, y3 = _validate_point_2d(p3, "p3")
    cross = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
    return 0.5 * abs(cross)


def polygon_area_2d(vertices: Sequence[Point2D]) -> float:
    """
    Calculate the area of a simple 2D polygon using the shoelace formula.

    Vertices must be ordered consecutively (clockwise or counter-clockwise).

    Parameters:
    vertices (Sequence[Point2D]): At least 3 ordered 2D vertices.

    Returns:
    float: Non-negative area of the polygon.

    Examples:
    >>> polygon_area_2d([(0, 0), (4, 0), (4, 3), (0, 3)])
    12.0
    """
    if not isinstance(vertices, (list, tuple)):
        raise TypeError("vertices must be a list or tuple of 2D points.")
    count = len(vertices)
    if count < 3:
        raise ValueError("vertices must contain at least 3 points.")
    if count > MAX_POINTS:
        raise ValueError(
            f"vertices count exceeds maximum allowed limit of {MAX_POINTS}."
        )

    pts: List[Tuple[float, float]] = [
        _validate_point_2d(pt, f"vertices[{idx}]")
        for idx, pt in enumerate(vertices)
    ]

    acc = 0.0
    for idx in range(count):
        x1, y1 = pts[idx]
        x2, y2 = pts[(idx + 1) % count]
        acc += x1 * y2 - x2 * y1
    return 0.5 * abs(acc)


def are_points_collinear_2d(
    points: Sequence[Point2D], tol: Number = 1e-9
) -> bool:
    """
    Determine whether three or more 2D points lie on the same straight line.

    Parameters:
    points (Sequence[Point2D]): Sequence of at least 3 2D points.
    tol (Number): Non-negative tolerance on perpendicular cross-product
        magnitude (default: 1e-9).

    Returns:
    bool: True if all points are collinear within ``tol``, False otherwise.

    Examples:
    >>> are_points_collinear_2d([(0, 0), (1, 2), (2, 4), (-1, -2)])
    True
    >>> are_points_collinear_2d([(0, 0), (1, 0), (0, 1)])
    False
    """
    if not isinstance(points, (list, tuple)):
        raise TypeError("points must be a list or tuple of 2D points.")
    if len(points) < 3:
        raise ValueError("points must contain at least 3 points.")
    if len(points) > MAX_POINTS:
        raise ValueError(
            f"points count exceeds maximum allowed limit of {MAX_POINTS}."
        )
    eps = _validate_tolerance(tol)

    pts: List[Tuple[float, float]] = [
        _validate_point_2d(pt, f"points[{idx}]")
        for idx, pt in enumerate(points)
    ]

    x0, y0 = pts[0]
    # Find the point farthest from pts[0] to form a stable direction vector.
    dx = 0.0
    dy = 0.0
    max_dist_sq = 0.0
    for px, py in pts[1:]:
        cand_dx = px - x0
        cand_dy = py - y0
        dist_sq = cand_dx * cand_dx + cand_dy * cand_dy
        if dist_sq > max_dist_sq:
            max_dist_sq = dist_sq
            dx = cand_dx
            dy = cand_dy

    if max_dist_sq == 0.0:
        return True

    for px, py in pts[1:]:
        cross = dx * (py - y0) - dy * (px - x0)
        if abs(cross) > eps:
            return False
    return True


def triangle_area_3d(p1: Point3D, p2: Point3D, p3: Point3D) -> float:
    """
    Calculate the area of a triangle in 3D using the vector cross product.

    Parameters:
    p1 (Point3D): First vertex (x1, y1, z1).
    p2 (Point3D): Second vertex (x2, y2, z2).
    p3 (Point3D): Third vertex (x3, y3, z3).

    Returns:
    float: Non-negative area of the 3D triangle.

    Examples:
    >>> triangle_area_3d((0, 0, 0), (3, 0, 0), (0, 4, 0))
    6.0
    """
    x1, y1, z1 = _validate_point_3d(p1, "p1")
    x2, y2, z2 = _validate_point_3d(p2, "p2")
    x3, y3, z3 = _validate_point_3d(p3, "p3")

    u = [x2 - x1, y2 - y1, z2 - z1]
    v = [x3 - x1, y3 - y1, z3 - z1]
    return 0.5 * vector_magnitude(cross_product(u, v))


def are_points_collinear_3d(
    points: Sequence[Point3D], tol: Number = 1e-9
) -> bool:
    """
    Determine whether three or more 3D points lie on the same straight line.

    Parameters:
    points (Sequence[Point3D]): Sequence of at least 3 3D points.
    tol (Number): Non-negative tolerance on cross-product magnitude
        (default: 1e-9).

    Returns:
    bool: True if all points are collinear within ``tol``, False otherwise.

    Examples:
    >>> are_points_collinear_3d([(0, 0, 0), (1, 2, 3), (2, 4, 6)])
    True
    >>> are_points_collinear_3d([(0, 0, 0), (1, 0, 0), (0, 0, 1)])
    False
    """
    if not isinstance(points, (list, tuple)):
        raise TypeError("points must be a list or tuple of 3D points.")
    if len(points) < 3:
        raise ValueError("points must contain at least 3 points.")
    if len(points) > MAX_POINTS:
        raise ValueError(
            f"points count exceeds maximum allowed limit of {MAX_POINTS}."
        )
    eps = _validate_tolerance(tol)

    pts: List[Tuple[float, float, float]] = [
        _validate_point_3d(pt, f"points[{idx}]")
        for idx, pt in enumerate(points)
    ]

    x0, y0, z0 = pts[0]
    ref_vec = [0.0, 0.0, 0.0]
    max_dist_sq = 0.0
    for px, py, pz in pts[1:]:
        cand = [px - x0, py - y0, pz - z0]
        dist_sq = cand[0] * cand[0] + cand[1] * cand[1] + cand[2] * cand[2]
        if dist_sq > max_dist_sq:
            max_dist_sq = dist_sq
            ref_vec = cand

    if max_dist_sq == 0.0:
        return True

    for px, py, pz in pts[1:]:
        vec = [px - x0, py - y0, pz - z0]
        if vector_magnitude(cross_product(ref_vec, vec)) > eps:
            return False
    return True


__all__ = [
    "are_points_collinear_2d",
    "are_points_collinear_3d",
    "polygon_area_2d",
    "triangle_area_2d",
    "triangle_area_3d",
]
