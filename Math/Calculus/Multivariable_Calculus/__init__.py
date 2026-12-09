# Multivariable Calculus package
"""Partials, gradients, directional derivatives, div/curl, double integrals."""
# pylint: disable=invalid-name

from .directional_derivative import directional_derivative
from .divergence_and_curl import curl_3d, divergence
from .double_integral_eval import (
    double_integral_general,
    double_integral_rectangular,
)
from .gradient_vector import gradient_magnitude, gradient_vector
from .lagrange_multipliers import solve_lagrange_multiplier
from .partial_derivatives import (
    hessian_matrix,
    partial_derivative,
    second_partial_derivative,
)

__all__ = [
    "curl_3d",
    "directional_derivative",
    "divergence",
    "double_integral_general",
    "double_integral_rectangular",
    "gradient_magnitude",
    "gradient_vector",
    "hessian_matrix",
    "partial_derivative",
    "second_partial_derivative",
    "solve_lagrange_multiplier",
]
