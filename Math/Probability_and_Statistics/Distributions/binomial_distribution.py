# Binomial probability distribution PMF, CDF, and moments
"""Binomial distribution PMF, CDF, and summary statistics."""
from typing import Dict, Union

from Math.Discrete_Math.Combinatorics.combination import nCr
from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.utils.math_utils import validate_integer

Number = Union[int, float]
MAX_TRIALS = 1000


def binomial_pmf(n: int, k: int, p: Number) -> float:
    """
    Compute the binomial probability mass function P(X = k).

    Parameters:
    n (int): Number of independent Bernoulli trials (0 <= n <= 1000).
    k (int): Number of successes (0 <= k <= n).
    p (Number): Success probability in [0, 1].

    Returns:
    float: Probability P(X = k).

    Examples:
    >>> round(binomial_pmf(4, 2, 0.5), 4)
    0.375
    """
    trials = validate_integer(
        n, name="n", min_value=0, max_value=MAX_TRIALS
    )
    successes = validate_integer(k, name="k", min_value=0, max_value=trials)
    prob = validate_probability(p, name="p")

    if prob == 0.0:
        return 1.0 if successes == 0 else 0.0
    if prob == 1.0:
        return 1.0 if successes == trials else 0.0

    comb = float(nCr(trials, successes))
    return comb * (prob ** successes) * ((1.0 - prob) ** (trials - successes))


def binomial_cdf(n: int, k: int, p: Number) -> float:
    """
    Compute the binomial cumulative distribution function P(X <= k).

    Parameters:
    n (int): Number of independent Bernoulli trials (0 <= n <= 1000).
    k (int): Upper success threshold.
    p (Number): Success probability in [0, 1].

    Returns:
    float: Cumulative probability P(X <= k) in [0.0, 1.0].

    Examples:
    >>> round(binomial_cdf(3, 1, 0.5), 4)
    0.5
    """
    trials = validate_integer(
        n, name="n", min_value=0, max_value=MAX_TRIALS
    )
    cutoff = validate_integer(k, name="k")
    prob = validate_probability(p, name="p")

    if cutoff < 0:
        return 0.0
    if cutoff >= trials:
        return 1.0

    total = 0.0
    for idx in range(cutoff + 1):
        total += binomial_pmf(trials, idx, prob)
    return max(0.0, min(1.0, total))


def binomial_stats(n: int, p: Number) -> Dict[str, float]:
    """
    Compute mean, variance, and standard deviation for Binomial(n, p).

    Parameters:
    n (int): Number of trials (0 <= n <= 1000).
    p (Number): Success probability in [0, 1].

    Returns:
    Dict[str, float]: Dictionary with 'mean', 'variance', and 'std_dev'.

    Examples:
    >>> binomial_stats(10, 0.5)["mean"]
    5.0
    """
    trials = validate_integer(
        n, name="n", min_value=0, max_value=MAX_TRIALS
    )
    prob = validate_probability(p, name="p")
    mean_val = float(trials) * prob
    var_val = mean_val * (1.0 - prob)
    return {
        "mean": mean_val,
        "variance": var_val,
        "std_dev": var_val ** 0.5,
    }
