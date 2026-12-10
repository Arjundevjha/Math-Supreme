"""Inequalities package: linear, quadratic, and absolute-value solvers."""
# pylint: disable=invalid-name

from ._interval import Interval, format_solution_set, intersect_intervals
from .absolute_value_inequalities import solve_absolute_value_inequality
from .linear_inequalities import (
    solve_compound_linear_inequality,
    solve_linear_inequality,
)
from .quadratic_inequalities import solve_quadratic_inequality

__all__ = [
    "Interval",
    "format_solution_set",
    "intersect_intervals",
    "solve_absolute_value_inequality",
    "solve_compound_linear_inequality",
    "solve_linear_inequality",
    "solve_quadratic_inequality",
]
