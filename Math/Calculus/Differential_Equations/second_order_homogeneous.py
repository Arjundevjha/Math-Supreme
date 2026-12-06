# Second-order linear homogeneous ODE solver with constant coefficients
"""Characteristic roots and IVP solver for a*y'' + b*y' + c*y = 0."""
from typing import Tuple, Union

from Math.Calculus.Differential_Equations.first_order_ode import (
    Number,
    safe_exp,
    validate_real_param,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine

RootsResult = Tuple[
    str,
    Union[Tuple[float, float], Tuple[float], Tuple[complex, complex]],
]


def characteristic_roots(
    a: Number, b: Number, c: Number
) -> RootsResult:
    """
    Compute the characteristic roots of a*r^2 + b*r + c = 0.

    Parameters:
    a (Number): Coefficient of y'' (must be non-zero).
    b (Number): Coefficient of y'.
    c (Number): Coefficient of y.

    Returns:
    RootsResult: Tuple (classification, roots) where classification is one
        of "distinct_real", "repeated_real", or "complex_conjugate".

    Examples:
    >>> characteristic_roots(1, -3, 2)
    ('distinct_real', (2.0, 1.0))
    """
    a_val = validate_real_param(a, "a")
    if a_val == 0.0:
        raise ValueError("Coefficient 'a' must be non-zero.")
    b_val = validate_real_param(b, "b")
    c_val = validate_real_param(c, "c")

    discriminant = b_val * b_val - 4.0 * a_val * c_val
    denom = 2.0 * a_val

    if discriminant > 0.0:
        sqrt_d = discriminant ** 0.5
        r1 = (-b_val + sqrt_d) / denom
        r2 = (-b_val - sqrt_d) / denom
        return ("distinct_real", (r1, r2))

    if discriminant == 0.0:
        root = -b_val / denom
        return ("repeated_real", (root,))

    alpha = -b_val / denom
    beta = ((-discriminant) ** 0.5) / abs(denom)
    return (
        "complex_conjugate",
        (complex(alpha, beta), complex(alpha, -beta)),
    )


def _eval_distinct_real(
    roots: Tuple[float, float], y0_val: float, dy0_val: float, x_val: float
) -> float:
    """Evaluate distinct-real-roots IVP solution."""
    r1, r2 = roots
    c2 = (dy0_val - r1 * y0_val) / (r2 - r1)
    c1 = y0_val - c2
    return c1 * safe_exp(r1 * x_val) + c2 * safe_exp(r2 * x_val)


def _eval_complex_conjugate(
    root: complex, y0_val: float, dy0_val: float, x_val: float
) -> float:
    """Evaluate complex-conjugate-roots IVP solution."""
    alpha = root.real
    beta = root.imag
    c1 = y0_val
    c2 = (dy0_val - alpha * y0_val) / beta
    return safe_exp(alpha * x_val) * (
        c1 * cosine(beta * x_val) + c2 * sine(beta * x_val)
    )


# pylint: disable=too-many-arguments,too-many-positional-arguments
def solve_second_order_homogeneous(
    a: Number,
    b: Number,
    c: Number,
    y0: Number,
    dy0: Number,
    x: Number,
) -> float:
    """
    Evaluate the exact IVP solution of a*y'' + b*y' + c*y = 0 at point x
    subject to y(0) = y0 and y'(0) = dy0.

    Parameters:
    a (Number): Coefficient of y'' (must be non-zero).
    b (Number): Coefficient of y'.
    c (Number): Coefficient of y.
    y0 (Number): Initial value y(0).
    dy0 (Number): Initial derivative y'(0).
    x (Number): Evaluation point.

    Returns:
    float: Solution value y(x).

    Examples:
    >>> round(solve_second_order_homogeneous(1, 0, 1, 1, 0, 0), 6)
    1.0
    """
    y0_val = validate_real_param(y0, "y0")
    dy0_val = validate_real_param(dy0, "dy0")
    x_val = validate_real_param(x, "x")
    kind, roots = characteristic_roots(a, b, c)

    if kind == "distinct_real":
        return _eval_distinct_real(
            (float(roots[0]), float(roots[1])), y0_val, dy0_val, x_val
        )

    if kind == "repeated_real":
        root = float(roots[0])
        return (y0_val + (dy0_val - root * y0_val) * x_val) * safe_exp(
            root * x_val
        )

    return _eval_complex_conjugate(
        complex(roots[0]), y0_val, dy0_val, x_val
    )
