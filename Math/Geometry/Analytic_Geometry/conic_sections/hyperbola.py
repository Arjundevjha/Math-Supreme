# Analytic geometry operations for hyperbolas and general conic classification
"""Hyperbola properties, point membership, and general conic classifier."""

from typing import Dict

from Math.Geometry.Analytic_Geometry.conic_sections.circle import (
    Number,
    Point2D,
    central_conic_base,
    validate_coord,
    validate_orientation,
    validate_point_2d,
    validate_positive,
    validate_tolerance,
)
from Math.Numerical_Methods.Functions.nth_root.nth_root import nth_root


def hyperbola_properties(
    center: Point2D,
    semi_transverse: Number,
    semi_conjugate: Number,
    *,
    orientation: str = "horizontal",
) -> Dict[str, object]:
    """
    Compute geometric properties of an axis-aligned hyperbola.

    Parameters:
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    semi_transverse (Union[int, float]): Semi-transverse axis a > 0.
    semi_conjugate (Union[int, float]): Semi-conjugate axis b > 0.
    orientation (str): 'horizontal' ((x-h)^2/a^2 - (y-k)^2/b^2 = 1) or
        'vertical' ((y-k)^2/a^2 - (x-h)^2/b^2 = 1).

    Returns:
    Dict[str, object]: Dictionary with center, semi_transverse,
        semi_conjugate, orientation, focal_distance, eccentricity, foci,
        vertices, latus_rectum, and asymptote_slopes.

    Examples:
    >>> info = hyperbola_properties((0, 0), 3, 4)
    >>> (info["focal_distance"], round(info["eccentricity"], 6))
    (5.0, 1.666667)
    >>> info["foci"]
    ((-5.0, 0.0), (5.0, 0.0))
    """
    center_pt = validate_point_2d(center, "center")
    a = validate_positive(semi_transverse, "semi_transverse")
    b = validate_positive(semi_conjugate, "semi_conjugate")
    orient = validate_orientation(orientation)

    c = float(nth_root(a * a + b * b, 2))
    slope = (b / a) if orient == "horizontal" else (a / b)

    result = central_conic_base(center_pt, a, c, orient)
    result.update(
        {
            "semi_transverse": a,
            "semi_conjugate": b,
            "latus_rectum": (2.0 * b * b) / a,
            "asymptote_slopes": (slope, -slope),
        }
    )
    return result


def point_on_hyperbola(
    point: Point2D,
    center: Point2D,
    axes: Point2D,
    *,
    orientation: str = "horizontal",
    tol: Number = 1e-9,
) -> bool:
    """
    Check whether a 2D point lies on an axis-aligned hyperbola.

    Parameters:
    point (Tuple[Union[int, float], Union[int, float]]): Query point (x, y).
    center (Tuple[Union[int, float], Union[int, float]]): Center (h, k).
    axes (Tuple[Union[int, float], Union[int, float]]): (semi_transverse,
        semi_conjugate) with both > 0.
    orientation (str): 'horizontal' or 'vertical'.
    tol (Union[int, float]): Tolerance for equation residual (default 1e-9).

    Returns:
    bool: True if the point satisfies the hyperbola equation within tol.

    Examples:
    >>> point_on_hyperbola((3, 0), (0, 0), (3, 4))
    True
    >>> point_on_hyperbola((0, 0), (0, 0), (3, 4))
    False
    """
    if not isinstance(axes, (list, tuple)) or len(axes) != 2:
        raise ValueError(
            "axes must be a 2-element (semi_transverse, semi_conjugate)."
        )
    pt = validate_point_2d(point, "point")
    ctr = validate_point_2d(center, "center")
    a = validate_positive(axes[0], "semi_transverse")
    b = validate_positive(axes[1], "semi_conjugate")
    orient = validate_orientation(orientation)
    eps = validate_tolerance(tol)

    if orient == "horizontal":
        u = (pt[0] - ctr[0]) / a
        v = (pt[1] - ctr[1]) / b
    else:
        u = (pt[1] - ctr[1]) / a
        v = (pt[0] - ctr[0]) / b

    return abs((u * u - v * v) - 1.0) <= eps


def classify_conic(
    a_coeff: Number, b_coeff: Number, c_coeff: Number, *, tol: Number = 1e-12
) -> str:
    """
    Classify the non-degenerate conic A*x^2 + B*x*y + C*y^2 + D*x + E*y + F = 0
    using the discriminant delta = B^2 - 4*A*C.

    Parameters:
    a_coeff (Union[int, float]): Coefficient A of x^2.
    b_coeff (Union[int, float]): Coefficient B of x*y.
    c_coeff (Union[int, float]): Coefficient C of y^2.
    tol (Union[int, float]): Tolerance for zero checks (default 1e-12).

    Returns:
    str: One of 'circle', 'ellipse', 'parabola', or 'hyperbola'.

    Examples:
    >>> classify_conic(1, 0, 1)
    'circle'
    >>> classify_conic(1, 0, 4)
    'ellipse'
    >>> classify_conic(1, 2, 1)
    'parabola'
    >>> classify_conic(1, 0, -1)
    'hyperbola'
    """
    a = validate_coord(a_coeff, "a_coeff")
    b = validate_coord(b_coeff, "b_coeff")
    c = validate_coord(c_coeff, "c_coeff")
    eps = validate_tolerance(tol)

    if abs(a) <= eps and abs(b) <= eps and abs(c) <= eps:
        raise ValueError(
            "At least one quadratic coefficient (A, B, C) must be non-zero."
        )

    discriminant = b * b - 4.0 * a * c
    if abs(discriminant) <= eps:
        return "parabola"
    if discriminant > 0.0:
        return "hyperbola"
    if abs(b) <= eps and abs(a - c) <= eps:
        return "circle"
    return "ellipse"
