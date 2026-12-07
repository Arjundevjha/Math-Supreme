# Newton-Raphson method for finding roots of differentiable functions
"""Newton-Raphson root-finding algorithm with optional finite differences."""
# pylint: disable=duplicate-code,too-many-arguments,too-many-positional-arguments
from typing import Callable, Optional, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_ITER_LIMIT = 100000


def _check_finite(value: Number, label: str) -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{label} must be a finite number.")
    return float(value)


def newton_raphson(
    func: Callable[[float], Number],
    x0: Number,
    derivative: Optional[Callable[[float], Number]] = None,
    tol: float = 1e-10,
    max_iter: int = 1000,
    step: float = 1e-7,
) -> float:
    """
    Find a root of func(x) = 0 starting from x0 using Newton-Raphson iteration.

    Parameters:
    func (Callable[[float], Number]): Target scalar function.
    x0 (Number): Initial guess.
    derivative (Optional[Callable[[float], Number]]): Analytical derivative
        func'(x). If None, central finite difference is used.
    tol (float): Convergence tolerance (default: 1e-10).
    max_iter (int): Maximum number of iterations (default: 1000).
    step (float): Step size for numerical derivative when derivative is None.

    Returns:
    float: Approximate root of func(x) = 0.

    Examples:
    >>> round(newton_raphson(lambda x: x * x - 9, 2.0), 6)
    3.0
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    if derivative is not None and not callable(derivative):
        raise TypeError("derivative must be callable when provided.")

    x = _check_finite(x0, "x0")
    tol_val = _check_finite(tol, "tol")
    step_val = _check_finite(step, "step")
    if tol_val <= 0 or step_val <= 0:
        raise ValueError("tol and step must be positive.")

    if isinstance(max_iter, bool) or not isinstance(max_iter, int):
        raise TypeError("max_iter must be an integer.")
    if not 1 <= max_iter <= MAX_ITER_LIMIT:
        raise ValueError(
            f"max_iter must be between 1 and {MAX_ITER_LIMIT}."
        )

    for _ in range(max_iter):
        fx = _check_finite(func(x), "func(x)")
        if abs(fx) <= tol_val:
            return x

        if derivative is not None:
            dfx = _check_finite(derivative(x), "derivative(x)")
        else:
            f_plus = _check_finite(func(x + step_val), "func(x + step)")
            f_minus = _check_finite(func(x - step_val), "func(x - step)")
            dfx = (f_plus - f_minus) / (2.0 * step_val)

        if abs(dfx) < 1e-15:
            raise ValueError(
                "Zero or near-zero derivative encountered in Newton-Raphson."
            )

        x_next = _check_finite(x - fx / dfx, "x_next")
        if abs(x_next - x) <= tol_val:
            return x_next
        x = x_next

    raise ValueError(
        f"Newton-Raphson did not converge within {max_iter} iterations."
    )
