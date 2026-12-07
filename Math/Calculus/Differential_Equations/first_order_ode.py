# First-order ordinary differential equation solvers
"""Analytical solvers and shared validators for first-order ODEs."""
from typing import Callable, Tuple, Union

from Math.Numerical_Methods.Constants.Eulers_number import (
    compute_eulers_number,
)
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_STEPS = 100000
MAX_EXPONENT = 700.0
E_CONST = float(compute_eulers_number(30, 20))


def validate_real_param(value: Number, name: str) -> float:
    """
    Validate that value is a finite int or float (rejecting bool).

    Parameters:
    value (Number): Numeric value to validate.
    name (str): Parameter name for error messages.

    Returns:
    float: Validated floating-point value.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def validate_steps(steps: int) -> int:
    """
    Validate step count is an integer within [0, MAX_STEPS].

    Parameters:
    steps (int): Number of integration steps.

    Returns:
    int: Validated step count.
    """
    if isinstance(steps, bool) or not isinstance(steps, int):
        raise TypeError("steps must be an integer.")
    if not 0 <= steps <= MAX_STEPS:
        raise ValueError(f"steps must be between 0 and {MAX_STEPS}.")
    return steps


def validate_callable(derivative: Callable[[float, float], Number]) -> None:
    """
    Validate that derivative is callable.

    Parameters:
    derivative (Callable): Right-hand side f(x, y) of y' = f(x, y).
    """
    if not callable(derivative):
        raise TypeError("derivative must be a callable function f(x, y).")


def validate_ivp_inputs(
    derivative: Callable[[float, float], Number],
    x0: Number,
    y0: Number,
    step_size: Number,
    steps: int,
) -> Tuple[float, float, float, int]:
    """
    Validate common IVP solver inputs for Euler and RK4 methods.

    Parameters:
    derivative (Callable): Function f(x, y) returning dy/dx.
    x0 (Number): Initial x-coordinate.
    y0 (Number): Initial value y(x0).
    step_size (Number): Non-zero step size h.
    steps (int): Number of steps to perform.

    Returns:
    Tuple[float, float, float, int]: Validated (x0, y0, step_size, steps).
    """
    validate_callable(derivative)
    x_curr = validate_real_param(x0, "x0")
    y_curr = validate_real_param(y0, "y0")
    h_val = validate_real_param(step_size, "step_size")
    if h_val == 0.0:
        raise ValueError("step_size must be non-zero.")
    num_steps = validate_steps(steps)
    return x_curr, y_curr, h_val, num_steps


def safe_exp(exponent: float) -> float:
    """
    Compute e^exponent using internal E_CONST with overflow guard.

    Parameters:
    exponent (float): Real exponent value.

    Returns:
    float: Value of e^exponent.
    """
    if abs(exponent) > MAX_EXPONENT:
        raise ValueError(
            f"Exponent magnitude {abs(exponent)} exceeds safe limit "
            f"{MAX_EXPONENT}."
        )
    return E_CONST ** exponent


def solve_separable_exponential(
    rate: Number, x0: Number, y0: Number, x: Number
) -> float:
    """
    Solve the separable ODE y' = rate * y with y(x0) = y0 at point x.

    Parameters:
    rate (Number): Growth/decay constant k.
    x0 (Number): Initial x-coordinate.
    y0 (Number): Initial value y(x0).
    x (Number): Evaluation point.

    Returns:
    float: Exact solution y(x) = y0 * e^(rate * (x - x0)).

    Examples:
    >>> round(solve_separable_exponential(1, 0, 2, 1), 6)
    5.436564
    """
    k_val = validate_real_param(rate, "rate")
    x0_val = validate_real_param(x0, "x0")
    y0_val = validate_real_param(y0, "y0")
    x_val = validate_real_param(x, "x")
    return y0_val * safe_exp(k_val * (x_val - x0_val))


def solve_linear_first_order_constant(
    p: Number, q: Number, x0: Number, y0: Number, x: Number
) -> float:
    """
    Solve the linear first-order ODE y' + p*y = q with y(x0) = y0 at x.

    Parameters:
    p (Number): Constant coefficient of y.
    q (Number): Constant forcing term.
    x0 (Number): Initial x-coordinate.
    y0 (Number): Initial value y(x0).
    x (Number): Evaluation point.

    Returns:
    float: Exact solution y(x).

    Examples:
    >>> solve_linear_first_order_constant(0, 3, 1, 2, 5)
    14.0
    """
    p_val = validate_real_param(p, "p")
    q_val = validate_real_param(q, "q")
    x0_val = validate_real_param(x0, "x0")
    y0_val = validate_real_param(y0, "y0")
    x_val = validate_real_param(x, "x")

    dx = x_val - x0_val
    if p_val == 0.0:
        return y0_val + q_val * dx

    steady_state = q_val / p_val
    return steady_state + (y0_val - steady_state) * safe_exp(-p_val * dx)
