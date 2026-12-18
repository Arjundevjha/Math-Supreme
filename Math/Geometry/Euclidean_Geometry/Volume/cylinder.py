# Volume of cylinder
"""Module for calculating the volume of a right circular cylinder."""

from typing import Union

from Math.utils.math_utils import PI, validate_real_number

MAX_DIMENSION = 1e100


def validate_radius_height(
    radius: Union[int, float], height: Union[int, float]
) -> tuple[Union[int, float], Union[int, float]]:
    """Validate finite, non-negative, overflow-safe radius and height."""
    valid_radius = validate_real_number(
        radius, name="radius", max_value=MAX_DIMENSION
    )
    valid_height = validate_real_number(
        height, name="height", max_value=MAX_DIMENSION
    )
    if valid_radius < 0 or valid_height < 0:
        raise ValueError("Radius and height cannot be negative.")
    return valid_radius, valid_height


def volume_of_cylinder(
    radius: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the volume of a cylinder given its radius and height.

    Parameters:
    radius (Union[int, float]): The radius of the base of the cylinder (>= 0).
    height (Union[int, float]): The height of the cylinder (>= 0).

    Returns:
    float: The volume of the cylinder (pi * r^2 * h).

    Examples:
    >>> round(volume_of_cylinder(2, 3), 6)
    37.699112
    """
    valid_radius, valid_height = validate_radius_height(radius, height)

    # Direct multiplication avoids Python's ** 2 pow() dispatch overhead.
    return PI * (valid_radius * valid_radius) * valid_height
