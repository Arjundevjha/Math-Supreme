"""Linear and compound linear inequality solvers."""
from typing import List, Sequence, Tuple

from Math.utils.math_utils import NEG_INF, POS_INF, is_finite_number

from ._interval import (
    FLIP_OPERATOR,
    Interval,
    all_reals,
    compare_values,
    intersect_interval_lists,
    normalize_zero,
    validate_linear_params,
)

MAX_COMPOUND_INEQUALITIES = 1000


def solve_linear_inequality(
    a: float, b: float, operator: str, rhs: float = 0.0
) -> List[Interval]:
    """
    Solve ``a * x + b <operator> rhs`` over the real numbers.

    Parameters:
    a (float): Linear coefficient of ``x``.
    b (float): Constant offset term.
    operator (str): One of ``'<'``, ``'<='``, ``'>'``, ``'>='``.
    rhs (float): Right-hand side constant (default: ``0.0``).

    Returns:
    List[Interval]: Solution set as sorted intervals (empty list if infeasible).

    Examples:
    >>> solve_linear_inequality(2, -4, "<")
    [Interval(lower=-inf, upper=2.0, lower_inclusive=False, upper_inclusive=False)]
    """
    a_val, b_val, op, rhs_val = validate_linear_params(a, b, operator, rhs)

    if a_val == 0.0:
        return all_reals() if compare_values(b_val, op, rhs_val) else []

    bound = (rhs_val - b_val) / a_val
    if not is_finite_number(bound):
        raise ValueError("Computed boundary exceeds finite float range.")
    bound = normalize_zero(bound)

    if a_val < 0.0:
        op = FLIP_OPERATOR[op]

    if op == "<":
        return [Interval(NEG_INF, bound, False, False)]
    if op == "<=":
        return [Interval(NEG_INF, bound, False, True)]
    if op == ">":
        return [Interval(bound, POS_INF, False, False)]
    return [Interval(bound, POS_INF, True, False)]


def solve_compound_linear_inequality(
    inequalities: Sequence[Tuple[float, float, str, float]],
) -> List[Interval]:
    """
    Solve a conjunction (AND) of linear inequalities ``a_i*x + b_i op_i rhs_i``.

    Parameters:
    inequalities (Sequence[Tuple[float, float, str, float]]): Non-empty
        sequence of ``(a, b, operator, rhs)`` tuples.

    Returns:
    List[Interval]: Intersection of all individual solution intervals.

    Examples:
    >>> solve_compound_linear_inequality([(2, -2, ">=", 0), (-1, 5, ">", 0)])
    [Interval(lower=1.0, upper=5.0, lower_inclusive=True, upper_inclusive=False)]
    """
    if not isinstance(inequalities, (list, tuple)):
        raise TypeError("inequalities must be a list or tuple.")
    if not inequalities:
        raise ValueError("inequalities must not be empty.")
    if len(inequalities) > MAX_COMPOUND_INEQUALITIES:
        raise ValueError(
            f"inequalities exceeds max length of {MAX_COMPOUND_INEQUALITIES}."
        )

    current = all_reals()
    for idx, item in enumerate(inequalities):
        if not isinstance(item, (list, tuple)) or len(item) != 4:
            raise ValueError(
                f"inequalities[{idx}] must be a 4-tuple (a, b, operator, rhs)."
            )
        a_val, b_val, op, rhs_val = item
        sol = solve_linear_inequality(a_val, b_val, op, rhs=rhs_val)
        current = intersect_interval_lists(current, sol)
        if not current:
            return []
    return current
