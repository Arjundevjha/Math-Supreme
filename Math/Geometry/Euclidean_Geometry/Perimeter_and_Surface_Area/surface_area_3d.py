# Calculating surface areas of 3D Euclidean geometric solids
"""Module for calculating surface areas of 3D Euclidean geometric solids."""

from typing import Union

from Math.utils.math_utils import PI, validate_real_number

MAX_DIMENSION = 1e150


def _validate_non_negative_dimension(
    value: Union[int, float], name: str
) -> float:
    """Validate a non-negative finite dimension bounded against overflow."""
    return float(
        validate_real_number(
            value, name=name, min_value=0, max_value=MAX_DIMENSION
        )
    )


def surface_area_of_cube(side_length: Union[int, float]) -> float:
    """
    Calculate the total surface area of a cube.

    Parameters:
    side_length (Union[int, float]): Side length of the cube (>= 0).

    Returns:
    float: The total surface area (6 * side_length^2).

    Examples:
    >>> surface_area_of_cube(3)
    54.0
    """
    side = _validate_non_negative_dimension(side_length, "side_length")
    return 6.0 * (side * side)


def surface_area_of_cuboid(
    length: Union[int, float],
    width: Union[int, float],
    height: Union[int, float],
) -> float:
    """
    Calculate the total surface area of a rectangular cuboid.

    Parameters:
    length (Union[int, float]): Length of the cuboid (>= 0).
    width (Union[int, float]): Width of the cuboid (>= 0).
    height (Union[int, float]): Height of the cuboid (>= 0).

    Returns:
    float: The total surface area (2 * (lw + lh + wh)).

    Examples:
    >>> surface_area_of_cuboid(2, 3, 4)
    52.0
    """
    valid_length = _validate_non_negative_dimension(length, "length")
    valid_width = _validate_non_negative_dimension(width, "width")
    valid_height = _validate_non_negative_dimension(height, "height")
    return 2.0 * (
        valid_length * valid_width
        + valid_length * valid_height
        + valid_width * valid_height
    )


def surface_area_of_sphere(radius: Union[int, float]) -> float:
    """
    Calculate the surface area of a sphere given its radius.

    Parameters:
    radius (Union[int, float]): Radius of the sphere (>= 0).

    Returns:
    float: The surface area of the sphere (4 * pi * radius^2).

    Examples:
    >>> round(surface_area_of_sphere(1), 6)
    12.566371
    """
    valid_radius = _validate_non_negative_dimension(radius, "radius")
    return 4.0 * PI * (valid_radius * valid_radius)


def surface_area_of_cylinder(
    radius: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the total surface area of a right circular cylinder.

    Parameters:
    radius (Union[int, float]): Base radius of the cylinder (>= 0).
    height (Union[int, float]): Height of the cylinder (>= 0).

    Returns:
    float: The total surface area (2 * pi * r * (r + h)).

    Examples:
    >>> round(surface_area_of_cylinder(2, 5), 6)
    87.964594
    """
    valid_radius = _validate_non_negative_dimension(radius, "radius")
    valid_height = _validate_non_negative_dimension(height, "height")
    return 2.0 * PI * valid_radius * (valid_radius + valid_height)


def surface_area_of_cone(
    radius: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the total surface area of a right circular cone.

    Parameters:
    radius (Union[int, float]): Base radius of the cone (>= 0).
    height (Union[int, float]): Vertical height of the cone (>= 0).

    Returns:
    float: The total surface area (pi * r * (r + sqrt(r^2 + h^2))).

    Examples:
    >>> round(surface_area_of_cone(3, 4), 6)
    75.398224
    """
    valid_radius = _validate_non_negative_dimension(radius, "radius")
    valid_height = _validate_non_negative_dimension(height, "height")
    slant_height = (
        valid_radius * valid_radius + valid_height * valid_height
    ) ** 0.5
    return PI * valid_radius * (valid_radius + slant_height)


def surface_area_of_square_pyramid(
    base_side: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the total surface area of a right square pyramid.

    Parameters:
    base_side (Union[int, float]): Length of the square base side (>= 0).
    height (Union[int, float]): Vertical height of the pyramid (>= 0).

    Returns:
    float: Total surface area (a^2 + 2a * sqrt((a / 2)^2 + h^2)).

    Examples:
    >>> surface_area_of_square_pyramid(6, 4)
    96.0
    """
    side = _validate_non_negative_dimension(base_side, "base_side")
    valid_height = _validate_non_negative_dimension(height, "height")
    half_side = 0.5 * side
    slant_height = (
        half_side * half_side + valid_height * valid_height
    ) ** 0.5
    return side * side + 2.0 * side * slant_height


def surface_area_of_prism(
    base_area: Union[int, float],
    base_perimeter: Union[int, float],
    height: Union[int, float],
) -> float:
    """
    Calculate the total surface area of a right prism.

    Parameters:
    base_area (Union[int, float]): Area of one polygonal base (>= 0).
    base_perimeter (Union[int, float]): Perimeter of the base (>= 0).
    height (Union[int, float]): Height (length) of the prism (>= 0).

    Returns:
    float: Total surface area (2 * base_area + base_perimeter * height).

    Examples:
    >>> surface_area_of_prism(12, 16, 10)
    184.0
    """
    valid_base_area = _validate_non_negative_dimension(base_area, "base_area")
    valid_base_perimeter = _validate_non_negative_dimension(
        base_perimeter, "base_perimeter"
    )
    valid_height = _validate_non_negative_dimension(height, "height")
    return 2.0 * valid_base_area + valid_base_perimeter * valid_height
