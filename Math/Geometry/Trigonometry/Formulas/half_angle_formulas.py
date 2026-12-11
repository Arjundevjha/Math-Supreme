# Half-angle trigonometric identities
"""Half-angle trigonometric formulas for sin(x/2), cos(x/2), and tan(x/2)."""
from typing import Union

from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]
TWO_PI = 2.0 * PI
ZERO_TOLERANCE = 1e-12


def _reduced_half_angle(radians: float) -> float:
    """Reduce radians / 2 modulo 2*pi into [0, 2*pi)."""
    return (radians / 2.0) % TWO_PI


def sin_half_angle(radians: Number) -> float:
    """
    Compute sin(x / 2) using the half-angle identity and quadrant sign.

    Parameters:
    radians (Union[int, float]): Angle x in radians.

    Returns:
    float: Value of sin(x / 2).
    """
    angle = float(validate_real_number(radians, "radians"))
    half = _reduced_half_angle(angle)
    sign = 1.0 if half <= PI else -1.0
    radicand = max(0.0, (1.0 - cosine(angle)) / 2.0)
    return sign * (radicand ** 0.5)


def cos_half_angle(radians: Number) -> float:
    """
    Compute cos(x / 2) using the half-angle identity and quadrant sign.

    Parameters:
    radians (Union[int, float]): Angle x in radians.

    Returns:
    float: Value of cos(x / 2).
    """
    angle = float(validate_real_number(radians, "radians"))
    half = _reduced_half_angle(angle)
    sign = 1.0 if (half <= PI / 2.0 or half >= 1.5 * PI) else -1.0
    radicand = max(0.0, (1.0 + cosine(angle)) / 2.0)
    return sign * (radicand ** 0.5)


def tan_half_angle(radians: Number) -> float:
    """
    Compute tan(x / 2) = sin(x / 2) / cos(x / 2).

    Parameters:
    radians (Union[int, float]): Angle x in radians.

    Returns:
    float: Value of tan(x / 2).
    """
    angle = float(validate_real_number(radians, "radians"))
    cos_val = cos_half_angle(angle)
    if abs(cos_val) < ZERO_TOLERANCE:
        raise ValueError(
            "tan(x / 2) is undefined when cos(x / 2) is zero."
        )
    return sin_half_angle(angle) / cos_val
