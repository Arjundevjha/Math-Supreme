# Geometric probability distribution (1-indexed trials to first success)
"""Geometric distribution PMF, CDF, and summary statistics."""
from typing import Dict, Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.utils.math_utils import validate_integer

Number = Union[int, float]
MAX_TRIAL = 100000


def _validate_success_prob(p: Number) -> float:
    """
    Validate geometric success probability p in (0, 1].

    Parameters:
    p (Number): Success probability per trial.

    Returns:
    float: Validated probability in (0.0, 1.0].
    """
    prob = validate_probability(p, name="p")
    if prob == 0.0:
        raise ValueError("p must be strictly greater than 0.0.")
    return prob


def geometric_pmf(k: int, p: Number) -> float:
    """
    Compute P(X = k) = (1 - p)^(k - 1) * p for k-th trial first success.

    Parameters:
    k (int): 1-indexed trial number (1 <= k <= 100000).
    p (Number): Success probability in (0, 1].

    Returns:
    float: Probability that first success occurs on trial k.

    Examples:
    >>> geometric_pmf(2, 0.5)
    0.25
    """
    trial = validate_integer(k, name="k", min_value=1, max_value=MAX_TRIAL)
    prob = _validate_success_prob(p)
    if prob == 1.0:
        return 1.0 if trial == 1 else 0.0
    return ((1.0 - prob) ** (trial - 1)) * prob


def geometric_cdf(k: int, p: Number) -> float:
    """
    Compute P(X <= k) = 1 - (1 - p)^k for first success by trial k.

    Parameters:
    k (int): Trial count upper bound (k <= 100000).
    p (Number): Success probability in (0, 1].

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> geometric_cdf(2, 0.5)
    0.75
    """
    trial = validate_integer(k, name="k", max_value=MAX_TRIAL)
    prob = _validate_success_prob(p)
    if trial < 1:
        return 0.0
    if prob == 1.0:
        return 1.0
    return max(0.0, min(1.0, 1.0 - ((1.0 - prob) ** trial)))


def geometric_stats(p: Number) -> Dict[str, float]:
    """
    Compute mean, variance, and standard deviation for Geometric(p).

    Parameters:
    p (Number): Success probability in (0, 1].

    Returns:
    Dict[str, float]: Dictionary with 'mean', 'variance', and 'std_dev'.

    Examples:
    >>> geometric_stats(0.25)["mean"]
    4.0
    """
    prob = _validate_success_prob(p)
    var_val = (1.0 - prob) / (prob * prob)
    return {
        "mean": 1.0 / prob,
        "variance": var_val,
        "std_dev": var_val ** 0.5,
    }
