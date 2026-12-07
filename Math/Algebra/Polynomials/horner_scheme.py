# Horner's scheme for polynomial evaluation, synthetic division, and derivative
"""Horner's scheme for polynomial evaluation and synthetic division."""
from typing import List, Sequence, Tuple, Union

from Math.Algebra.Polynomials.polynomial import (
    trim_polynomial,
    validate_polynomial,
)
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]


def _validate_scalar(x: Number, name: str = "x") -> float:
    """Validate that a scalar argument is a finite int or float."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < x < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(x)


def horner_evaluate(poly: Sequence[Number], x: Number) -> float:
    """
    Evaluate a polynomial P(x) = sum(c_i * x^i) using Horner's scheme.

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn].
    x (Number): Point at which to evaluate the polynomial.

    Returns:
    float: The evaluated value P(x).

    Examples:
    >>> horner_evaluate([1, 2, 3], 2)
    17.0
    """
    coeffs = validate_polynomial(poly)
    x_val = _validate_scalar(x, "x")

    result = 0.0
    for coeff in reversed(coeffs):
        result = result * x_val + coeff
    return float(result)


def horner_divide(
    poly: Sequence[Number], root: Number
) -> Tuple[List[float], float]:
    """
    Divide polynomial P(x) by (x - root) using synthetic division.

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn].
    root (Number): Root value r in the linear divisor (x - r).

    Returns:
    Tuple[List[float], float]: Tuple (quotient_coeffs, remainder) where
        quotient_coeffs is a dense list [q0, q1, ...] and remainder is P(r).

    Examples:
    >>> horner_divide([-6, 11, -6, 1], 1)
    ([6.0, -5.0, 1.0], 0.0)
    """
    coeffs = trim_polynomial(poly)
    r_val = _validate_scalar(root, "root")

    if not coeffs:
        return [], 0.0
    if len(coeffs) == 1:
        return [], float(coeffs[0])

    # Process from highest degree down to c0
    acc = float(coeffs[-1])
    quotient_rev: List[float] = [acc]
    for coeff in reversed(coeffs[1:-1]):
        acc = acc * r_val + coeff
        quotient_rev.append(acc)

    remainder = acc * r_val + coeffs[0]
    quotient = list(reversed(quotient_rev))
    return quotient, float(remainder)


def horner_eval_with_derivative(
    poly: Sequence[Number], x: Number
) -> Tuple[float, float]:
    """
    Evaluate both P(x) and P'(x) simultaneously using extended Horner's method.

    Parameters:
    poly (Sequence[Number]): Dense coefficient list [c0, c1, ..., cn].
    x (Number): Point at which to evaluate P(x) and P'(x).

    Returns:
    Tuple[float, float]: Tuple (P(x), P'(x)).

    Examples:
    >>> horner_eval_with_derivative([1, 2, 3], 2)
    (17.0, 14.0)
    """
    coeffs = validate_polynomial(poly)
    x_val = _validate_scalar(x, "x")

    val = 0.0
    deriv = 0.0
    for coeff in reversed(coeffs):
        deriv = deriv * x_val + val
        val = val * x_val + coeff
    return float(val), float(deriv)
