# Volume of sphere
"""Module for calculating the volume of a sphere."""

from typing import Union

from Math.utils.math_utils import PI, validate_real_number

_FOUR_THIRDS_PI = (4.0 / 3.0) * PI
MAX_DIMENSION = 1e100


def volume_of_sphere(radius: Union[int, float]) -> float:
    """
    Calculate the volume of a sphere given its radius.

    Parameters:
    radius (Union[int, float]): The radius of the sphere (>= 0).

    Returns:
    float: The volume of the sphere ((4/3) * pi * r^3).

    Examples:
    >>> round(volume_of_sphere(3), 6)
    113.097336
    """
    valid_radius = validate_real_number(
        radius, name="radius", max_value=MAX_DIMENSION
    )
    if valid_radius < 0:
        raise ValueError("Radius cannot be negative.")

    # Direct multiplication avoids Python's ** 3 pow() dispatch overhead.
    return _FOUR_THIRDS_PI * valid_radius * valid_radius * valid_radius
