# Poisson probability distribution PMF, CDF, and moments
"""Poisson distribution PMF, CDF, and summary statistics."""
from typing import Dict, Union

from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
MAX_K = 1000
MAX_LAMBDA = 700.0


def poisson_pmf(k: int, lam: Number) -> float:
    """
    Compute the Poisson probability mass function P(X = k).

    Parameters:
    k (int): Non-negative event count (0 <= k <= 1000).
    lam (Number): Positive rate parameter lambda (0 < lam <= 700).

    Returns:
    float: Probability P(X = k) = e^(-lam) * lam^k / k!.

    Examples:
    >>> round(poisson_pmf(0, 2.0), 6)
    0.135335
    """
    events = validate_integer(k, name="k", min_value=0, max_value=MAX_K)
    rate = float(
        validate_real_number(
            lam,
            name="lam",
            min_value=0.0,
            max_value=MAX_LAMBDA,
            allow_zero=False,
        )
    )
    term = exp_real(-rate)
    for idx in range(1, events + 1):
        term *= rate / idx
    return term


def poisson_cdf(k: int, lam: Number) -> float:
    """
    Compute the Poisson cumulative distribution function P(X <= k).

    Parameters:
    k (int): Upper event count threshold (k <= 1000).
    lam (Number): Positive rate parameter lambda (0 < lam <= 700).

    Returns:
    float: Cumulative probability P(X <= k) in [0.0, 1.0].

    Examples:
    >>> round(poisson_cdf(1, 1.0), 6)
    0.735759
    """
    cutoff = validate_integer(k, name="k", max_value=MAX_K)
    rate = float(
        validate_real_number(
            lam,
            name="lam",
            min_value=0.0,
            max_value=MAX_LAMBDA,
            allow_zero=False,
        )
    )
    if cutoff < 0:
        return 0.0

    term = exp_real(-rate)
    total = term
    for idx in range(1, cutoff + 1):
        term *= rate / idx
        total += term
    return max(0.0, min(1.0, total))


def poisson_stats(lam: Number) -> Dict[str, float]:
    """
    Compute mean, variance, and standard deviation for Poisson(lam).

    Parameters:
    lam (Number): Positive rate parameter lambda (0 < lam <= 700).

    Returns:
    Dict[str, float]: Dictionary with 'mean', 'variance', and 'std_dev'.

    Examples:
    >>> poisson_stats(4.0)["std_dev"]
    2.0
    """
    rate = float(
        validate_real_number(
            lam,
            name="lam",
            min_value=0.0,
            max_value=MAX_LAMBDA,
            allow_zero=False,
        )
    )
    return {
        "mean": rate,
        "variance": rate,
        "std_dev": rate ** 0.5,
    }
