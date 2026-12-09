# Gamma, log-gamma, and regularized incomplete gamma special functions
"""Gamma, log-gamma, and regularized incomplete gamma functions."""
from typing import Union

from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import PI, factorial, validate_real_number

Number = Union[int, float]

LANCZOS_G = 7.0
LANCZOS_COEFFS = (
    0.99999999999980993,
    676.5203681218851,
    -1259.1392167224028,
    771.32342877765313,
    -176.61502916214059,
    12.507343278686905,
    -0.13857109526572012,
    9.9843695780195716e-6,
    1.5056327351493116e-7,
)
HALF_LN_2PI = 0.5 * natural_log(2.0 * PI)
MAX_GAMMA_ARG = 171.0
MAX_SERIES_ITER = 2000
FPMIN = 1e-30


def log_gamma(x: Number) -> float:
    """
    Compute the natural logarithm of the Gamma function ln(Gamma(x)) for x > 0.

    Parameters:
    x (Number): Positive real input.

    Returns:
    float: Value of ln(Gamma(x)).

    Examples:
    >>> round(log_gamma(5), 6)
    3.178054
    """
    x_val = float(
        validate_real_number(x, name="x", min_value=0.0, allow_zero=False)
    )
    if x_val in (1.0, 2.0):
        return 0.0
    if x_val < 0.5:
        sin_val = abs(sine(PI * x_val))
        if sin_val == 0.0:
            raise ValueError("log_gamma is undefined at poles.")
        return (
            natural_log(PI)
            - natural_log(sin_val)
            - log_gamma(1.0 - x_val)
        )

    z_val = x_val - 1.0
    acc = LANCZOS_COEFFS[0]
    for idx, coeff in enumerate(LANCZOS_COEFFS[1:], start=1):
        acc += coeff / (z_val + idx)
    t_val = z_val + LANCZOS_G + 0.5
    return (
        HALF_LN_2PI
        + (z_val + 0.5) * natural_log(t_val)
        - t_val
        + natural_log(acc)
    )


def gamma_function(x: Number) -> float:
    """
    Compute the Gamma function Gamma(x) using Lanczos and reflection.

    Parameters:
    x (Number): Real number (<= 171.0, excluding non-positive integers).

    Returns:
    float: Value of Gamma(x).

    Examples:
    >>> gamma_function(5)
    24.0
    """
    x_val = float(
        validate_real_number(x, name="x", max_value=MAX_GAMMA_ARG)
    )
    if int(x_val) == x_val <= 0.0:
        raise ValueError(
            "Gamma function is undefined at non-positive integers."
        )
    if 1.0 <= x_val <= 20.0 and x_val == int(x_val):
        return float(factorial(int(x_val) - 1))
    if x_val < 0.5:
        sin_val = sine(PI * x_val)
        if abs(sin_val) < 1e-15:
            raise ValueError("Gamma function pole encountered.")
        return PI / (sin_val * gamma_function(1.0 - x_val))
    return exp_real(log_gamma(x_val))


def _gamma_series(a_val: float, x_val: float) -> float:
    """Evaluate regularized lower incomplete gamma P(a, x) via series."""
    gln = log_gamma(a_val)
    ap_val = a_val
    summ = 1.0 / a_val
    delta = summ
    for _ in range(MAX_SERIES_ITER):
        ap_val += 1.0
        delta *= x_val / ap_val
        summ += delta
        if abs(delta) <= abs(summ) * 1e-14:
            break
    factor = exp_real(-x_val + a_val * natural_log(x_val) - gln)
    return max(0.0, min(1.0, summ * factor))


def _gamma_cf(a_val: float, x_val: float) -> float:
    """Evaluate regularized upper incomplete gamma Q(a, x) via Lentz CF."""
    gln = log_gamma(a_val)
    b_val = x_val + 1.0 - a_val
    if abs(b_val) < FPMIN:
        b_val = FPMIN
    c_val = 1.0 / FPMIN
    d_val = 1.0 / b_val
    h_val = d_val

    for idx in range(1, MAX_SERIES_ITER + 1):
        an_val = -idx * (idx - a_val)
        b_val += 2.0
        d_val = an_val * d_val + b_val
        if abs(d_val) < FPMIN:
            d_val = FPMIN
        c_val = b_val + an_val / c_val
        if abs(c_val) < FPMIN:
            c_val = FPMIN
        d_val = 1.0 / d_val
        delta = d_val * c_val
        h_val *= delta
        if abs(delta - 1.0) <= 1e-14:
            break

    factor = exp_real(-x_val + a_val * natural_log(x_val) - gln)
    return max(0.0, min(1.0, factor * h_val))


def regularized_lower_gamma(a: Number, x: Number) -> float:
    """
    Compute the regularized lower incomplete gamma function P(a, x).

    Parameters:
    a (Number): Positive shape parameter.
    x (Number): Non-negative integration upper limit.

    Returns:
    float: Value P(a, x) in [0.0, 1.0].

    Examples:
    >>> round(regularized_lower_gamma(1.0, 1.0), 6)
    0.632121
    """
    a_val = float(
        validate_real_number(a, name="a", min_value=0.0, allow_zero=False)
    )
    x_val = float(validate_real_number(x, name="x", min_value=0.0))
    if x_val == 0.0:
        return 0.0
    if x_val < a_val + 1.0:
        return _gamma_series(a_val, x_val)
    return max(0.0, min(1.0, 1.0 - _gamma_cf(a_val, x_val)))


def regularized_upper_gamma(a: Number, x: Number) -> float:
    """
    Compute the regularized upper incomplete gamma function Q(a, x) = 1 - P.

    Parameters:
    a (Number): Positive shape parameter.
    x (Number): Non-negative integration lower limit.

    Returns:
    float: Value Q(a, x) in [0.0, 1.0].

    Examples:
    >>> round(regularized_upper_gamma(1.0, 1.0), 6)
    0.367879
    """
    a_val = float(
        validate_real_number(a, name="a", min_value=0.0, allow_zero=False)
    )
    x_val = float(validate_real_number(x, name="x", min_value=0.0))
    if x_val == 0.0:
        return 1.0
    if x_val < a_val + 1.0:
        return max(0.0, min(1.0, 1.0 - _gamma_series(a_val, x_val)))
    return _gamma_cf(a_val, x_val)
