# Lambert W function W_0 and W_{-1} via Halley's method
"""Lambert W function branches W_0 (principal) and W_{-1} (lower)."""
from typing import Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
E_VAL = exp_real(1.0)
NEG_INV_E = -exp_real(-1.0)


def _halley_lambert(
    x_val: float,
    init_w: float,
    tol: float,
    max_iter: int,
) -> float:
    """Run Halley's root-finding iteration for w * exp(w) = x_val."""
    w_val = init_w
    for _ in range(max_iter):
        exp_w = exp_real(w_val)
        res = w_val * exp_w - x_val
        w_plus_1 = w_val + 1.0
        if abs(w_plus_1) < 1e-15:
            break
        denom = exp_w * w_plus_1 - ((w_val + 2.0) * res) / (2.0 * w_plus_1)
        if denom == 0.0:
            break
        delta = res / denom
        w_next = w_val - delta
        if abs(delta) <= tol * (1.0 + abs(w_next)):
            return w_next
        w_val = w_next
    return w_val


def lambert_w0(
    x: Number, tol: float = 1e-12, max_iter: int = 100
) -> float:
    """
    Evaluate the principal branch W_0(x) for x >= -1/e.

    Parameters:
    x (Number): Real argument >= -1/e.
    tol (float): Relative convergence tolerance (default: 1e-12).
    max_iter (int): Maximum Halley iterations (1 <= max_iter <= 1000).

    Returns:
    float: Value w >= -1 such that w * e^w = x.

    Examples:
    >>> round(lambert_w0(E_VAL), 10)
    1.0
    """
    x_val = float(validate_real_number(x, name="x"))
    tol_val = float(
        validate_real_number(tol, name="tol", min_value=0.0, allow_zero=False)
    )
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=1000
    )

    if abs(x_val - NEG_INV_E) <= 1e-15:
        return -1.0
    if x_val < NEG_INV_E:
        raise ValueError("x must be >= -1/e for real Lambert W_0.")
    if x_val == 0.0:
        return 0.0

    if x_val < 0.0:
        p_val = (2.0 * (E_VAL * x_val + 1.0)) ** 0.5
        init_w = -1.0 + p_val - (p_val * p_val) / 3.0
    elif x_val <= 1.0:
        init_w = x_val / (1.0 + 0.5 * x_val)
    elif x_val <= 3.0:
        init_w = 0.5 * natural_log(x_val) + 0.5
    else:
        ln_x = natural_log(x_val)
        init_w = ln_x - natural_log(ln_x)

    return _halley_lambert(x_val, init_w, tol_val, iters)


def lambert_wm1(
    x: Number, tol: float = 1e-12, max_iter: int = 100
) -> float:
    """
    Evaluate the lower real branch W_{-1}(x) for -1/e <= x < 0.

    Parameters:
    x (Number): Real argument in [-1/e, 0).
    tol (float): Relative convergence tolerance (default: 1e-12).
    max_iter (int): Maximum Halley iterations (1 <= max_iter <= 1000).

    Returns:
    float: Value w <= -1 such that w * e^w = x.

    Examples:
    >>> round(lambert_wm1(-0.2), 6)
    -2.542641
    """
    x_val = float(validate_real_number(x, name="x"))
    tol_val = float(
        validate_real_number(tol, name="tol", min_value=0.0, allow_zero=False)
    )
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=1000
    )

    if abs(x_val - NEG_INV_E) <= 1e-15:
        return -1.0
    if x_val < NEG_INV_E or x_val >= 0.0:
        raise ValueError("x must satisfy -1/e <= x < 0 for Lambert W_{-1}.")

    if x_val < -0.25:
        p_val = (2.0 * (E_VAL * x_val + 1.0)) ** 0.5
        init_w = -1.0 - p_val - (p_val * p_val) / 3.0
    else:
        l1_val = natural_log(-x_val)
        l2_val = natural_log(-l1_val)
        init_w = l1_val - l2_val + l2_val / l1_val

    return _halley_lambert(x_val, init_w, tol_val, iters)


def lambert_w(x: Number, branch: int = 0) -> float:
    """
    Evaluate the Lambert W function on branch 0 or -1.

    Parameters:
    x (Number): Real input argument.
    branch (int): Real branch index (0 for principal, -1 for lower).

    Returns:
    float: Value of W_branch(x).

    Examples:
    >>> lambert_w(0.0, branch=0)
    0.0
    """
    branch_val = validate_integer(branch, name="branch")
    if branch_val == 0:
        return lambert_w0(x)
    if branch_val == -1:
        return lambert_wm1(x)
    raise ValueError("branch must be 0 or -1.")
