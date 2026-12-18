# Volume of cuboid
"""Module for calculating the volume of a rectangular cuboid."""

from typing import Union

from Math.utils.math_utils import validate_real_number

MAX_DIMENSION = 1e100


def volume_of_cuboid(
    length: Union[int, float],
    width: Union[int, float],
    height: Union[int, float],
) -> float:
    """
    Calculate the volume of a cuboid given its length, width, and height.

    Parameters:
    length (Union[int, float]): The length of the cuboid (>= 0).
    width (Union[int, float]): The width of the cuboid (>= 0).
    height (Union[int, float]): The height of the cuboid (>= 0).

    Returns:
    float: The volume of the cuboid (length * width * height).

    Examples:
    >>> volume_of_cuboid(2, 3, 4)
    24
    """
    valid_length = validate_real_number(
        length, name="length", max_value=MAX_DIMENSION
    )
    valid_width = validate_real_number(
        width, name="width", max_value=MAX_DIMENSION
    )
    valid_height = validate_real_number(
        height, name="height", max_value=MAX_DIMENSION
    )
    if valid_length < 0 or valid_width < 0 or valid_height < 0:
        raise ValueError("Length, width, and height cannot be negative.")

    return valid_length * valid_width * valid_height
