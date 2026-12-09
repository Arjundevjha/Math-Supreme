# Numerical gradient and gradient descent optimization algorithms
"""Numerical gradient, fixed-step gradient descent, and Armijo backtracking."""
from typing import Any, Callable, Dict, List, Optional, Sequence, Union

from Math.Linear_Algebra.Vectors.magnitude import (
    validate_vector,
    vector_magnitude,
)
from Math.utils.math_utils import (
    is_finite_number,
    validate_integer,
    validate_real_number,
)

Number = Union[int, float]
MAX_DIM = 500
MAX_GD_ITER = 100000
ARMIJO_C1 = 1e-4
ARMIJO_BETA = 0.5


def _validate_point(
    point: Sequence[Number], name: str = "point"
) -> List[float]:
    """Validate optimization point vector with dimension DoS limit."""
    vec = validate_vector(name, point)
    if len(vec) > MAX_DIM:
        raise ValueError(
            f"{name} dimension exceeds maximum limit of {MAX_DIM}."
        )
    return vec


def _eval_objective(
    func: Callable[[Sequence[float]], Number], point: List[float]
) -> float:
    """Evaluate scalar objective function and validate finite output."""
    try:
        raw = func(point)
    except OverflowError as exc:
        raise ValueError(
            "Objective evaluation overflowed float range."
        ) from exc
    return float(validate_real_number(raw, name="func(point)"))


def _resolve_gradient(
    func: Callable[[Sequence[float]], Number],
    grad_func: Optional[Callable[[Sequence[float]], Sequence[Number]]],
    point: List[float],
) -> List[float]:
    """Compute analytical or central-difference gradient at point."""
    if grad_func is None:
        return numerical_gradient(func, point)
    grad = validate_vector("grad_func(point)", grad_func(point))
    if len(grad) != len(point):
        raise ValueError("Gradient dimension must match point dimension.")
    return grad


def numerical_gradient(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    step: Number = 1e-6,
) -> List[float]:
    """
    Approximate the gradient of a scalar function via central differences.

    Parameters:
    func (Callable): Scalar function taking a list of floats.
    point (Sequence[Number]): Evaluation point vector.
    step (Number): Positive finite-difference step size (default: 1e-6).

    Returns:
    List[float]: Approximate gradient vector at point.

    Examples:
    >>> g = numerical_gradient(lambda p: p[0] ** 2 + 2 * p[1] ** 2, [3, 1])
    >>> [round(v, 4) for v in g]
    [6.0, 4.0]
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    base = _validate_point(point, "point")
    h_val = float(
        validate_real_number(
            step, name="step", min_value=0.0, allow_zero=False
        )
    )

    grad: List[float] = []
    for idx in range(len(base)):
        plus = list(base)
        minus = list(base)
        plus[idx] += h_val
        minus[idx] -= h_val
        f_plus = _eval_objective(func, plus)
        f_minus = _eval_objective(func, minus)
        grad.append((f_plus - f_minus) / (2.0 * h_val))
    return grad


def gradient_descent(
    func: Callable[[Sequence[float]], Number],
    initial_point: Sequence[Number],
    grad_func: Optional[Callable[[Sequence[float]], Sequence[Number]]] = None,
    learning_rate: Number = 0.1,
    max_iter: int = 10000,
) -> Dict[str, Any]:
    """
    Minimize a differentiable function using fixed-step gradient descent.

    Parameters:
    func (Callable): Scalar objective function.
    initial_point (Sequence[Number]): Starting point vector.
    grad_func (Optional[Callable]): Optional analytical gradient callable.
    learning_rate (Number): Positive fixed step size (default: 0.1).
    max_iter (int): Maximum iterations (1 <= max_iter <= 100000).

    Returns:
    Dict[str, Any]: point, value, iterations, converged, and grad_norm.

    Examples:
    >>> res = gradient_descent(lambda p: (p[0] - 2) ** 2, [0.0],
    ... learning_rate=0.2)
    >>> round(res["point"][0], 4)
    2.0
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    if grad_func is not None and not callable(grad_func):
        raise TypeError("grad_func must be callable or None.")
    point = _validate_point(initial_point, "initial_point")
    lr_val = float(
        validate_real_number(
            learning_rate,
            name="learning_rate",
            min_value=0.0,
            allow_zero=False,
        )
    )
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=MAX_GD_ITER
    )

    tol = 1e-8
    completed = 0
    for step_idx in range(1, iters + 1):
        grad = _resolve_gradient(func, grad_func, point)
        g_norm = vector_magnitude(grad)
        if g_norm <= tol:
            return {
                "point": point,
                "value": _eval_objective(func, point),
                "iterations": completed,
                "converged": True,
                "grad_norm": g_norm,
            }
        next_pt = [x_i - lr_val * g_i for x_i, g_i in zip(point, grad)]
        if not all(is_finite_number(val) for val in next_pt):
            raise ValueError("Gradient descent diverged to non-finite values.")
        _ = _eval_objective(func, next_pt)
        point = next_pt
        completed = step_idx

    grad = _resolve_gradient(func, grad_func, point)
    g_norm = vector_magnitude(grad)
    return {
        "point": point,
        "value": _eval_objective(func, point),
        "iterations": completed,
        "converged": g_norm <= tol,
        "grad_norm": g_norm,
    }


def _armijo_step(
    func: Callable[[Sequence[float]], Number],
    point: List[float],
    f_val: float,
    grad: List[float],
) -> Sequence[Any]:
    """Find an Armijo step returning (accepted, next_pt, next_val)."""
    g_sq = sum(g_i * g_i for g_i in grad)
    alpha = 1.0
    for _ in range(60):
        cand = [x_i - alpha * g_i for x_i, g_i in zip(point, grad)]
        if all(is_finite_number(val) for val in cand):
            cand_val = _eval_objective(func, cand)
            if cand_val <= f_val - ARMIJO_C1 * alpha * g_sq:
                return True, cand, cand_val
        alpha *= ARMIJO_BETA
    return False, point, f_val


def gradient_descent_backtracking(
    func: Callable[[Sequence[float]], Number],
    initial_point: Sequence[Number],
    grad_func: Optional[Callable[[Sequence[float]], Sequence[Number]]] = None,
    max_iter: int = 5000,
    tol: Number = 1e-8,
) -> Dict[str, Any]:
    """
    Minimize a differentiable function using Armijo backtracking line search.

    Parameters:
    func (Callable): Scalar objective function.
    initial_point (Sequence[Number]): Starting point vector.
    grad_func (Optional[Callable]): Optional analytical gradient callable.
    max_iter (int): Maximum iterations (1 <= max_iter <= 100000).
    tol (Number): Positive gradient norm stopping tolerance (default: 1e-8).

    Returns:
    Dict[str, Any]: point, value, iterations, converged, and grad_norm.

    Examples:
    >>> f = lambda p: p[0] ** 2 + p[1] ** 2
    >>> res = gradient_descent_backtracking(f, [3, -4])
    >>> [round(v, 5) + 0.0 for v in res["point"]]
    [0.0, 0.0]
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    if grad_func is not None and not callable(grad_func):
        raise TypeError("grad_func must be callable or None.")
    point = _validate_point(initial_point, "initial_point")
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=MAX_GD_ITER
    )
    tol_val = float(
        validate_real_number(tol, name="tol", min_value=0.0, allow_zero=False)
    )

    f_val = _eval_objective(func, point)
    completed = 0
    for step_idx in range(1, iters + 1):
        grad = _resolve_gradient(func, grad_func, point)
        g_norm = vector_magnitude(grad)
        if g_norm <= tol_val:
            return {
                "point": point,
                "value": f_val,
                "iterations": completed,
                "converged": True,
                "grad_norm": g_norm,
            }
        accepted, point, f_val = _armijo_step(func, point, f_val, grad)
        if not accepted:
            break
        completed = step_idx

    grad = _resolve_gradient(func, grad_func, point)
    g_norm = vector_magnitude(grad)
    return {
        "point": point,
        "value": f_val,
        "iterations": completed,
        "converged": g_norm <= tol_val,
        "grad_norm": g_norm,
    }
