# Euler Beta function, log-beta, and regularized incomplete beta I_x(a, b)
"""Beta, log-beta, and regularized incomplete beta functions."""
from typing import Tuple, Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Numerical_Methods.Special_Functions.gamma_function import (
    FPMIN,
    log_gamma,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import validate_real_number

Number = Union[int, float]
MAX_CF_ITER = 500


def log_beta(a: Number, b: Number) -> float:
    """
    Compute the natural logarithm of the Beta function ln(B(a, b)).

    Parameters:
    a (Number): First positive shape parameter.
    b (Number): Second positive shape parameter.

    Returns:
    float: Value of ln(B(a, b)) = ln(Gamma(a)) + ln(Gamma(b)) - ln(Gamma(a+b)).

    Examples:
    >>> round(log_beta(1.0, 1.0), 6)
    0.0
    """
    a_val = float(
        validate_real_number(a, name="a", min_value=0.0, allow_zero=False)
    )
    b_val = float(
        validate_real_number(b, name="b", min_value=0.0, allow_zero=False)
    )
    return log_gamma(a_val) + log_gamma(b_val) - log_gamma(a_val + b_val)


def beta_function(a: Number, b: Number) -> float:
    """
    Compute the Euler Beta function B(a, b) = Gamma(a) * Gamma(b) / Gamma(a+b).

    Parameters:
    a (Number): First positive shape parameter.
    b (Number): Second positive shape parameter.

    Returns:
    float: Value of B(a, b).

    Examples:
    >>> round(beta_function(2, 3), 6)
    0.083333
    """
    return exp_real(log_beta(a, b))


def _lentz_update(
    aa_val: float, c_val: float, d_val: float
) -> Tuple[float, float, float]:
    """Perform one step of the modified Lentz continued fraction update."""
    d_next = 1.0 + aa_val * d_val
    if abs(d_next) < FPMIN:
        d_next = FPMIN
    c_next = 1.0 + aa_val / c_val
    if abs(c_next) < FPMIN:
        c_next = FPMIN
    d_next = 1.0 / d_next
    return c_next, d_next, d_next * c_next


def _betacf(x_val: float, a_val: float, b_val: float) -> float:
    """Evaluate continued fraction for incomplete beta I_x(a, b)."""
    qab = a_val + b_val
    qap = a_val + 1.0
    qam = a_val - 1.0
    c_val = 1.0
    d_val = 1.0 - qab * x_val / qap
    if abs(d_val) < FPMIN:
        d_val = FPMIN
    d_val = 1.0 / d_val
    h_val = d_val

    for m_idx in range(1, MAX_CF_ITER + 1):
        m2 = 2 * m_idx
        aa_even = (
            m_idx * (b_val - m_idx) * x_val
            / ((qam + m2) * (a_val + m2))
        )
        c_val, d_val, delta = _lentz_update(aa_even, c_val, d_val)
        h_val *= delta

        aa_odd = (
            -(a_val + m_idx) * (qab + m_idx) * x_val
            / ((a_val + m2) * (qap + m2))
        )
        c_val, d_val, delta = _lentz_update(aa_odd, c_val, d_val)
        h_val *= delta
        if abs(delta - 1.0) <= 1e-14:
            break
    return h_val


def regularized_incomplete_beta(
    x: Number, a: Number, b: Number
) -> float:
    """
    Compute the regularized incomplete beta function I_x(a, b).

    Parameters:
    x (Number): Evaluation point in [0, 1].
    a (Number): First positive shape parameter.
    b (Number): Second positive shape parameter.

    Returns:
    float: Value I_x(a, b) in [0.0, 1.0].

    Examples:
    >>> round(regularized_incomplete_beta(0.5, 3, 3), 6)
    0.5
    """
    x_val = float(
        validate_real_number(x, name="x", min_value=0.0, max_value=1.0)
    )
    a_val = float(
        validate_real_number(a, name="a", min_value=0.0, allow_zero=False)
    )
    b_val = float(
        validate_real_number(b, name="b", min_value=0.0, allow_zero=False)
    )

    if x_val == 0.0:
        return 0.0
    if x_val == 1.0:
        return 1.0

    front = exp_real(
        a_val * natural_log(x_val)
        + b_val * natural_log(1.0 - x_val)
        - log_beta(a_val, b_val)
    )
    if x_val < (a_val + 1.0) / (a_val + b_val + 2.0):
        res = front * _betacf(x_val, a_val, b_val) / a_val
    else:
        res = 1.0 - front * _betacf(1.0 - x_val, b_val, a_val) / b_val
    return max(0.0, min(1.0, res))
