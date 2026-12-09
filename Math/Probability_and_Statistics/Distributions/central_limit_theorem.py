# Central Limit Theorem sampling distribution of the sample mean
"""Central Limit Theorem standard error and probability approximations."""
from typing import Dict, Sequence, Union

from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.Probability_and_Statistics.Descriptive_Statistics import (
    variance_std_dev,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    normal_cdf,
    normal_interval_probability,
)
from Math.utils.math_utils import (
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_SAMPLE_SIZE = 10000000


def standard_error(pop_std_dev: Number, sample_size: int) -> float:
    """
    Compute the standard error of the sample mean: sigma / sqrt(n).

    Parameters:
    pop_std_dev (Number): Positive population standard deviation.
    sample_size (int): Sample size n (1 <= n <= 10000000).

    Returns:
    float: Standard error of the sample mean.

    Examples:
    >>> standard_error(10.0, 25)
    2.0
    """
    sigma = float(
        validate_real_number(
            pop_std_dev, name="pop_std_dev", min_value=0.0, allow_zero=False
        )
    )
    n_val = validate_integer(
        sample_size, name="sample_size", min_value=1, max_value=MAX_SAMPLE_SIZE
    )
    return sigma / (n_val ** 0.5)


def clt_sample_mean_cdf(
    value: Number,
    pop_mean: Number,
    pop_std_dev: Number,
    sample_size: int,
) -> float:
    """
    Approximate P(X_bar <= value) using the Central Limit Theorem.

    Parameters:
    value (Number): Sample mean threshold.
    pop_mean (Number): Population mean.
    pop_std_dev (Number): Positive population standard deviation.
    sample_size (int): Sample size n (>= 1).

    Returns:
    float: Approximate cumulative probability in [0.0, 1.0].

    Examples:
    >>> clt_sample_mean_cdf(50.0, 50.0, 12.0, 36)
    0.5
    """
    err = standard_error(pop_std_dev, sample_size)
    return normal_cdf(value, mean=pop_mean, std_dev=err)


def clt_sample_mean_probability(
    low: Number,
    high: Number,
    pop_mean: Number,
    pop_std_dev: Number,
    sample_size: int,
) -> float:
    """
    Approximate P(low <= X_bar <= high) using the Central Limit Theorem.

    Parameters:
    low (Number): Lower sample mean bound.
    high (Number): Upper sample mean bound.
    pop_mean (Number): Population mean.
    pop_std_dev (Number): Positive population standard deviation.
    sample_size (int): Sample size n (>= 1).

    Returns:
    float: Approximate interval probability in [0.0, 1.0].

    Examples:
    >>> round(clt_sample_mean_probability(48.0, 52.0, 50.0, 12.0, 36), 4)
    0.6827
    """
    err = standard_error(pop_std_dev, sample_size)
    return normal_interval_probability(
        low, high, mean=pop_mean, std_dev=err
    )


def clt_from_population(
    population: Sequence[Number], sample_size: int
) -> Dict[str, float]:
    """
    Derive CLT sampling distribution parameters from a finite population.

    Parameters:
    population (Sequence[Number]): Sequence of >= 2 finite numeric values.
    sample_size (int): Sample size n (1 <= n <= 10000000).

    Returns:
    Dict[str, float]: Dictionary with population_mean, population_std_dev,
        and standard_error.

    Examples:
    >>> res = clt_from_population([2, 4, 4, 4, 5, 5, 7, 9], 4)
    >>> (res["population_mean"], res["standard_error"])
    (5.0, 1.0)
    """
    validated = validate_numeric_sequence(
        population, name="population", min_length=2
    )
    pop_mean = mean(validated)
    pop_std = variance_std_dev.standard_deviation(validated, sample=False)
    if pop_std == 0.0:
        raise ValueError(
            "population must have non-zero standard deviation."
        )
    err = standard_error(pop_std, sample_size)
    return {
        "population_mean": pop_mean,
        "population_std_dev": pop_std,
        "standard_error": err,
    }
