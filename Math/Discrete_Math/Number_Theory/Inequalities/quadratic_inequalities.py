"""Quadratic inequality solver over the real numbers."""
from typing import List

from Math.utils.math_utils import NEG_INF, POS_INF

from ._interval import (
    FLIP_OPERATOR,
    Interval,
    all_reals,
    normalize_zero,
    validate_coeff,
    validate_linear_params,
)
from .linear_inequalities import solve_linear_inequality


def _solve_zero_discriminant(root: float, op: str) -> List[Interval]:
    """Return intervals for ``a*(x - root)^2 <op> 0`` with ``a > 0``."""
    if op == ">=":
        return all_reals()
    if op == ">":
        return [
            Interval(NEG_INF, root, False, False),
            Interval(root, POS_INF, False, False),
        ]
    if op == "<=":
        return [Interval(root, root, True, True)]
    return []


def _solve_two_roots(
    root_1: float, root_2: float, op: str
) -> List[Interval]:
    """Return intervals for ``a*(x - r1)*(x - r2) <op> 0`` with ``a > 0``."""
    inclusive = op in ("<=", ">=")
    if op in ("<", "<="):
        return [Interval(root_1, root_2, inclusive, inclusive)]
    return [
        Interval(NEG_INF, root_1, False, inclusive),
        Interval(root_2, POS_INF, inclusive, False),
    ]


def solve_quadratic_inequality(
    a: float, b: float, c: float, operator: str, rhs: float = 0.0
) -> List[Interval]:
    """
    Solve ``a * x^2 + b * x + c <operator> rhs`` over the real numbers.

    Delegates to :func:`solve_linear_inequality` when ``a == 0``.

    Parameters:
    a (float): Quadratic coefficient.
    b (float): Linear coefficient.
    c (float): Constant term.
    operator (str): One of ``'<'``, ``'<='``, ``'>'``, ``'>='``.
    rhs (float): Right-hand side constant (default: ``0.0``).

    Returns:
    List[Interval]: Sorted disjoint intervals satisfying the inequality.

    Examples:
    >>> solve_quadratic_inequality(1, -3, 2, "<")
    [Interval(lower=1.0, upper=2.0, lower_inclusive=False, upper_inclusive=False)]
    """
    a_val, b_val, op, rhs_val = validate_linear_params(a, b, operator, rhs)
    c_val = validate_coeff(c, "c")

    if a_val == 0.0:
        return solve_linear_inequality(b_val, c_val, op, rhs=rhs_val)

    c_net = c_val - rhs_val
    if a_val < 0.0:
        a_val, b_val, c_net = -a_val, -b_val, -c_net
        op = FLIP_OPERATOR[op]

    disc = b_val * b_val - 4.0 * a_val * c_net
    if disc < 0.0:
        return all_reals() if op in (">", ">=") else []
    if disc == 0.0:
        return _solve_zero_discriminant(
            normalize_zero(-b_val / (2.0 * a_val)), op
        )

    sqrt_disc = disc**0.5
    root_1 = normalize_zero((-b_val - sqrt_disc) / (2.0 * a_val))
    root_2 = normalize_zero((-b_val + sqrt_disc) / (2.0 * a_val))
    return _solve_two_roots(root_1, root_2, op)
