# Numerical integration using Simpson's 1/3 and 3/8 rules
"""Composite Simpson's 1/3 and 3/8 numerical integration rules."""
# pylint: disable=duplicate-code
from typing import Callable, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_SUBINTERVALS = 1000000


def _validate_real(value: Number, name: str) -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def _validate_simpson_inputs(
    func: Callable[[float], Number],
    a: Number,
    b: Number,
    n: int,
    divisor: int,
) -> tuple:
    """Validate common inputs for composite Simpson integration rules."""
    if not callable(func):
        raise TypeError("func must be callable.")
    lower = _validate_real(a, "a")
    upper = _validate_real(b, "b")

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if not 1 <= n <= MAX_SUBINTERVALS:
        raise ValueError(f"n must be between 1 and {MAX_SUBINTERVALS}.")
    if n % divisor != 0:
        raise ValueError(f"n must be a positive multiple of {divisor}.")
    return lower, upper


def simpson_rule(
    func: Callable[[float], Number],
    a: Number,
    b: Number,
    n: int = 1000,
) -> float:
    """
    Approximate the definite integral of func(x) over [a, b] using the
    composite Simpson's 1/3 rule (requires even n).

    Parameters:
    func (Callable[[float], Number]): Integrand function.
    a (Number): Lower limit of integration.
    b (Number): Upper limit of integration.
    n (int): Positive even number of subintervals (default: 1000).

    Returns:
    float: Approximate value of the definite integral.

    Examples:
    >>> round(simpson_rule(lambda x: x ** 3, 0, 2, n=100), 6)
    4.0
    """
    lower, upper = _validate_simpson_inputs(func, a, b, n, 2)
    if lower == upper:
        return 0.0

    h = (upper - lower) / n
    total = (
        _validate_real(func(lower), "func(a)")
        + _validate_real(func(upper), "func(b)")
    )
    for i in range(1, n):
        weight = 4.0 if i % 2 == 1 else 2.0
        total += weight * _validate_real(func(lower + i * h), "func(x)")
    return total * h / 3.0


def simpson_three_eighths(
    func: Callable[[float], Number],
    a: Number,
    b: Number,
    n: int = 999,
) -> float:
    """
    Approximate the definite integral of func(x) over [a, b] using the
    composite Simpson's 3/8 rule (requires n divisible by 3).

    Parameters:
    func (Callable[[float], Number]): Integrand function.
    a (Number): Lower limit of integration.
    b (Number): Upper limit of integration.
    n (int): Positive multiple of 3 subintervals (default: 999).

    Returns:
    float: Approximate value of the definite integral.

    Examples:
    >>> round(simpson_three_eighths(lambda x: x ** 3, 0, 2, n=99), 6)
    4.0
    """
    lower, upper = _validate_simpson_inputs(func, a, b, n, 3)
    if lower == upper:
        return 0.0

    h = (upper - lower) / n
    total = (
        _validate_real(func(lower), "func(a)")
        + _validate_real(func(upper), "func(b)")
    )
    for i in range(1, n):
        weight = 2.0 if i % 3 == 0 else 3.0
        total += weight * _validate_real(func(lower + i * h), "func(x)")
    return total * 3.0 * h / 8.0
