# Inverse cosine (arccos) trigonometric function
"""Inverse cosine (arccos) implementation using internal arcsin."""
from typing import Union

from Math.Geometry.Trigonometry.Arc_Functions.arcsin import arcsin_numerical
from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]


def arccos(x: Number) -> float:
    """
    Calculate the principal inverse cosine of x in radians on [0, pi].

    Parameters:
    x (Union[int, float]): Input value in [-1, 1].

    Returns:
    float: Angle in radians in [0, pi] such that cos(angle) = x.
    """
    val = float(validate_real_number(x, "x", min_value=-1.0, max_value=1.0))
    if val == 1.0:
        return 0.0
    if val == -1.0:
        return PI
    if val == 0.0:
        return PI / 2.0
    if val < 0.0:
        pos_arcsin = arcsin_numerical(-val)
        if pos_arcsin is None:
            raise ValueError("Failed to converge arccos.")
        return (PI / 2.0) + pos_arcsin
    pos_arcsin = arcsin_numerical(val)
    if pos_arcsin is None:
        raise ValueError("Failed to converge arccos.")
    return (PI / 2.0) - pos_arcsin
