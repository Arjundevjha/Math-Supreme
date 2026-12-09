# Z-score confidence intervals, one-sample Z-test, and sample size
"""Z-score confidence intervals, one-sample Z-test, and sample sizing."""
from typing import Dict, Sequence, Tuple, Union

from Math.Numerical_Methods.Special_Functions.error_function_erf import (
    erfc,
    erfinv,
)
from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.Probability_and_Statistics.Distributions import (
    central_limit_theorem,
)
from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.utils.math_utils import (
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
SQRT_2 = 2.0 ** 0.5
VALID_ALTERNATIVES = ("two-sided", "less", "greater")


def validate_alternative(alternative: str) -> str:
    """Validate test alternative ('two-sided', 'less', or 'greater')."""
    if not isinstance(alternative, str):
        raise TypeError("alternative must be a string.")
    alt = alternative.strip().lower()
    if alt not in VALID_ALTERNATIVES:
        raise ValueError(
            "alternative must be 'two-sided', 'less', or 'greater'."
        )
    return alt


def inverse_standard_normal(p: Number) -> float:
    """
    Compute the inverse standard normal CDF (quantile) for p in (0, 1).

    Parameters:
    p (Number): Cumulative probability strictly in (0.0, 1.0).

    Returns:
    float: Standard normal z such that P(Z <= z) = p.

    Examples:
    >>> round(inverse_standard_normal(0.5), 6)
    0.0
    """
    prob = validate_probability(p, name="p")
    if not 0.0 < prob < 1.0:
        raise ValueError("p must satisfy 0.0 < p < 1.0.")
    return SQRT_2 * erfinv(2.0 * prob - 1.0)


def z_critical_value(confidence_level: Number = 0.95) -> float:
    """
    Compute the two-sided critical Z-value for a confidence level in (0, 1).

    Parameters:
    confidence_level (Number): Confidence level in (0, 1) (default: 0.95).

    Returns:
    float: Positive critical Z-score z*.

    Examples:
    >>> round(z_critical_value(0.95), 4)
    1.96
    """
    conf = validate_probability(confidence_level, name="confidence_level")
    if not 0.0 < conf < 1.0:
        raise ValueError("confidence_level must satisfy 0.0 < conf < 1.0.")
    return inverse_standard_normal(0.5 * (1.0 + conf))


def z_confidence_interval(
    sample_mean: Number,
    pop_std_dev: Number,
    sample_size: int,
    confidence_level: Number = 0.95,
) -> Tuple[float, float]:
    """
    Compute a two-sided Z confidence interval for the population mean.

    Parameters:
    sample_mean (Number): Observed sample mean.
    pop_std_dev (Number): Known positive population standard deviation.
    sample_size (int): Sample size n (>= 1).
    confidence_level (Number): Confidence level in (0, 1) (default: 0.95).

    Returns:
    Tuple[float, float]: (lower_bound, upper_bound).

    Examples:
    >>> lo, hi = z_confidence_interval(100.0, 15.0, 25, 0.95)
    >>> (round(lo, 2), round(hi, 2))
    (94.12, 105.88)
    """
    x_bar = float(validate_real_number(sample_mean, name="sample_mean"))
    z_crit = z_critical_value(confidence_level)
    err = central_limit_theorem.standard_error(pop_std_dev, sample_size)
    margin = z_crit * err
    return x_bar - margin, x_bar + margin


def one_sample_z_test(
    sample: Sequence[Number],
    pop_mean: Number,
    pop_std_dev: Number,
    alternative: str = "two-sided",
) -> Dict[str, float]:
    """
    Perform a one-sample Z-test against a hypothesized population mean.

    Parameters:
    sample (Sequence[Number]): Observed sample sequence (len >= 1).
    pop_mean (Number): Null hypothesis population mean mu_0.
    pop_std_dev (Number): Known positive population standard deviation.
    alternative (str): 'two-sided', 'less', or 'greater'.

    Returns:
    Dict[str, float]: z_statistic, p_value, sample_mean, and standard_error.

    Examples:
    >>> res = one_sample_z_test([10, 10, 10], 10, 2.0)
    >>> (res["z_statistic"], round(res["p_value"], 6))
    (0.0, 1.0)
    """
    vals = validate_numeric_sequence(sample, name="sample", min_length=1)
    mu_0 = float(validate_real_number(pop_mean, name="pop_mean"))
    alt = validate_alternative(alternative)

    s_mean = mean(vals)
    err = central_limit_theorem.standard_error(pop_std_dev, len(vals))
    z_stat = (s_mean - mu_0) / err

    if alt == "less":
        p_val = 0.5 * erfc(-z_stat / SQRT_2)
    elif alt == "greater":
        p_val = 0.5 * erfc(z_stat / SQRT_2)
    else:
        p_val = min(1.0, erfc(abs(z_stat) / SQRT_2))

    return {
        "z_statistic": z_stat,
        "p_value": max(0.0, min(1.0, p_val)),
        "sample_mean": s_mean,
        "standard_error": err,
    }


def required_sample_size_z(
    pop_std_dev: Number,
    margin_of_error: Number,
    confidence_level: Number = 0.95,
) -> int:
    """
    Compute minimum integer sample size n for a target Z margin of error.

    Parameters:
    pop_std_dev (Number): Known positive population standard deviation.
    margin_of_error (Number): Positive target margin of error E.
    confidence_level (Number): Confidence level in (0, 1) (default: 0.95).

    Returns:
    int: Minimum sample size ceil((z* * sigma / E)^2).

    Examples:
    >>> required_sample_size_z(15.0, 3.0, 0.95)
    97
    """
    sigma = float(
        validate_real_number(
            pop_std_dev, name="pop_std_dev", min_value=0.0, allow_zero=False
        )
    )
    moe = float(
        validate_real_number(
            margin_of_error,
            name="margin_of_error",
            min_value=0.0,
            allow_zero=False,
        )
    )
    z_crit = z_critical_value(confidence_level)
    raw = (z_crit * sigma / moe) ** 2
    if raw > 1e12:
        raise ValueError("Required sample size exceeds safe integer bounds.")
    base = int(raw)
    return base if raw == float(base) else base + 1
