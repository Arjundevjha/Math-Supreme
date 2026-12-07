# Bisection method for finding roots of continuous functions
"""Bisection root-finding algorithm for continuous scalar functions."""
# pylint: disable=duplicate-code
from typing import Callable, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_ITER_LIMIT = 100000


def _validate_finite(value: Number, name: str) -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def bisection_method(
    func: Callable[[float], Number],
    a: Number,
    b: Number,
    tol: float = 1e-10,
    max_iter: int = 1000,
) -> float:
    """
    Find a root of func(x) = 0 on the interval [a, b] using the bisection
    method.

    Parameters:
    func (Callable[[float], Number]): Continuous scalar function.
    a (Number): Left endpoint of the bracketing interval.
    b (Number): Right endpoint of the bracketing interval.
    tol (float): Convergence tolerance (default: 1e-10).
    max_iter (int): Maximum number of iterations (default: 1000).

    Returns:
    float: Approximate root within [a, b].

    Examples:
    >>> round(bisection_method(lambda x: x * x - 2, 1, 2), 6)
    1.414214
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    left = _validate_finite(a, "a")
    right = _validate_finite(b, "b")
    if left >= right:
        raise ValueError("Interval endpoints must satisfy a < b.")

    tol_val = _validate_finite(tol, "tol")
    if tol_val <= 0:
        raise ValueError("tol must be positive.")

    if isinstance(max_iter, bool) or not isinstance(max_iter, int):
        raise TypeError("max_iter must be an integer.")
    if not 1 <= max_iter <= MAX_ITER_LIMIT:
        raise ValueError(
            f"max_iter must be between 1 and {MAX_ITER_LIMIT}."
        )

    fa = _validate_finite(func(left), "func(a)")
    if fa == 0.0:
        return left
    fb = _validate_finite(func(right), "func(b)")
    if fb == 0.0:
        return right

    if fa * fb > 0.0:
        raise ValueError(
            "func(a) and func(b) must have opposite signs to bracket a root."
        )

    for _ in range(max_iter):
        mid = 0.5 * (left + right)
        fmid = _validate_finite(func(mid), "func(mid)")
        if abs(fmid) <= tol_val or 0.5 * (right - left) <= tol_val:
            return mid
        if fa * fmid < 0.0:
            right = mid
            fb = fmid
        else:
            left = mid
            fa = fmid

    return 0.5 * (left + right)
