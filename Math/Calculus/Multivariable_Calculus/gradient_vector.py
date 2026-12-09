# Gradient vector and Euclidean gradient magnitude
"""Gradient vector nabla f and its Euclidean norm."""
from typing import Callable, List, Sequence, Union

from Math.Calculus.Multivariable_Calculus.partial_derivatives import (
    _validate_multivar,
    _validate_step,
    partial_derivative,
)
from Math.Linear_Algebra.Vectors.magnitude import vector_magnitude

Number = Union[int, float]


def gradient_vector(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    step: Number = 1e-6,
) -> List[float]:
    """
    Compute the gradient vector nabla f(point).

    Parameters:
    func (Callable): Scalar multivariable function.
    point (Sequence[Number]): Evaluation point.
    step (Number): Positive finite-difference step size (default: 1e-6).

    Returns:
    List[float]: Gradient vector [df/dx_0, ..., df/dx_{n-1}].

    Examples:
    >>> g = gradient_vector(lambda p: p[0]**2 + p[1]**2, [3, 4])
    >>> [round(v, 4) for v in g]
    [6.0, 8.0]
    """
    base = _validate_multivar(func, point)
    h_val = _validate_step(step)
    return [
        partial_derivative(func, base, idx, step=h_val)
        for idx in range(len(base))
    ]


def gradient_magnitude(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    step: Number = 1e-6,
) -> float:
    """
    Compute the Euclidean magnitude ||nabla f(point)||.

    Parameters:
    func (Callable): Scalar multivariable function.
    point (Sequence[Number]): Evaluation point.
    step (Number): Positive finite-difference step size (default: 1e-6).

    Returns:
    float: Euclidean norm of the gradient vector.

    Examples:
    >>> round(gradient_magnitude(lambda p: p[0]**2 + p[1]**2, [3, 4]), 4)
    10.0
    """
    return vector_magnitude(gradient_vector(func, point, step=step))
