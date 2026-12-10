"""Absolute-value linear inequality solver ``|a*x + b| <op> rhs``."""
from typing import List

from Math.utils.math_utils import NEG_INF, POS_INF

from ._interval import (
    Interval,
    all_reals,
    compare_values,
    normalize_zero,
    validate_linear_params,
)
from .linear_inequalities import (
    solve_compound_linear_inequality,
    solve_linear_inequality,
)


def _solve_zero_rhs(a_val: float, b_val: float, op: str) -> List[Interval]:
    """Solve ``|a*x + b| <op> 0`` for non-zero ``a``."""
    zero_pt = normalize_zero(-b_val / a_val)
    if op == "<":
        return []
    if op == "<=":
        return [Interval(zero_pt, zero_pt, True, True)]
    if op == ">":
        return [
            Interval(NEG_INF, zero_pt, False, False),
            Interval(zero_pt, POS_INF, False, False),
        ]
    return all_reals()


def solve_absolute_value_inequality(
    a: float, b: float, operator: str, rhs: float
) -> List[Interval]:
    """
    Solve ``|a * x + b| <operator> rhs`` over the real numbers.

    Parameters:
    a (float): Linear coefficient inside absolute value.
    b (float): Constant offset inside absolute value.
    operator (str): One of ``'<'``, ``'<='``, ``'>'``, ``'>='``.
    rhs (float): Right-hand side constant.

    Returns:
    List[Interval]: Sorted disjoint intervals satisfying the inequality.

    Examples:
    >>> solve_absolute_value_inequality(2, -4, "<=", 6)
    [Interval(lower=-1.0, upper=5.0, lower_inclusive=True, upper_inclusive=True)]
    """
    a_val, b_val, op, rhs_val = validate_linear_params(a, b, operator, rhs)

    if a_val == 0.0:
        return all_reals() if compare_values(abs(b_val), op, rhs_val) else []
    if rhs_val < 0.0:
        return all_reals() if op in (">", ">=") else []
    if rhs_val == 0.0:
        return _solve_zero_rhs(a_val, b_val, op)

    if op in ("<", "<="):
        lower_op = ">" if op == "<" else ">="
        return solve_compound_linear_inequality(
            [(a_val, b_val, lower_op, -rhs_val), (a_val, b_val, op, rhs_val)]
        )

    left_op = "<" if op == ">" else "<="
    combined = solve_linear_inequality(
        a_val, b_val, left_op, rhs=-rhs_val
    ) + solve_linear_inequality(a_val, b_val, op, rhs=rhs_val)
    combined.sort(key=lambda iv: (iv.lower, iv.upper))
    return combined
