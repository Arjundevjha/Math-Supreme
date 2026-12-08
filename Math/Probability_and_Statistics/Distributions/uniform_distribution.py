# Continuous uniform probability distribution PDF, CDF, quantile, and moments
"""Continuous uniform distribution U(low, high) calculations."""
from typing import Dict, Tuple, Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]


def _validate_bounds(low: Number, high: Number) -> Tuple[float, float]:
    """
    Validate that low and high are finite real numbers with low < high.

    Parameters:
    low (Number): Lower bound of interval.
    high (Number): Upper bound of interval.

    Returns:
    Tuple[float, float]: Validated (low, high) as floats.
    """
    low_val = float(validate_real_number(low, name="low"))
    high_val = float(validate_real_number(high, name="high"))
    if low_val >= high_val:
        raise ValueError("low must be strictly less than high.")
    return low_val, high_val


def uniform_pdf(
    x: Number, low: Number = 0.0, high: Number = 1.0
) -> float:
    """
    Evaluate the continuous uniform PDF on [low, high].

    Parameters:
    x (Number): Evaluation point.
    low (Number): Lower interval bound (default: 0.0).
    high (Number): Upper interval bound (default: 1.0).

    Returns:
    float: Density 1 / (high - low) on [low, high], else 0.0.

    Examples:
    >>> uniform_pdf(0.5, 0.0, 2.0)
    0.5
    """
    x_val = float(validate_real_number(x, name="x"))
    low_val, high_val = _validate_bounds(low, high)
    if low_val <= x_val <= high_val:
        return 1.0 / (high_val - low_val)
    return 0.0


def uniform_cdf(
    x: Number, low: Number = 0.0, high: Number = 1.0
) -> float:
    """
    Evaluate the continuous uniform CDF P(X <= x) on [low, high].

    Parameters:
    x (Number): Evaluation point.
    low (Number): Lower interval bound (default: 0.0).
    high (Number): Upper interval bound (default: 1.0).

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> uniform_cdf(1.5, 1.0, 3.0)
    0.25
    """
    x_val = float(validate_real_number(x, name="x"))
    low_val, high_val = _validate_bounds(low, high)
    if x_val <= low_val:
        return 0.0
    if x_val >= high_val:
        return 1.0
    return (x_val - low_val) / (high_val - low_val)


def uniform_quantile(
    p: Number, low: Number = 0.0, high: Number = 1.0
) -> float:
    """
    Compute the inverse CDF (quantile) of U(low, high) for p in [0, 1].

    Parameters:
    p (Number): Cumulative probability in [0, 1].
    low (Number): Lower interval bound (default: 0.0).
    high (Number): Upper interval bound (default: 1.0).

    Returns:
    float: Value x in [low, high] where P(X <= x) = p.

    Examples:
    >>> uniform_quantile(0.25, 2.0, 6.0)
    3.0
    """
    prob = validate_probability(p, name="p")
    low_val, high_val = _validate_bounds(low, high)
    return low_val + prob * (high_val - low_val)


def uniform_stats(
    low: Number = 0.0, high: Number = 1.0
) -> Dict[str, float]:
    """
    Compute mean, variance, and standard deviation for U(low, high).

    Parameters:
    low (Number): Lower interval bound (default: 0.0).
    high (Number): Upper interval bound (default: 1.0).

    Returns:
    Dict[str, float]: Dictionary with 'mean', 'variance', and 'std_dev'.

    Examples:
    >>> uniform_stats(0.0, 12.0)["variance"]
    12.0
    """
    low_val, high_val = _validate_bounds(low, high)
    span = high_val - low_val
    var_val = (span * span) / 12.0
    return {
        "mean": 0.5 * (low_val + high_val),
        "variance": var_val,
        "std_dev": var_val ** 0.5,
    }
