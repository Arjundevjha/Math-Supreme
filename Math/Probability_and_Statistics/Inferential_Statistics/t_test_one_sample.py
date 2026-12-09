# Student's t cumulative distribution and one-sample t-test
"""Student's t-distribution CDF and one-sample t-test."""
from typing import Dict, Sequence, Union

from Math.Numerical_Methods.Special_Functions.beta_function import (
    regularized_incomplete_beta,
)
from Math.Probability_and_Statistics.Descriptive_Statistics import (
    mean,
    variance_std_dev,
)
from Math.utils.math_utils import (
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)
from .z_score_confidence_intervals import validate_alternative

Number = Union[int, float]
MAX_DF = 1000000


def student_t_cdf(t_value: Number, df: int) -> float:
    """
    Compute the Student's t cumulative distribution function P(T <= t_value).

    Parameters:
    t_value (Number): Real t-statistic value.
    df (int): Degrees of freedom (1 <= df <= 1000000).

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> student_t_cdf(0.0, 10)
    0.5
    """
    t_val = float(validate_real_number(t_value, name="t_value"))
    df_val = validate_integer(df, name="df", min_value=1, max_value=MAX_DF)
    if t_val == 0.0:
        return 0.5

    x_val = df_val / (df_val + t_val * t_val)
    tail = 0.5 * regularized_incomplete_beta(x_val, 0.5 * df_val, 0.5)
    prob = 1.0 - tail if t_val > 0.0 else tail
    return max(0.0, min(1.0, prob))


def one_sample_t_test(
    sample: Sequence[Number],
    pop_mean: Number,
    alternative: str = "two-sided",
) -> Dict[str, float]:
    """
    Perform a one-sample Student's t-test against hypothesized pop_mean.

    Parameters:
    sample (Sequence[Number]): Sample observations (len >= 2).
    pop_mean (Number): Null hypothesis population mean mu_0.
    alternative (str): 'two-sided', 'less', or 'greater'.

    Returns:
    Dict[str, float]: t_statistic, degrees_of_freedom, p_value, sample_mean,
        and sample_std_dev.

    Examples:
    >>> res = one_sample_t_test([2, 4, 6, 8], 5.0)
    >>> (res["t_statistic"], res["degrees_of_freedom"], res["p_value"])
    (0.0, 3, 1.0)
    """
    vals = validate_numeric_sequence(sample, name="sample", min_length=2)
    mu_0 = float(validate_real_number(pop_mean, name="pop_mean"))
    alt = validate_alternative(alternative)

    s_mean = mean.mean(vals)
    s_std = variance_std_dev.standard_deviation(vals, sample=True)
    if s_std == 0.0:
        raise ValueError("sample must have non-zero standard deviation.")

    n_val = len(vals)
    df_val = n_val - 1
    t_stat = (s_mean - mu_0) / (s_std / (n_val ** 0.5))
    x_val = df_val / (df_val + t_stat * t_stat)
    tail = 0.5 * regularized_incomplete_beta(x_val, 0.5 * df_val, 0.5)

    if alt == "two-sided":
        p_val = min(1.0, 2.0 * tail)
    elif alt == "greater":
        p_val = tail if t_stat >= 0.0 else 1.0 - tail
    else:
        p_val = tail if t_stat <= 0.0 else 1.0 - tail

    return {
        "t_statistic": t_stat,
        "degrees_of_freedom": df_val,
        "p_value": max(0.0, min(1.0, p_val)),
        "sample_mean": s_mean,
        "sample_std_dev": s_std,
    }
