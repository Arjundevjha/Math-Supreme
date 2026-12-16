# Volume of cone
"""Module for calculating the volume of a right circular cone."""

from typing import Union

from Math.Geometry.Euclidean_Geometry.Volume.cylinder import (
    validate_radius_height,
)
from Math.utils.math_utils import PI

_ONE_THIRD_PI = PI / 3.0


def volume_of_cone(
    radius: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the volume of a cone given its radius and height.

    Parameters:
    radius (Union[int, float]): The radius of the base of the cone (>= 0).
    height (Union[int, float]): The height of the cone (>= 0).

    Returns:
    float: The volume of the cone ((1/3) * pi * r^2 * h).

    Examples:
    >>> round(volume_of_cone(3, 4), 6)
    37.699112
    """
    valid_radius, valid_height = validate_radius_height(radius, height)

    # Direct multiplication avoids Python's ** 2 pow() dispatch overhead.
    return _ONE_THIRD_PI * (valid_radius * valid_radius) * valid_height
