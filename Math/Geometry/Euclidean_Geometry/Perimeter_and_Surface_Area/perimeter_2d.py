# Calculating perimeters of 2D Euclidean geometric shapes
"""Module for calculating perimeters of 2D Euclidean geometric shapes."""

from typing import Sequence, Union

from Math.utils.math_utils import (
    PI,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

MAX_DIMENSION = 1e150
MAX_POLYGON_SIDES = 1_000_000


def _validate_non_negative_length(
    value: Union[int, float], name: str
) -> float:
    """Validate a non-negative finite length bounded against float overflow."""
    return float(
        validate_real_number(
            value, name=name, min_value=0, max_value=MAX_DIMENSION
        )
    )


def perimeter_of_square(side_length: Union[int, float]) -> float:
    """
    Calculate the perimeter of a square given its side length.

    Parameters:
    side_length (Union[int, float]): The side length of the square (>= 0).

    Returns:
    float: The perimeter of the square (4 * side_length).

    Examples:
    >>> perimeter_of_square(5)
    20.0
    """
    side = _validate_non_negative_length(side_length, "side_length")
    return 4.0 * side


def perimeter_of_rectangle(
    length: Union[int, float], width: Union[int, float]
) -> float:
    """
    Calculate the perimeter of a rectangle given its length and width.

    Parameters:
    length (Union[int, float]): The length of the rectangle (>= 0).
    width (Union[int, float]): The width of the rectangle (>= 0).

    Returns:
    float: The perimeter of the rectangle (2 * (length + width)).

    Examples:
    >>> perimeter_of_rectangle(4, 6)
    20.0
    """
    valid_length = _validate_non_negative_length(length, "length")
    valid_width = _validate_non_negative_length(width, "width")
    return 2.0 * (valid_length + valid_width)


def perimeter_of_triangle(
    side_a: Union[int, float],
    side_b: Union[int, float],
    side_c: Union[int, float],
) -> float:
    """
    Calculate the perimeter of a triangle given its three side lengths.

    Parameters:
    side_a (Union[int, float]): Length of the first side (> 0).
    side_b (Union[int, float]): Length of the second side (> 0).
    side_c (Union[int, float]): Length of the third side (> 0).

    Returns:
    float: The perimeter of the triangle (side_a + side_b + side_c).

    Examples:
    >>> perimeter_of_triangle(3, 4, 5)
    12.0
    """
    a = float(
        validate_real_number(
            side_a,
            name="side_a",
            min_value=0,
            max_value=MAX_DIMENSION,
            allow_zero=False,
        )
    )
    b = float(
        validate_real_number(
            side_b,
            name="side_b",
            min_value=0,
            max_value=MAX_DIMENSION,
            allow_zero=False,
        )
    )
    c = float(
        validate_real_number(
            side_c,
            name="side_c",
            min_value=0,
            max_value=MAX_DIMENSION,
            allow_zero=False,
        )
    )
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError(
            "Sides do not satisfy the triangle inequality (a + b > c)."
        )
    return a + b + c


def circumference_of_circle(radius: Union[int, float]) -> float:
    """
    Calculate the circumference of a circle given its radius.

    Parameters:
    radius (Union[int, float]): The radius of the circle (>= 0).

    Returns:
    float: The circumference of the circle (2 * pi * radius).

    Examples:
    >>> round(circumference_of_circle(1), 6)
    6.283185
    """
    valid_radius = _validate_non_negative_length(radius, "radius")
    return 2.0 * PI * valid_radius


def perimeter_of_regular_polygon(
    num_sides: int, side_length: Union[int, float]
) -> float:
    """
    Calculate the perimeter of a regular n-sided polygon.

    Parameters:
    num_sides (int): Number of sides (3 <= num_sides <= 1_000_000).
    side_length (Union[int, float]): Length of each side (>= 0).

    Returns:
    float: The perimeter of the regular polygon (num_sides * side_length).

    Examples:
    >>> perimeter_of_regular_polygon(6, 3.5)
    21.0
    """
    sides_count = validate_integer(
        num_sides, name="num_sides", min_value=3, max_value=MAX_POLYGON_SIDES
    )
    side = _validate_non_negative_length(side_length, "side_length")
    return sides_count * side


def perimeter_of_polygon(sides: Sequence[Union[int, float]]) -> float:
    """
    Calculate the perimeter of an arbitrary simple polygon from its sides.

    Parameters:
    sides (Sequence[Union[int, float]]): Sequence of at least 3 positive
        side lengths.

    Returns:
    float: The sum of all side lengths.

    Examples:
    >>> perimeter_of_polygon([2, 3, 4, 5])
    14.0
    """
    validated = validate_numeric_sequence(
        sides, name="sides", min_length=3, max_length=MAX_POLYGON_SIDES
    )
    total = 0.0
    for idx, side in enumerate(validated):
        if side <= 0:
            raise ValueError(f"sides[{idx}] must be > 0.")
        if side > MAX_DIMENSION:
            raise ValueError(f"sides[{idx}] must be <= {MAX_DIMENSION}.")
        total += side
    return total


def perimeter_of_ellipse_ramanujan(
    semi_major: Union[int, float], semi_minor: Union[int, float]
) -> float:
    """
    Approximate the perimeter of an ellipse using Ramanujan's second formula.

    Uses h = ((a - b) / (a + b))^2 and
    P ~= pi * (a + b) * (1 + 3h / (10 + sqrt(4 - 3h))).

    Parameters:
    semi_major (Union[int, float]): Semi-major axis length a (> 0).
    semi_minor (Union[int, float]): Semi-minor axis length b (> 0).

    Returns:
    float: Approximate perimeter of the ellipse.

    Examples:
    >>> round(perimeter_of_ellipse_ramanujan(5, 5), 6)
    31.415927
    """
    a = float(
        validate_real_number(
            semi_major,
            name="semi_major",
            min_value=0,
            max_value=MAX_DIMENSION,
            allow_zero=False,
        )
    )
    b = float(
        validate_real_number(
            semi_minor,
            name="semi_minor",
            min_value=0,
            max_value=MAX_DIMENSION,
            allow_zero=False,
        )
    )
    axis_sum = a + b
    axis_diff = a - b
    # Direct multiplication avoids Python ** 2 pow() opcode dispatch overhead.
    h_val = (axis_diff * axis_diff) / (axis_sum * axis_sum)
    three_h = 3.0 * h_val
    return PI * axis_sum * (1.0 + three_h / (10.0 + (4.0 - three_h) ** 0.5))
