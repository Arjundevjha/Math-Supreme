# Analytic geometry operations for circles
"""Circle equations, conversions, circumcircle, position, and tangents."""

from typing import Dict, Tuple, Union

from Math.Geometry.Euclidean_Geometry.Perimeter_and_Surface_Area import (
    circumference_of_circle,
)
from Math.Numerical_Methods.Functions.nth_root.nth_root import nth_root
from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]
Point2D = Tuple[Number, Number]
MAX_COORD = 1e100


def validate_coord(value: object, name: str) -> float:
    """Validate a finite coordinate or coefficient within [-MAX_COORD, MAX_COORD]."""
    return float(
        validate_real_number(
            value, name=name, min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )


def validate_positive(value: object, name: str) -> float:
    """Validate a strictly positive finite real number <= MAX_COORD."""
    val = validate_coord(value, name)
    if val <= 0.0:
        raise ValueError(f"{name} must be strictly positive.")
    return val


def validate_point_2d(point: object, name: str = "point") -> Tuple[float, float]:
    """Validate a 2D point (x, y) as a 2-element list or tuple."""
    if not isinstance(point, (list, tuple)) or len(point) != 2:
        raise ValueError(f"{name} must be a 2-element (x, y) sequence.")
    return (
        validate_coord(point[0], f"{name}[0]"),
        validate_coord(point[1], f"{name}[1]"),
    )


def validate_orientation(orientation: object) -> str:
    """Validate conic orientation as 'horizontal' or 'vertical'."""
    if not isinstance(orientation, str) or orientation not in (
        "horizontal",
        "vertical",
    ):
        raise ValueError("orientation must be 'horizontal' or 'vertical'.")
    return orientation


def validate_tolerance(tol: object) -> float:
    """Validate a non-negative finite tolerance value."""
    return float(
        validate_real_number(tol, name="tol", min_value=0.0, max_value=1.0)
    )


def axis_aligned_pair(
    center: Tuple[float, float], offset: float, orientation: str
) -> Tuple[Tuple[float, float], Tuple[float, float]]:
    """Return symmetric axis-aligned points around center at +/- offset."""
    h, k = center
    if orientation == "horizontal":
        return ((h - offset, k), (h + offset, k))
    return ((h, k - offset), (h, k + offset))


def central_conic_base(
    center: Tuple[float, float],
    primary_axis: float,
    focal_distance: float,
    orientation: str,
) -> Dict[str, object]:
    """Build shared geometric fields for central conics (ellipse/hyperbola)."""
    return {
        "center": center,
        "orientation": orientation,
        "focal_distance": focal_distance,
        "eccentricity": focal_distance / primary_axis,
        "foci": axis_aligned_pair(center, focal_distance, orientation),
        "vertices": axis_aligned_pair(center, primary_axis, orientation),
    }


def circle_from_center_radius(
    center: Point2D, radius: Number
) -> Dict[str, object]:
    """
    Compute geometric properties and equation coefficients of a circle.

    Parameters:
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    radius (Union[int, float]): Strictly positive radius r.

    Returns:
    Dict[str, object]: Dictionary containing center, radius, diameter, area,
        circumference, and general_coefficients (D, E, F) for
        x^2 + y^2 + D*x + E*y + F = 0.

    Examples:
    >>> info = circle_from_center_radius((1, -2), 3)
    >>> info["general_coefficients"]
    (-2.0, 4.0, -4.0)
    >>> info["diameter"]
    6.0
    """
    h, k = validate_point_2d(center, "center")
    r = validate_positive(radius, "radius")
    d_coeff = -2.0 * h
    e_coeff = -2.0 * k
    f_coeff = h * h + k * k - r * r
    return {
        "center": (h, k),
        "radius": r,
        "diameter": 2.0 * r,
        "area": PI * r * r,
        "circumference": circumference_of_circle(r),
        "general_coefficients": (d_coeff, e_coeff, f_coeff),
    }


def circle_from_general_form(
    d_coeff: Number, e_coeff: Number, f_coeff: Number
) -> Tuple[Tuple[float, float], float]:
    """
    Extract center (h, k) and radius r from x^2 + y^2 + D*x + E*y + F = 0.

    Parameters:
    d_coeff (Union[int, float]): Coefficient D of x.
    e_coeff (Union[int, float]): Coefficient E of y.
    f_coeff (Union[int, float]): Constant term F.

    Returns:
    Tuple[Tuple[float, float], float]: ((h, k), r).

    Examples:
    >>> circle_from_general_form(-2, 4, -4)
    ((1.0, -2.0), 3.0)
    """
    d_val = validate_coord(d_coeff, "d_coeff")
    e_val = validate_coord(e_coeff, "e_coeff")
    f_val = validate_coord(f_coeff, "f_coeff")

    h = -0.5 * d_val
    k = -0.5 * e_val
    r_squared = h * h + k * k - f_val
    if r_squared <= 0.0:
        raise ValueError(
            "General form does not define a real circle with positive radius."
        )
    return ((h, k), float(nth_root(r_squared, 2)))


def point_position_relative_to_circle(
    point: Point2D,
    center: Point2D,
    radius: Number,
    *,
    tol: Number = 1e-9,
) -> str:
    """
    Classify whether a 2D point lies 'inside', 'on', or 'outside' a circle.

    Parameters:
    point (Tuple[Union[int, float], Union[int, float]]): Query point (x, y).
    center (Tuple[Union[int, float], Union[int, float]]): Circle center (h, k).
    radius (Union[int, float]): Circle radius r > 0.
    tol (Union[int, float]): Non-negative boundary tolerance (default 1e-9).

    Returns:
    str: One of 'inside', 'on', or 'outside'.

    Examples:
    >>> point_position_relative_to_circle((3, 4), (0, 0), 5)
    'on'
    >>> point_position_relative_to_circle((1, 1), (0, 0), 5)
    'inside'
    """
    px, py = validate_point_2d(point, "point")
    h, k = validate_point_2d(center, "center")
    r = validate_positive(radius, "radius")
    eps = validate_tolerance(tol)

    dx = px - h
    dy = py - k
    diff = (dx * dx + dy * dy) - (r * r)
    scale = max(1.0, r * r)
    if abs(diff) <= eps * scale:
        return "on"
    return "inside" if diff < 0.0 else "outside"


def circle_from_three_points(
    p1: Point2D, p2: Point2D, p3: Point2D
) -> Tuple[Tuple[float, float], float]:
    """
    Find the unique circumcircle ((h, k), r) passing through three 2D points.

    Parameters:
    p1, p2, p3 (Tuple[Union[int, float], Union[int, float]]): Three non-
        collinear 2D points.

    Returns:
    Tuple[Tuple[float, float], float]: ((h, k), r).

    Examples:
    >>> center, radius = circle_from_three_points((1, 0), (0, 1), (-1, 0))
    >>> (round(center[0], 6), round(center[1], 6), round(radius, 6))
    (0.0, 0.0, 1.0)
    """
    a_pt = validate_point_2d(p1, "p1")
    b_pt = validate_point_2d(p2, "p2")
    c_pt = validate_point_2d(p3, "p3")

    dy_bc = b_pt[1] - c_pt[1]
    dy_ca = c_pt[1] - a_pt[1]
    dy_ab = a_pt[1] - b_pt[1]
    denom = 2.0 * (a_pt[0] * dy_bc + b_pt[0] * dy_ca + c_pt[0] * dy_ab)
    if abs(denom) <= 1e-12:
        raise ValueError("Points are collinear; no unique circle exists.")

    sq = (
        a_pt[0] * a_pt[0] + a_pt[1] * a_pt[1],
        b_pt[0] * b_pt[0] + b_pt[1] * b_pt[1],
        c_pt[0] * c_pt[0] + c_pt[1] * c_pt[1],
    )

    ux = (sq[0] * dy_bc + sq[1] * dy_ca + sq[2] * dy_ab) / denom
    uy = (
        sq[0] * (c_pt[0] - b_pt[0])
        + sq[1] * (a_pt[0] - c_pt[0])
        + sq[2] * (b_pt[0] - a_pt[0])
    ) / denom
    radius = float(
        nth_root((a_pt[0] - ux) ** 2 + (a_pt[1] - uy) ** 2, 2)
    )
    return ((ux, uy), radius)


def tangent_line_at_point(
    point: Point2D,
    center: Point2D,
    radius: Number,
    *,
    tol: Number = 1e-9,
) -> Tuple[float, float, float]:
    """
    Return coefficients (A, B, C) of the tangent line A*x + B*y + C = 0
    to a circle at a point on its circumference.

    Parameters:
    point (Tuple[Union[int, float], Union[int, float]]): Point (x0, y0) on
        the circle.
    center (Tuple[Union[int, float], Union[int, float]]): Circle center (h, k).
    radius (Union[int, float]): Circle radius r > 0.
    tol (Union[int, float]): Tolerance for verifying point lies on the circle.

    Returns:
    Tuple[float, float, float]: Line coefficients (A, B, C).

    Examples:
    >>> tangent_line_at_point((3, 4), (0, 0), 5)
    (3.0, 4.0, -25.0)
    """
    if point_position_relative_to_circle(point, center, radius, tol=tol) != "on":
        raise ValueError("Point does not lie on the circle within tolerance.")
    x0, y0 = validate_point_2d(point, "point")
    h, k = validate_point_2d(center, "center")
    a_coeff = x0 - h
    b_coeff = y0 - k
    c_coeff = -(a_coeff * x0 + b_coeff * y0)
    return (a_coeff, b_coeff, c_coeff)
