# Classic 4th-order Runge-Kutta (RK4) method for first-order ODEs
"""Numerical integration of y' = f(x, y) using 4th-order Runge-Kutta."""
from typing import Callable, List, Tuple

from Math.Calculus.Differential_Equations.first_order_ode import (
    Number,
    validate_ivp_inputs,
    validate_real_param,
)


def runge_kutta_4(
    derivative: Callable[[float, float], Number],
    x0: Number,
    y0: Number,
    step_size: Number,
    steps: int,
) -> List[Tuple[float, float]]:
    """
    Approximate the solution of y' = f(x, y), y(x0) = y0 using RK4.

    Parameters:
    derivative (Callable): Function f(x, y) returning dy/dx.
    x0 (Number): Initial x-coordinate.
    y0 (Number): Initial value y(x0).
    step_size (Number): Non-zero step size h.
    steps (int): Number of steps to perform (0 <= steps <= 100000).

    Returns:
    List[Tuple[float, float]]: Trajectory [(x_0, y_0), ..., (x_n, y_n)].

    Examples:
    >>> pts = runge_kutta_4(lambda x, y: y, 0, 1, 0.1, 10)
    >>> round(pts[-1][1], 5)
    2.71828
    """
    x_curr, y_curr, h_val, num_steps = validate_ivp_inputs(
        derivative, x0, y0, step_size, steps
    )

    trajectory: List[Tuple[float, float]] = [(x_curr, y_curr)]
    half_h = 0.5 * h_val
    for _ in range(num_steps):
        k1 = validate_real_param(derivative(x_curr, y_curr), "k1")
        k2 = validate_real_param(
            derivative(x_curr + half_h, y_curr + half_h * k1), "k2"
        )
        k3 = validate_real_param(
            derivative(x_curr + half_h, y_curr + half_h * k2), "k3"
        )
        k4 = validate_real_param(
            derivative(x_curr + h_val, y_curr + h_val * k3), "k4"
        )
        y_curr = validate_real_param(
            y_curr + (h_val / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4),
            "y_curr",
        )
        x_curr = x_curr + h_val
        trajectory.append((x_curr, y_curr))
    return trajectory
