# Volume of prism
"""Module for calculating the volume of a right prism."""

from typing import Union

from Math.utils.math_utils import validate_real_number

MAX_DIMENSION = 1e150


def volume_of_prism(
    base_area: Union[int, float], height: Union[int, float]
) -> float:
    """
    Calculate the volume of a prism given its base area and height.

    Parameters:
    base_area (Union[int, float]): The area of the base of the prism (>= 0).
    height (Union[int, float]): The height of the prism (>= 0).

    Returns:
    float: The volume of the prism (base_area * height).

    Examples:
    >>> volume_of_prism(5, 10)
    50
    """
    valid_base_area = validate_real_number(
        base_area, name="base_area", max_value=MAX_DIMENSION
    )
    valid_height = validate_real_number(
        height, name="height", max_value=MAX_DIMENSION
    )
    if valid_base_area < 0 or valid_height < 0:
        raise ValueError("Base area and height cannot be negative.")

    return valid_base_area * valid_height
