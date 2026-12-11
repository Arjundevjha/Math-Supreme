# Sum-to-product trigonometric identities
"""Sum-to-product trigonometric formulas for sine and cosine."""
from typing import Union

from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]


def sin_plus_sin(alpha: Number, beta: Number) -> float:
    """
    Compute sin(alpha) + sin(beta) = 2 * sin((a + b)/2) * cos((a - b)/2).

    Parameters:
    alpha (Union[int, float]): First angle in radians.
    beta (Union[int, float]): Second angle in radians.

    Returns:
    float: Sum of sines.
    """
    a = float(validate_real_number(alpha, "alpha"))
    b = float(validate_real_number(beta, "beta"))
    return 2.0 * sine((a + b) / 2.0) * cosine((a - b) / 2.0)


def sin_minus_sin(alpha: Number, beta: Number) -> float:
    """
    Compute sin(alpha) - sin(beta) = 2 * cos((a + b)/2) * sin((a - b)/2).

    Parameters:
    alpha (Union[int, float]): First angle in radians.
    beta (Union[int, float]): Second angle in radians.

    Returns:
    float: Difference of sines.
    """
    a = float(validate_real_number(alpha, "alpha"))
    b = float(validate_real_number(beta, "beta"))
    return 2.0 * cosine((a + b) / 2.0) * sine((a - b) / 2.0)


def cos_plus_cos(alpha: Number, beta: Number) -> float:
    """
    Compute cos(alpha) + cos(beta) = 2 * cos((a + b)/2) * cos((a - b)/2).

    Parameters:
    alpha (Union[int, float]): First angle in radians.
    beta (Union[int, float]): Second angle in radians.

    Returns:
    float: Sum of cosines.
    """
    a = float(validate_real_number(alpha, "alpha"))
    b = float(validate_real_number(beta, "beta"))
    return 2.0 * cosine((a + b) / 2.0) * cosine((a - b) / 2.0)


def cos_minus_cos(alpha: Number, beta: Number) -> float:
    """
    Compute cos(alpha) - cos(beta) = -2 * sin((a + b)/2) * sin((a - b)/2).

    Parameters:
    alpha (Union[int, float]): First angle in radians.
    beta (Union[int, float]): Second angle in radians.

    Returns:
    float: Difference of cosines.
    """
    a = float(validate_real_number(alpha, "alpha"))
    b = float(validate_real_number(beta, "beta"))
    return -2.0 * sine((a + b) / 2.0) * sine((a - b) / 2.0)
