# Analytic geometry operations for ellipses
"""Ellipse properties, point classification, and parametric evaluation."""

from typing import Dict, Tuple

from Math.Geometry.Analytic_Geometry.conic_sections.circle import (
    Number,
    Point2D,
    axis_aligned_pair,
    central_conic_base,
    validate_coord,
    validate_orientation,
    validate_point_2d,
    validate_positive,
    validate_tolerance,
)
from Math.Geometry.Euclidean_Geometry.Perimeter_and_Surface_Area import (
    perimeter_of_ellipse_ramanujan,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.Numerical_Methods.Functions.nth_root.nth_root import nth_root
from Math.utils.math_utils import PI


def _validate_ellipse_axes(
    semi_major: Number, semi_minor: Number
) -> Tuple[float, float]:
    """Validate semi-major axis a >= semi-minor axis b > 0."""
    a = validate_positive(semi_major, "semi_major")
    b = validate_positive(semi_minor, "semi_minor")
    if b > a:
        raise ValueError(
            "semi_major must be greater than or equal to semi_minor."
        )
    return (a, b)


def ellipse_properties(
    center: Point2D,
    semi_major: Number,
    semi_minor: Number,
    *,
    orientation: str = "horizontal",
) -> Dict[str, object]:
    """
    Compute geometric properties of an axis-aligned ellipse.

    Parameters:
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    semi_major (Union[int, float]): Semi-major axis length a > 0.
    semi_minor (Union[int, float]): Semi-minor axis length 0 < b <= a.
    orientation (str): 'horizontal' (major axis along x) or 'vertical'
        (major axis along y).

    Returns:
    Dict[str, object]: Dictionary with center, semi_major, semi_minor,
        orientation, focal_distance, eccentricity, foci, vertices,
        co_vertices, latus_rectum, area, and perimeter_approx.

    Examples:
    >>> info = ellipse_properties((0, 0), 5, 3)
    >>> (info["focal_distance"], info["eccentricity"], info["latus_rectum"])
    (4.0, 0.8, 3.6)
    """
    center_pt = validate_point_2d(center, "center")
    a, b = _validate_ellipse_axes(semi_major, semi_minor)
    orient = validate_orientation(orientation)
    perp_orient = "vertical" if orient == "horizontal" else "horizontal"

    c_sq = a * a - b * b
    c = 0.0 if c_sq == 0.0 else float(nth_root(c_sq, 2))

    result = central_conic_base(center_pt, a, c, orient)
    result.update(
        {
            "semi_major": a,
            "semi_minor": b,
            "co_vertices": axis_aligned_pair(center_pt, b, perp_orient),
            "latus_rectum": (2.0 * b * b) / a,
            "area": PI * a * b,
            "perimeter_approx": perimeter_of_ellipse_ramanujan(a, b),
        }
    )
    return result


def point_position_relative_to_ellipse(
    point: Point2D,
    center: Point2D,
    axes: Point2D,
    *,
    orientation: str = "horizontal",
    tol: Number = 1e-9,
) -> str:
    """
    Classify whether a 2D point lies 'inside', 'on', or 'outside' an ellipse.

    Parameters:
    point (Tuple[Union[int, float], Union[int, float]]): Query point (x, y).
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    axes (Tuple[Union[int, float], Union[int, float]]): (semi_major,
        semi_minor) with 0 < semi_minor <= semi_major.
    orientation (str): 'horizontal' or 'vertical'.
    tol (Union[int, float]): Boundary tolerance (default 1e-9).

    Returns:
    str: One of 'inside', 'on', or 'outside'.

    Examples:
    >>> point_position_relative_to_ellipse((5, 0), (0, 0), (5, 3))
    'on'
    >>> point_position_relative_to_ellipse((1, 1), (0, 0), (5, 3))
    'inside'
    """
    if not isinstance(axes, (list, tuple)) or len(axes) != 2:
        raise ValueError("axes must be a 2-element (semi_major, semi_minor).")
    pt = validate_point_2d(point, "point")
    ctr = validate_point_2d(center, "center")
    a, b = _validate_ellipse_axes(axes[0], axes[1])
    rx, ry = (a, b) if validate_orientation(orientation) == "horizontal" else (b, a)
    nx = (pt[0] - ctr[0]) / rx
    ny = (pt[1] - ctr[1]) / ry
    value = nx * nx + ny * ny - 1.0
    if abs(value) <= validate_tolerance(tol):
        return "on"
    return "inside" if value < 0.0 else "outside"


def ellipse_point_at_angle(
    center: Point2D,
    semi_major: Number,
    semi_minor: Number,
    theta: Number,
    *,
    orientation: str = "horizontal",
) -> Tuple[float, float]:
    """
    Evaluate the parametric point on an ellipse at angle theta (radians).

    Parameters:
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    semi_major (Union[int, float]): Semi-major axis a > 0.
    semi_minor (Union[int, float]): Semi-minor axis 0 < b <= a.
    theta (Union[int, float]): Parametric angle in radians.
    orientation (str): 'horizontal' or 'vertical'.

    Returns:
    Tuple[float, float]: Point (x, y) on the ellipse.

    Examples:
    >>> x, y = ellipse_point_at_angle((1, 2), 5, 3, 0)
    >>> (round(x, 6), round(y, 6))
    (6.0, 2.0)
    """
    h, k = validate_point_2d(center, "center")
    a, b = _validate_ellipse_axes(semi_major, semi_minor)
    angle = validate_coord(theta, "theta")
    orient = validate_orientation(orientation)

    rx, ry = (a, b) if orient == "horizontal" else (b, a)
    return (h + rx * cosine(angle), k + ry * sine(angle))
