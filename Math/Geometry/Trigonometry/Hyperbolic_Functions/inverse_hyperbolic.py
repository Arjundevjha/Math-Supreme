# Inverse hyperbolic functions (asinh, acosh, atanh)
"""Inverse hyperbolic sine, cosine, and tangent implementations."""
from typing import Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
MAX_ASINH_MAG = 1e150


def asinh(x: Number) -> float:
    """
    Calculate the inverse hyperbolic sine of x: ln(x + sqrt(x^2 + 1)).

    Uses odd symmetry to avoid catastrophic cancellation for negative x.

    Parameters:
    x (Union[int, float]): Real input value with |x| <= 1e150.

    Returns:
    float: Inverse hyperbolic sine of x.
    """
    val = float(
        validate_real_number(
            x, "x", min_value=-MAX_ASINH_MAG, max_value=MAX_ASINH_MAG
        )
    )
    if val == 0.0:
        return 0.0
    sign = 1.0 if val > 0.0 else -1.0
    abs_val = abs(val)
    return sign * natural_log(abs_val + (abs_val * abs_val + 1.0) ** 0.5)


def acosh(x: Number) -> float:
    """
    Calculate the inverse hyperbolic cosine of x: ln(x + sqrt(x^2 - 1)).

    Parameters:
    x (Union[int, float]): Real input value in [1, 1e150].

    Returns:
    float: Non-negative inverse hyperbolic cosine of x.
    """
    val = float(
        validate_real_number(x, "x", min_value=1.0, max_value=MAX_ASINH_MAG)
    )
    if val == 1.0:
        return 0.0
    return natural_log(val + ((val - 1.0) * (val + 1.0)) ** 0.5)


def atanh(x: Number) -> float:
    """
    Calculate the inverse hyperbolic tangent of x: 0.5 * ln((1 + x) / (1 - x)).

    Parameters:
    x (Union[int, float]): Real input value strictly in (-1, 1).

    Returns:
    float: Inverse hyperbolic tangent of x.
    """
    val = float(validate_real_number(x, "x"))
    if val <= -1.0 or val >= 1.0:
        raise ValueError("x must be strictly between -1 and 1.")
    if val == 0.0:
        return 0.0
    return 0.5 * natural_log((1.0 + val) / (1.0 - val))
