# Directional derivative D_u f = nabla f . u_hat
"""Directional derivative of a scalar multivariable function."""
from typing import Callable, Sequence, Union

from Math.Calculus.Multivariable_Calculus.gradient_vector import (
    gradient_vector,
)
from Math.Linear_Algebra.Vectors.dot_product import dot_product
from Math.Linear_Algebra.Vectors.magnitude import (
    validate_vector,
    vector_magnitude,
)

Number = Union[int, float]


def directional_derivative(
    func: Callable[[Sequence[float]], Number],
    point: Sequence[Number],
    direction: Sequence[Number],
    step: Number = 1e-6,
) -> float:
    """
    Compute the directional derivative D_u f(point) along unit direction.

    Parameters:
    func (Callable): Scalar multivariable function.
    point (Sequence[Number]): Evaluation point.
    direction (Sequence[Number]): Non-zero direction vector.
    step (Number): Positive finite-difference step size (default: 1e-6).

    Returns:
    float: Rate of change in the normalized direction.

    Examples:
    >>> f = lambda p: p[0]**2 + p[1]**2
    >>> round(directional_derivative(f, [3, 4], [3, 4]), 4)
    10.0
    """
    grad = gradient_vector(func, point, step=step)
    dir_vec = validate_vector("direction", direction)
    if len(dir_vec) != len(grad):
        raise ValueError("direction dimension must match point dimension.")
    norm = vector_magnitude(dir_vec)
    if norm == 0.0:
        raise ValueError("direction vector must be non-zero.")
    unit_dir = [comp / norm for comp in dir_vec]
    return dot_product(grad, unit_dir)
