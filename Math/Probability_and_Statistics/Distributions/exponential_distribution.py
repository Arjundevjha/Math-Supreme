# Exponential probability distribution PDF, CDF, quantile, and moments
"""Exponential distribution PDF, CDF, quantile, and summary statistics."""
from typing import Dict, Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]


def exponential_pdf(x: Number, rate: Number) -> float:
    """
    Evaluate the exponential PDF f(x) = rate * e^(-rate * x) for x >= 0.

    Parameters:
    x (Number): Evaluation point.
    rate (Number): Positive rate parameter lambda (> 0).

    Returns:
    float: Probability density f(x) (0.0 for x < 0).

    Examples:
    >>> exponential_pdf(0.0, 2.5)
    2.5
    """
    x_val = float(validate_real_number(x, name="x"))
    lam = float(
        validate_real_number(
            rate, name="rate", min_value=0.0, allow_zero=False
        )
    )
    if x_val < 0.0:
        return 0.0
    return lam * exp_real(-lam * x_val)


def exponential_cdf(x: Number, rate: Number) -> float:
    """
    Evaluate the exponential CDF P(X <= x) = 1 - e^(-rate * x) for x >= 0.

    Parameters:
    x (Number): Upper threshold value.
    rate (Number): Positive rate parameter lambda (> 0).

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> exponential_cdf(-1.0, 2.0)
    0.0
    """
    x_val = float(validate_real_number(x, name="x"))
    lam = float(
        validate_real_number(
            rate, name="rate", min_value=0.0, allow_zero=False
        )
    )
    if x_val < 0.0:
        return 0.0
    return max(0.0, min(1.0, 1.0 - exp_real(-lam * x_val)))


def exponential_quantile(p: Number, rate: Number) -> float:
    """
    Compute the inverse CDF (quantile) for probability p in [0, 1).

    Parameters:
    p (Number): Target cumulative probability in [0, 1).
    rate (Number): Positive rate parameter lambda (> 0).

    Returns:
    float: Quantile x such that P(X <= x) = p.

    Examples:
    >>> exponential_quantile(0.0, 2.0)
    0.0
    """
    prob = validate_probability(p, name="p")
    lam = float(
        validate_real_number(
            rate, name="rate", min_value=0.0, allow_zero=False
        )
    )
    if prob == 1.0:
        raise ValueError("p must be strictly less than 1.0.")
    if prob == 0.0:
        return 0.0
    return -natural_log(1.0 - prob) / lam


def exponential_stats(rate: Number) -> Dict[str, float]:
    """
    Compute mean, variance, standard deviation, and median for Exp(rate).

    Parameters:
    rate (Number): Positive rate parameter lambda (> 0).

    Returns:
    Dict[str, float]: Dictionary with mean, variance, std_dev, and median.

    Examples:
    >>> exponential_stats(2.0)["mean"]
    0.5
    """
    lam = float(
        validate_real_number(
            rate, name="rate", min_value=0.0, allow_zero=False
        )
    )
    mean_val = 1.0 / lam
    return {
        "mean": mean_val,
        "variance": mean_val * mean_val,
        "std_dev": mean_val,
        "median": natural_log(2.0) / lam,
    }
