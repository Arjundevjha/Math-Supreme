# Hyperbolic sine and cosine functions
"""Hyperbolic sine (sinh) and hyperbolic cosine (cosh) implementations."""
from typing import Union

from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
MAX_EXP_ARG = 700.0


def sinh(x: Number) -> float:
    """
    Calculate the hyperbolic sine of x: (e^x - e^-x) / 2.

    Parameters:
    x (Union[int, float]): Real input value in [-700, 700].

    Returns:
    float: Hyperbolic sine of x.
    """
    val = float(
        validate_real_number(
            x, "x", min_value=-MAX_EXP_ARG, max_value=MAX_EXP_ARG
        )
    )
    if val == 0.0:
        return 0.0
    return (exp_real(val) - exp_real(-val)) / 2.0


def cosh(x: Number) -> float:
    """
    Calculate the hyperbolic cosine of x: (e^x + e^-x) / 2.

    Parameters:
    x (Union[int, float]): Real input value in [-700, 700].

    Returns:
    float: Hyperbolic cosine of x.
    """
    val = float(
        validate_real_number(
            x, "x", min_value=-MAX_EXP_ARG, max_value=MAX_EXP_ARG
        )
    )
    if val == 0.0:
        return 1.0
    return (exp_real(val) + exp_real(-val)) / 2.0
