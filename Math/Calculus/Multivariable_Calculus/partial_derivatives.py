# Partial derivatives, mixed partials, and Hessian matrix
"""Numerical partial derivatives, mixed partials, and Hessian matrices."""
from typing import Callable, List, Sequence, Union

from Math.Linear_Algebra.Vectors.magnitude import validate_vector
from Math.utils.math_utils import (
    evaluate_real_callable,
    validate_integer,
    validate_real_number,
)

Number = Union[int, float]
MAX_DIM = 50


def _validate_multivar(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
) -> List[float]:
    """Validate scalar multivariable callable and evaluation point."""
    if not callable(func):
        raise TypeError("func must be callable.")
    vec = validate_vector("point", point)
    if len(vec) > MAX_DIM:
        raise ValueError(
            f"point dimension exceeds maximum limit of {MAX_DIM}."
        )
    return vec


def _eval_fn(
    func: Callable[[Sequence[float]], Number], point: List[float]
) -> float:
    """Evaluate scalar callable and validate finite numeric result."""
    return evaluate_real_callable(func, point, name="func(point)")


def _validate_step(step: Number) -> float:
    """Validate positive finite differentiation step size."""
    return float(
        validate_real_number(
            step, name="step", min_value=0.0, allow_zero=False
        )
    )


def partial_derivative(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    var_index: int,
    step: Number = 1e-6,
) -> float:
    """
    Compute the first partial derivative df/dx_i using central difference.

    Parameters:
    func (Callable): Scalar function of a coordinate vector.
    point (Sequence[Number]): Evaluation point.
    var_index (int): Coordinate index (0 <= var_index < len(point)).
    step (Number): Positive step size (default: 1e-6).

    Returns:
    float: Approximate first partial derivative at point.

    Examples:
    >>> round(partial_derivative(lambda p: p[0]**2 + 3*p[1], [2, 5], 0), 4)
    4.0
    """
    base = _validate_multivar(func, point)
    idx = validate_integer(
        var_index, name="var_index", min_value=0, max_value=len(base) - 1
    )
    h_val = _validate_step(step)

    plus = list(base)
    minus = list(base)
    plus[idx] += h_val
    minus[idx] -= h_val
    return (_eval_fn(func, plus) - _eval_fn(func, minus)) / (2.0 * h_val)


def second_partial_derivative(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    var_i: int,
    var_j: int,
    step: Number = 1e-4,
) -> float:
    """
    Compute the second partial derivative d^2 f / (dx_i dx_j).

    Parameters:
    func (Callable): Scalar function of a coordinate vector.
    point (Sequence[Number]): Evaluation point.
    var_i (int): First variable index.
    var_j (int): Second variable index.
    step (Number): Positive step size (default: 1e-4).

    Returns:
    float: Approximate second partial derivative at point.

    Examples:
    >>> round(second_partial_derivative(lambda p: p[0]*p[1], [2, 3], 0, 1), 4)
    1.0
    """
    base = _validate_multivar(func, point)
    idx_i = validate_integer(
        var_i, name="var_i", min_value=0, max_value=len(base) - 1
    )
    idx_j = validate_integer(
        var_j, name="var_j", min_value=0, max_value=len(base) - 1
    )
    h_val = _validate_step(step)

    if idx_i == idx_j:
        plus, minus = list(base), list(base)
        plus[idx_i] += h_val
        minus[idx_i] -= h_val
        return (
            _eval_fn(func, plus)
            - 2.0 * _eval_fn(func, base)
            + _eval_fn(func, minus)
        ) / (h_val * h_val)

    pp, pm, mp, mm = list(base), list(base), list(base), list(base)
    pp[idx_i] += h_val
    pp[idx_j] += h_val
    pm[idx_i] += h_val
    pm[idx_j] -= h_val
    mp[idx_i] -= h_val
    mp[idx_j] += h_val
    mm[idx_i] -= h_val
    mm[idx_j] -= h_val
    return (
        _eval_fn(func, pp)
        - _eval_fn(func, pm)
        - _eval_fn(func, mp)
        + _eval_fn(func, mm)
    ) / (4.0 * h_val * h_val)


def hessian_matrix(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    step: Number = 1e-4,
) -> List[List[float]]:
    """
    Compute the symmetric n x n Hessian matrix of second partial derivatives.

    Parameters:
    func (Callable): Scalar function of a coordinate vector.
    point (Sequence[Number]): Evaluation point.
    step (Number): Positive step size (default: 1e-4).

    Returns:
    List[List[float]]: Symmetric n x n Hessian matrix.

    Examples:
    >>> h = hessian_matrix(lambda p: p[0]**2 + 2*p[1]**2, [1, 1])
    >>> [[round(v, 2) for v in row] for row in h]
    [[2.0, 0.0], [0.0, 4.0]]
    """
    base = _validate_multivar(func, point)
    h_val = _validate_step(step)
    dim = len(base)
    hess = [[0.0] * dim for _ in range(dim)]

    for i_idx in range(dim):
        hess[i_idx][i_idx] = second_partial_derivative(
            func, base, i_idx, i_idx, step=h_val
        )
        for j_idx in range(i_idx + 1, dim):
            val = second_partial_derivative(
                func, base, i_idx, j_idx, step=h_val
            )
            hess[i_idx][j_idx] = val
            hess[j_idx][i_idx] = val
    return hess
