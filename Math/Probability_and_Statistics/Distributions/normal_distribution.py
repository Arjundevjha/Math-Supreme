# Normal (Gaussian) probability distribution without standard math
"""Normal distribution PDF, CDF, Z-score, and internal exp/erf helpers."""
from typing import Union

from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]

LN_2 = 0.6931471805599453
SQRT_2 = 2.0 ** 0.5
SQRT_2PI = (2.0 * PI) ** 0.5
MAX_EXP_ARG = 709.0

# Abramowitz & Stegun 7.1.26 constants for erf(z) approximation
ERF_P = 0.3275911
ERF_A1 = 0.254829592
ERF_A2 = -0.284496736
ERF_A3 = 1.421413741
ERF_A4 = -1.453152027
ERF_A5 = 1.061405429


def exp_real(x: Number) -> float:
    """
    Compute e^x for a finite real number x without using stdlib math.

    Parameters:
    x (Number): Real exponent value.

    Returns:
    float: Approximate value of e^x.

    Examples:
    >>> round(exp_real(1.0), 6)
    2.718282
    """
    x_val = float(validate_real_number(x, name="x"))
    if x_val == 0.0:
        return 1.0
    if x_val < -MAX_EXP_ARG:
        return 0.0
    if x_val > MAX_EXP_ARG:
        raise ValueError(f"x must be <= {MAX_EXP_ARG} to avoid overflow.")

    k = int(round(x_val / LN_2))
    rem = x_val - k * LN_2

    term = 1.0
    total = 1.0
    for idx in range(1, 30):
        term *= rem / idx
        total += term
        if abs(term) <= 1e-16 * abs(total):
            break

    return total * (2.0 ** k)


def error_function(z: Number) -> float:
    """
    Approximate the Gauss error function erf(z) using A&S 7.1.26.

    Parameters:
    z (Number): Finite real input value.

    Returns:
    float: Approximate erf(z) in [-1.0, 1.0].

    Examples:
    >>> error_function(0)
    0.0
    """
    z_val = float(validate_real_number(z, name="z"))
    if z_val == 0.0:
        return 0.0

    sign = 1.0 if z_val > 0.0 else -1.0
    az = abs(z_val)
    t_val = 1.0 / (1.0 + ERF_P * az)
    poly = (
        (((ERF_A5 * t_val + ERF_A4) * t_val + ERF_A3) * t_val + ERF_A2)
        * t_val
        + ERF_A1
    ) * t_val
    approx = sign * (1.0 - poly * exp_real(-az * az))
    return max(-1.0, min(1.0, approx))


def z_score(
    x: Number, mean: Number = 0.0, std_dev: Number = 1.0
) -> float:
    """
    Compute the standard Z-score (x - mean) / std_dev.

    Parameters:
    x (Number): Observation value.
    mean (Number): Distribution mean (default: 0.0).
    std_dev (Number): Positive standard deviation (default: 1.0).

    Returns:
    float: Standardized Z-score.

    Examples:
    >>> z_score(15, mean=10, std_dev=2.5)
    2.0
    """
    x_val = float(validate_real_number(x, name="x"))
    mu = float(validate_real_number(mean, name="mean"))
    sigma = float(
        validate_real_number(
            std_dev, name="std_dev", min_value=0.0, allow_zero=False
        )
    )
    return (x_val - mu) / sigma


def normal_pdf(
    x: Number, mean: Number = 0.0, std_dev: Number = 1.0
) -> float:
    """
    Evaluate the normal probability density function at x.

    Parameters:
    x (Number): Point at which to evaluate the PDF.
    mean (Number): Distribution mean (default: 0.0).
    std_dev (Number): Positive standard deviation (default: 1.0).

    Returns:
    float: Probability density f(x).

    Examples:
    >>> round(normal_pdf(0.0), 6)
    0.398942
    """
    sigma = float(
        validate_real_number(
            std_dev, name="std_dev", min_value=0.0, allow_zero=False
        )
    )
    z_val = z_score(x, mean=mean, std_dev=sigma)
    return exp_real(-0.5 * z_val * z_val) / (sigma * SQRT_2PI)


def normal_cdf(
    x: Number, mean: Number = 0.0, std_dev: Number = 1.0
) -> float:
    """
    Evaluate the normal cumulative distribution function P(X <= x).

    Parameters:
    x (Number): Upper threshold value.
    mean (Number): Distribution mean (default: 0.0).
    std_dev (Number): Positive standard deviation (default: 1.0).

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> normal_cdf(5.0, mean=5.0, std_dev=2.0)
    0.5
    """
    z_val = z_score(x, mean=mean, std_dev=std_dev)
    prob = 0.5 * (1.0 + error_function(z_val / SQRT_2))
    return max(0.0, min(1.0, prob))


def normal_interval_probability(
    low: Number,
    high: Number,
    mean: Number = 0.0,
    std_dev: Number = 1.0,
) -> float:
    """
    Compute P(low <= X <= high) for a normal random variable X.

    Parameters:
    low (Number): Lower bound of interval.
    high (Number): Upper bound of interval (must satisfy low <= high).
    mean (Number): Distribution mean (default: 0.0).
    std_dev (Number): Positive standard deviation (default: 1.0).

    Returns:
    float: Interval probability in [0.0, 1.0].

    Examples:
    >>> round(normal_interval_probability(-1, 1), 4)
    0.6827
    """
    low_val = float(validate_real_number(low, name="low"))
    high_val = float(validate_real_number(high, name="high"))
    if low_val > high_val:
        raise ValueError("low must be <= high.")
    cdf_high = normal_cdf(high_val, mean=mean, std_dev=std_dev)
    cdf_low = normal_cdf(low_val, mean=mean, std_dev=std_dev)
    return max(0.0, cdf_high - cdf_low)
