# Analytic geometry operations for parabolas
"""Parabola properties from vertex/focus or standard quadratic form."""

from typing import Dict, Tuple

from Math.Geometry.Analytic_Geometry.conic_sections.circle import (
    Number,
    Point2D,
    validate_coord,
    validate_point_2d,
)


def parabola_from_vertex_focus(
    vertex: Point2D, focus: Point2D
) -> Dict[str, object]:
    """
    Compute axis-aligned parabola properties from its vertex and focus.

    Parameters:
    vertex (Tuple[Union[int, float], Union[int, float]]): Vertex (h, k).
    focus (Tuple[Union[int, float], Union[int, float]]): Focus (fx, fy),
        aligned horizontally or vertically with the vertex.

    Returns:
    Dict[str, object]: Dictionary with orientation ('vertical' or
        'horizontal'), opens ('up', 'down', 'right', or 'left'), vertex,
        focus, p (signed focal distance), directrix (axis, value),
        axis_of_symmetry (axis, value), and latus_rectum_length (4*|p|).

    Examples:
    >>> info = parabola_from_vertex_focus((0, 0), (0, 2))
    >>> info["orientation"], info["opens"], info["latus_rectum_length"]
    ('vertical', 'up', 8.0)
    >>> info["directrix"]
    ('y', -2.0)
    """
    h, k = validate_point_2d(vertex, "vertex")
    fx, fy = validate_point_2d(focus, "focus")

    if h == fx and k == fy:
        raise ValueError("vertex and focus must be distinct points.")
    if h != fx and k != fy:
        raise ValueError(
            "vertex and focus must share x or y for an axis-aligned parabola."
        )

    if h == fx:
        p = fy - k
        return {
            "orientation": "vertical",
            "opens": "up" if p > 0.0 else "down",
            "vertex": (h, k),
            "focus": (fx, fy),
            "p": p,
            "directrix": ("y", k - p),
            "axis_of_symmetry": ("x", h),
            "latus_rectum_length": 4.0 * abs(p),
        }

    p = fx - h
    return {
        "orientation": "horizontal",
        "opens": "right" if p > 0.0 else "left",
        "vertex": (h, k),
        "focus": (fx, fy),
        "p": p,
        "directrix": ("x", h - p),
        "axis_of_symmetry": ("y", k),
        "latus_rectum_length": 4.0 * abs(p),
    }


def parabola_from_standard_quadratic(
    a: Number, b: Number, c: Number
) -> Dict[str, object]:
    """
    Compute properties of the vertical parabola y = a*x^2 + b*x + c (a != 0).

    Parameters:
    a (Union[int, float]): Leading quadratic coefficient (non-zero).
    b (Union[int, float]): Linear coefficient.
    c (Union[int, float]): Constant term.

    Returns:
    Dict[str, object]: Dictionary with vertex, focus, p, directrix_y,
        axis_of_symmetry_x, latus_rectum_length, and opens ('up'/'down').

    Examples:
    >>> info = parabola_from_standard_quadratic(1, -4, 3)
    >>> info["vertex"]
    (2.0, -1.0)
    >>> info["opens"]
    'up'
    """
    a_val = validate_coord(a, "a")
    if a_val == 0.0:
        raise ValueError("Coefficient a cannot be zero for a parabola.")
    b_val = validate_coord(b, "b")
    c_val = validate_coord(c, "c")

    h = -b_val / (2.0 * a_val)
    k = (a_val * h + b_val) * h + c_val
    p = 1.0 / (4.0 * a_val)
    return {
        "vertex": (h, k),
        "focus": (h, k + p),
        "p": p,
        "directrix_y": k - p,
        "axis_of_symmetry_x": h,
        "latus_rectum_length": abs(1.0 / a_val),
        "opens": "up" if a_val > 0.0 else "down",
    }


def evaluate_parabola(x: Number, a: Number, b: Number, c: Number) -> float:
    """
    Evaluate y = a*x^2 + b*x + c using Horner's form.

    Parameters:
    x (Union[int, float]): Input x coordinate.
    a (Union[int, float]): Quadratic coefficient (non-zero).
    b (Union[int, float]): Linear coefficient.
    c (Union[int, float]): Constant term.

    Returns:
    float: Evaluated y value.

    Examples:
    >>> evaluate_parabola(3, 1, -4, 3)
    0.0
    """
    x_val = validate_coord(x, "x")
    a_val = validate_coord(a, "a")
    if a_val == 0.0:
        raise ValueError("Coefficient a cannot be zero for a parabola.")
    b_val = validate_coord(b, "b")
    c_val = validate_coord(c, "c")
    return (a_val * x_val + b_val) * x_val + c_val


def parabola_tangent_at_x(
    x0: Number, a: Number, b: Number, c: Number
) -> Tuple[float, float]:
    """
    Compute the tangent line (slope, intercept) to y = a*x^2 + b*x + c at x0.

    Parameters:
    x0 (Union[int, float]): x-coordinate of tangency.
    a (Union[int, float]): Quadratic coefficient (non-zero).
    b (Union[int, float]): Linear coefficient.
    c (Union[int, float]): Constant term.

    Returns:
    Tuple[float, float]: (slope, y_intercept) for y = slope * x + y_intercept.

    Examples:
    >>> parabola_tangent_at_x(2, 1, 0, 0)
    (4.0, -4.0)
    """
    x_val = validate_coord(x0, "x0")
    a_val = validate_coord(a, "a")
    if a_val == 0.0:
        raise ValueError("Coefficient a cannot be zero for a parabola.")
    b_val = validate_coord(b, "b")
    c_val = validate_coord(c, "c")

    y0 = (a_val * x_val + b_val) * x_val + c_val
    slope = 2.0 * a_val * x_val + b_val
    intercept = y0 - slope * x_val
    return (slope, intercept)
