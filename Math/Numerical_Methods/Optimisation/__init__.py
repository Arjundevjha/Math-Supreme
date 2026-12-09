# Numerical Optimisation package
"""Gradient descent, Armijo backtracking, golden search, and extrema finder."""
# pylint: disable=invalid-name

from .extrema_finder import find_local_extrema, golden_section_search
from .gradient_descent import (
    gradient_descent,
    gradient_descent_backtracking,
    numerical_gradient,
)

__all__ = [
    "find_local_extrema",
    "golden_section_search",
    "gradient_descent",
    "gradient_descent_backtracking",
    "numerical_gradient",
]
