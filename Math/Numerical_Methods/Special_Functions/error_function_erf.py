# Gauss error function erf, complementary erfc, and inverse erfinv
"""Error function (erf), complementary erfc, and inverse erfinv."""
from typing import Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Numerical_Methods.Special_Functions.gamma_function import (
    regularized_lower_gamma,
    regularized_upper_gamma,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]
WINITZKI_A = 0.147
SQRT_PI = PI ** 0.5


def erf(x: Number) -> float:
    """
    Compute the Gauss error function erf(x) via regularized lower gamma.

    Parameters:
    x (Number): Finite real input value.

    Returns:
    float: Value of erf(x) in [-1.0, 1.0].

    Examples:
    >>> erf(0)
    0.0
    """
    x_val = float(validate_real_number(x, name="x"))
    if x_val == 0.0:
        return 0.0
    mag = regularized_lower_gamma(0.5, x_val * x_val)
    return mag if x_val > 0.0 else -mag


def erfc(x: Number) -> float:
    """
    Compute the complementary error function erfc(x) = 1 - erf(x).

    Parameters:
    x (Number): Finite real input value.

    Returns:
    float: Value of erfc(x) in [0.0, 2.0].

    Examples:
    >>> erfc(0)
    1.0
    """
    x_val = float(validate_real_number(x, name="x"))
    if x_val == 0.0:
        return 1.0
    upper = regularized_upper_gamma(0.5, x_val * x_val)
    if x_val > 0.0:
        return max(0.0, min(1.0, upper))
    return max(1.0, min(2.0, 2.0 - upper))


def erfinv(y: Number) -> float:
    """
    Compute the inverse error function erfinv(y) for y in (-1, 1).

    Parameters:
    y (Number): Target value strictly inside (-1.0, 1.0).

    Returns:
    float: Real value x such that erf(x) = y.

    Examples:
    >>> round(erfinv(erf(0.75)), 10)
    0.75
    """
    y_val = float(validate_real_number(y, name="y"))
    if not -1.0 < y_val < 1.0:
        raise ValueError("y must satisfy -1.0 < y < 1.0.")
    if y_val == 0.0:
        return 0.0

    ln_term = natural_log(1.0 - y_val * y_val)
    base = 2.0 / (PI * WINITZKI_A) + 0.5 * ln_term
    mag = ((base * base - ln_term / WINITZKI_A) ** 0.5 - base) ** 0.5
    w_val = mag if y_val > 0.0 else -mag

    for _ in range(6):
        err = erf(w_val) - y_val
        if abs(err) <= 1e-15:
            break
        deriv = (2.0 / SQRT_PI) * exp_real(-w_val * w_val)
        if deriv == 0.0:
            break
        step = err / deriv
        w_next = w_val - step / (1.0 + w_val * step)
        if abs(w_next - w_val) <= 1e-13 * (1.0 + abs(w_next)):
            w_val = w_next
            break
        w_val = w_next
    return w_val
