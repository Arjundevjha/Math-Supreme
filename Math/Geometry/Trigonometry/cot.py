# Cotangent trigonometric function
"""Cotangent function implementation using internal sine and cosine."""
from typing import Union

from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
ZERO_TOLERANCE = 1e-12


def cotangent(radians: Number) -> float:
    """
    Calculate the cotangent of an angle in radians: cos(x) / sin(x).

    Parameters:
    radians (Union[int, float]): Angle in radians.

    Returns:
    float: Cotangent of the angle.
    """
    angle = float(validate_real_number(radians, "radians"))
    sin_val = sine(angle)
    if abs(sin_val) < ZERO_TOLERANCE:
        raise ValueError(
            "Cotangent is undefined at integer multiples of pi."
        )
    return cosine(angle) / sin_val
