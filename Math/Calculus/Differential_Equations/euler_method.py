# Forward Euler method for first-order ODEs
"""Numerical integration of y' = f(x, y) using forward Euler method."""
from typing import Callable, List, Tuple

from Math.Calculus.Differential_Equations.first_order_ode import (
    Number,
    validate_ivp_inputs,
    validate_real_param,
)


def euler_method(
    derivative: Callable[[float, float], Number],
    x0: Number,
    y0: Number,
    step_size: Number,
    steps: int,
) -> List[Tuple[float, float]]:
    """
    Approximate the solution of y' = f(x, y), y(x0) = y0 via Euler's method.

    Parameters:
    derivative (Callable): Function f(x, y) returning dy/dx.
    x0 (Number): Initial x-coordinate.
    y0 (Number): Initial value y(x0).
    step_size (Number): Non-zero step size h.
    steps (int): Number of steps to perform (0 <= steps <= 100000).

    Returns:
    List[Tuple[float, float]]: Trajectory [(x_0, y_0), ..., (x_n, y_n)].

    Examples:
    >>> euler_method(lambda x, y: y, 0, 1, 0.5, 2)
    [(0.0, 1.0), (0.5, 1.5), (1.0, 2.25)]
    """
    x_curr, y_curr, h_val, num_steps = validate_ivp_inputs(
        derivative, x0, y0, step_size, steps
    )

    trajectory: List[Tuple[float, float]] = [(x_curr, y_curr)]
    for _ in range(num_steps):
        slope = validate_real_param(
            derivative(x_curr, y_curr), "derivative output"
        )
        y_curr = validate_real_param(
            y_curr + h_val * slope, "y_curr"
        )
        x_curr = x_curr + h_val
        trajectory.append((x_curr, y_curr))
    return trajectory
