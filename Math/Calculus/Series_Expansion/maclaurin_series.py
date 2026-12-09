# Maclaurin series expansions for standard elementary functions
"""Maclaurin polynomial and series expansions without stdlib math."""
from typing import Sequence, Union

from Math.utils.math_utils import (
    factorial,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_TERMS = 1000


def maclaurin_polynomial(
    derivatives_at_zero: Sequence[Number], x: Number
) -> float:
    """
    Evaluate a Maclaurin polynomial sum_{k=0}^{n} (f^(k)(0) / k!) * x^k.

    Parameters:
    derivatives_at_zero (Sequence[Number]): Values [f(0), f'(0), ...].
    x (Number): Evaluation point.

    Returns:
    float: Polynomial approximation at x.

    Examples:
    >>> maclaurin_polynomial([1, 1, 1], 2)
    5.0
    """
    derivs = validate_numeric_sequence(
        derivatives_at_zero,
        name="derivatives_at_zero",
        min_length=1,
        max_length=MAX_TERMS,
    )
    x_val = float(validate_real_number(x, name="x"))

    total = 0.0
    x_pow = 1.0
    for idx, coeff in enumerate(derivs):
        total += (float(coeff) / factorial(idx)) * x_pow
        x_pow *= x_val
    return total


def maclaurin_exp(x: Number, terms: int = 20) -> float:
    """
    Approximate e^x using the first `terms` terms of its Maclaurin series.

    Parameters:
    x (Number): Evaluation point.
    terms (int): Number of series terms (1 <= terms <= 1000, default: 20).

    Returns:
    float: Maclaurin approximation of e^x.

    Examples:
    >>> round(maclaurin_exp(1.0, terms=20), 6)
    2.718282
    """
    x_val = float(
        validate_real_number(x, name="x", min_value=-100.0, max_value=100.0)
    )
    n_terms = validate_integer(
        terms, name="terms", min_value=1, max_value=MAX_TERMS
    )
    term = 1.0
    total = 1.0
    for idx in range(1, n_terms):
        term *= x_val / idx
        total += term
    return total


def maclaurin_sin(x: Number, terms: int = 15) -> float:
    """
    Approximate sin(x) using the first `terms` non-zero Maclaurin terms.

    Parameters:
    x (Number): Angle in radians.
    terms (int): Number of non-zero terms (1 <= terms <= 1000, default: 15).

    Returns:
    float: Maclaurin approximation of sin(x).

    Examples:
    >>> maclaurin_sin(0.0)
    0.0
    """
    x_val = float(
        validate_real_number(x, name="x", min_value=-50.0, max_value=50.0)
    )
    n_terms = validate_integer(
        terms, name="terms", min_value=1, max_value=MAX_TERMS
    )
    x_sq = x_val * x_val
    term = x_val
    total = term
    for idx in range(1, n_terms):
        denom = (2 * idx) * (2 * idx + 1)
        term *= -x_sq / denom
        total += term
    return total


def maclaurin_cos(x: Number, terms: int = 15) -> float:
    """
    Approximate cos(x) using the first `terms` non-zero Maclaurin terms.

    Parameters:
    x (Number): Angle in radians.
    terms (int): Number of non-zero terms (1 <= terms <= 1000, default: 15).

    Returns:
    float: Maclaurin approximation of cos(x).

    Examples:
    >>> maclaurin_cos(0.0)
    1.0
    """
    x_val = float(
        validate_real_number(x, name="x", min_value=-50.0, max_value=50.0)
    )
    n_terms = validate_integer(
        terms, name="terms", min_value=1, max_value=MAX_TERMS
    )
    x_sq = x_val * x_val
    term = 1.0
    total = 1.0
    for idx in range(1, n_terms):
        denom = (2 * idx - 1) * (2 * idx)
        term *= -x_sq / denom
        total += term
    return total


def maclaurin_ln_one_plus_x(x: Number, terms: int = 50) -> float:
    """
    Approximate ln(1 + x) on (-1, 1] using its Maclaurin series.

    Parameters:
    x (Number): Evaluation point in (-1.0, 1.0].
    terms (int): Number of series terms (1 <= terms <= 1000, default: 50).

    Returns:
    float: Maclaurin approximation of ln(1 + x).

    Examples:
    >>> maclaurin_ln_one_plus_x(0.0)
    0.0
    """
    x_val = float(validate_real_number(x, name="x", max_value=1.0))
    if x_val <= -1.0:
        raise ValueError("x must be strictly greater than -1.0.")
    n_terms = validate_integer(
        terms, name="terms", min_value=1, max_value=MAX_TERMS
    )

    x_pow = x_val
    total = 0.0
    for idx in range(1, n_terms + 1):
        sign = 1.0 if idx % 2 == 1 else -1.0
        total += sign * x_pow / idx
        x_pow *= x_val
    return total
