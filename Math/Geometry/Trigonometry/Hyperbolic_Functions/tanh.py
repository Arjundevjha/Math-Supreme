# Hyperbolic tangent, secant, cosecant, and cotangent functions
"""Hyperbolic tangent (tanh) and reciprocal hyperbolic functions."""
from typing import Union

from Math.Geometry.Trigonometry.Hyperbolic_Functions.sinh_cosh import (
    MAX_EXP_ARG,
    cosh,
    sinh,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
SATURATION_LIMIT = 20.0


def tanh(x: Number) -> float:
    """
    Calculate the hyperbolic tangent of x: (e^(2x) - 1) / (e^(2x) + 1).

    Parameters:
    x (Union[int, float]): Real input value.

    Returns:
    float: Hyperbolic tangent of x in [-1.0, 1.0].
    """
    val = float(validate_real_number(x, "x"))
    if val == 0.0:
        return 0.0
    if val > SATURATION_LIMIT:
        return 1.0
    if val < -SATURATION_LIMIT:
        return -1.0
    exp_2x = exp_real(2.0 * val)
    return (exp_2x - 1.0) / (exp_2x + 1.0)


def sech(x: Number) -> float:
    """
    Calculate the hyperbolic secant of x: 1 / cosh(x).

    Parameters:
    x (Union[int, float]): Real input value.

    Returns:
    float: Hyperbolic secant of x in [0.0, 1.0].
    """
    val = float(validate_real_number(x, "x"))
    if abs(val) > MAX_EXP_ARG:
        return 0.0
    return 1.0 / cosh(val)


def csch(x: Number) -> float:
    """
    Calculate the hyperbolic cosecant of x: 1 / sinh(x).

    Parameters:
    x (Union[int, float]): Non-zero real input value.

    Returns:
    float: Hyperbolic cosecant of x.
    """
    val = float(validate_real_number(x, "x", allow_zero=False))
    if abs(val) > MAX_EXP_ARG:
        return 0.0
    return 1.0 / sinh(val)


def coth(x: Number) -> float:
    """
    Calculate the hyperbolic cotangent of x: cosh(x) / sinh(x).

    Parameters:
    x (Union[int, float]): Non-zero real input value.

    Returns:
    float: Hyperbolic cotangent of x.
    """
    val = float(validate_real_number(x, "x", allow_zero=False))
    if val > SATURATION_LIMIT:
        return 1.0
    if val < -SATURATION_LIMIT:
        return -1.0
    return cosh(val) / sinh(val)
