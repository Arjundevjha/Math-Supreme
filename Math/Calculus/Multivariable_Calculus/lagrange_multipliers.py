# Constrained optimization via Newton-KKT Lagrange multipliers
"""Lagrange multiplier solver using Newton's method on the KKT system."""
from typing import Any, Callable, Dict, List, Sequence, Tuple, Union

from Math.Algebra.Systems_of_Equations.gaussian_elimination import (
    gaussian_elimination,
)
from Math.Calculus.Multivariable_Calculus.gradient_vector import (
    gradient_vector,
)
from Math.Calculus.Multivariable_Calculus.partial_derivatives import (
    _eval_fn,
    _validate_multivar,
    hessian_matrix,
)
from Math.Linear_Algebra.Vectors.magnitude import vector_magnitude
from Math.utils.math_utils import (
    is_finite_number,
    validate_integer,
    validate_real_number,
)

Number = Union[int, float]
MAX_KKT_ITER = 500


def _build_kkt_system(
    objective: Callable[[Sequence[float]], Number],
    constraint: Callable[[Sequence[float]], Number],
    point: List[float],
    lam: float,
) -> Tuple[List[List[float]], List[float], float]:
    """Build KKT Jacobian matrix, negated residual RHS, and residual norm."""
    grad_f = gradient_vector(objective, point)
    grad_g = gradient_vector(constraint, point)
    hess_f = hessian_matrix(objective, point)
    hess_g = hessian_matrix(constraint, point)
    g_val = _eval_fn(constraint, point)

    dim = len(point)
    residual = [
        grad_f[i] - lam * grad_g[i] for i in range(dim)
    ] + [g_val]
    res_norm = vector_magnitude(residual)

    kkt_mat: List[List[float]] = []
    for i in range(dim):
        row = [hess_f[i][j] - lam * hess_g[i][j] for j in range(dim)]
        row.append(-grad_g[i])
        kkt_mat.append(row)
    kkt_mat.append(grad_g + [0.0])
    return kkt_mat, [-val for val in residual], res_norm


def _kkt_newton_loop(
    objective: Callable[[Sequence[float]], Number],
    constraint: Callable[[Sequence[float]], Number],
    point: List[float],
    lam: float,
    iters: int,
) -> Tuple[List[float], float, int]:
    """Run Newton iterations on KKT system returning (point, lam, steps)."""
    dim = len(point)
    completed = 0
    for step in range(1, iters + 1):
        kkt_mat, rhs, res_norm = _build_kkt_system(
            objective, constraint, point, lam
        )
        if res_norm <= 1e-8:
            break
        delta = gaussian_elimination(kkt_mat, rhs)
        next_pt = [point[i] + delta[i] for i in range(dim)]
        next_lam = lam + delta[dim]
        if not all(is_finite_number(v) for v in next_pt) or not (
            is_finite_number(next_lam)
        ):
            raise ValueError("Lagrange solver diverged to non-finite values.")
        point, lam = next_pt, next_lam
        completed = step
    return point, lam, completed


def solve_lagrange_multiplier(
    objective: Callable[[Sequence[float]], Number],
    constraint: Callable[[Sequence[float]], Number],
    initial_point: Sequence[Number],
    initial_lambda: Number = 1.0,
    max_iter: int = 50,
) -> Dict[str, Any]:
    """
    Solve a single equality-constrained problem via KKT Lagrange multipliers.

    Finds stationary points of L(x, lam) = objective(x) - lam * constraint(x).

    Parameters:
    objective (Callable): Objective scalar function f(x).
    constraint (Callable): Equality constraint g(x) = 0.
    initial_point (Sequence[Number]): Initial guess x_0.
    initial_lambda (Number): Initial multiplier guess (default: 1.0).
    max_iter (int): Maximum Newton iterations (1 <= max_iter <= 500).

    Returns:
    Dict[str, Any]: point, lambda, objective_value, constraint_value,
        iterations, and converged.

    Examples:
    >>> res = solve_lagrange_multiplier(
    ...     lambda p: p[0]**2 + p[1]**2, lambda p: p[0] + p[1] - 2, [0.5, 0.5]
    ... )
    >>> [round(v, 4) for v in res["point"]]
    [1.0, 1.0]
    """
    point = _validate_multivar(objective, initial_point)
    if not callable(constraint):
        raise TypeError("constraint must be callable.")
    lam = float(validate_real_number(initial_lambda, name="initial_lambda"))
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=MAX_KKT_ITER
    )
    point, lam, completed = _kkt_newton_loop(
        objective, constraint, point, lam, iters
    )
    _, _, final_norm = _build_kkt_system(objective, constraint, point, lam)
    return {
        "point": point,
        "lambda": lam,
        "objective_value": _eval_fn(objective, point),
        "constraint_value": _eval_fn(constraint, point),
        "iterations": completed,
        "converged": final_norm <= 1e-8,
    }
