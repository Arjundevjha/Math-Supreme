# Numerical and exact polynomial implicit differentiation for F(x, y) = 0
"""Module for implicit differentiation of curves defined by F(x, y) = 0."""

from typing import Callable, Dict, Mapping, Tuple, Union

from Math.utils.math_utils import (
    validate_integer,
    validate_real_number,
)

Number = Union[int, float]
BivariatePoly = Dict[Tuple[int, int], float]
ImplicitCallable = Callable[[float, float], Number]

MAX_COORD = 1e100
MAX_POLY_TERMS = 10_000
MAX_POLY_EXPONENT = 1_000


def _eval_bivariate(
    func: ImplicitCallable, x: float, y: float
) -> float:
    """Evaluate a callable F(x, y) and validate a finite real result."""
    if not callable(func):
        raise TypeError("func must be a callable accepting (x, y).")
    try:
        raw = func(x, y)
    except OverflowError as exc:
        raise ValueError("func(x, y) overflowed float range.") from exc
    return float(validate_real_number(raw, name="func(x, y)"))


def _validate_point_and_step(
    x: Number, y: Number, step: Number, tol: Number
) -> Tuple[float, float, float, float]:
    """Validate (x, y), finite-difference step size, and zero tolerance."""
    vx = float(
        validate_real_number(
            x, name="x", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    vy = float(
        validate_real_number(
            y, name="y", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    vh = float(
        validate_real_number(
            step, name="step", min_value=0, max_value=1.0, allow_zero=False
        )
    )
    vtol = float(
        validate_real_number(tol, name="tol", min_value=0, max_value=1.0)
    )
    return vx, vy, vh, vtol


def implicit_derivative(
    func: ImplicitCallable,
    x: Number,
    y: Number,
    *,
    step: Number = 1e-6,
    tol: Number = 1e-12,
) -> float:
    """
    Compute dy/dx = -F_x(x, y) / F_y(x, y) for an implicit curve F(x, y) = 0.

    Uses central finite differences of order O(step^2) for F_x and F_y.

    Parameters:
    func (Callable[[float, float], Union[int, float]]): Implicit function
        F(x, y).
    x (Union[int, float]): X-coordinate of the evaluation point.
    y (Union[int, float]): Y-coordinate of the evaluation point.
    step (Union[int, float]): Finite-difference step size h (default: 1e-6).
    tol (Union[int, float]): Minimum |F_y| magnitude before raising a vertical
        tangent error (default: 1e-12).

    Returns:
    float: Approximate implicit derivative dy/dx at (x, y).

    Examples:
    >>> round(implicit_derivative(lambda x, y: x * x + y * y - 25, 3, 4), 6)
    -0.75
    """
    vx, vy, vh, vtol = _validate_point_and_step(x, y, step, tol)
    two_h = 2.0 * vh
    fx = (
        _eval_bivariate(func, vx + vh, vy) - _eval_bivariate(func, vx - vh, vy)
    ) / two_h
    fy = (
        _eval_bivariate(func, vx, vy + vh) - _eval_bivariate(func, vx, vy - vh)
    ) / two_h

    if abs(fy) <= vtol:
        raise ValueError(
            "Partial derivative dF/dy is zero (vertical tangent or singular "
            "point)."
        )
    return -fx / fy


def _second_order_partials(
    func: ImplicitCallable, vx: float, vy: float, vh: float
) -> Tuple[float, float, float, float, float]:
    """Compute central-difference (F_x, F_y, F_xx, F_yy, F_xy) at (vx, vy)."""
    f0 = _eval_bivariate(func, vx, vy)
    fxp = _eval_bivariate(func, vx + vh, vy)
    fxm = _eval_bivariate(func, vx - vh, vy)
    fyp = _eval_bivariate(func, vx, vy + vh)
    fym = _eval_bivariate(func, vx, vy - vh)

    h2 = vh * vh
    fx = (fxp - fxm) / (2.0 * vh)
    fy = (fyp - fym) / (2.0 * vh)
    fxx = (fxp - 2.0 * f0 + fxm) / h2
    fyy = (fyp - 2.0 * f0 + fym) / h2
    fxy = (
        _eval_bivariate(func, vx + vh, vy + vh)
        - _eval_bivariate(func, vx + vh, vy - vh)
        - _eval_bivariate(func, vx - vh, vy + vh)
        + _eval_bivariate(func, vx - vh, vy - vh)
    ) / (4.0 * h2)
    return fx, fy, fxx, fyy, fxy


def implicit_second_derivative(
    func: ImplicitCallable,
    x: Number,
    y: Number,
    *,
    step: Number = 1e-4,
    tol: Number = 1e-12,
) -> float:
    """
    Compute d^2y/dx^2 for an implicit curve F(x, y) = 0 at (x, y).

    Uses the identity:
        d^2y/dx^2 = -(F_xx * F_y^2 - 2 * F_xy * F_x * F_y + F_yy * F_x^2)
                    / F_y^3

    Parameters:
    func (Callable[[float, float], Union[int, float]]): Implicit function
        F(x, y).
    x (Union[int, float]): X-coordinate of the evaluation point.
    y (Union[int, float]): Y-coordinate of the evaluation point.
    step (Union[int, float]): Finite-difference step size h (default: 1e-4).
    tol (Union[int, float]): Minimum |F_y| magnitude (default: 1e-12).

    Returns:
    float: Approximate second implicit derivative d^2y/dx^2 at (x, y).

    Examples:
    >>> f = lambda x, y: x * x + y * y - 25
    >>> round(implicit_second_derivative(f, 3, 4), 6)
    -0.390625
    """
    vx, vy, vh, vtol = _validate_point_and_step(x, y, step, tol)
    fx, fy, fxx, fyy, fxy = _second_order_partials(func, vx, vy, vh)
    if abs(fy) <= vtol:
        raise ValueError(
            "Partial derivative dF/dy is zero (vertical tangent or singular "
            "point)."
        )
    numerator = fxx * (fy * fy) - 2.0 * fxy * fx * fy + fyy * (fx * fx)
    return -numerator / (fy * fy * fy)


def implicit_tangent_line(
    func: ImplicitCallable,
    x0: Number,
    y0: Number,
    *,
    step: Number = 1e-6,
    tol: Number = 1e-12,
) -> Tuple[float, float]:
    """
    Compute the tangent line y = m*x + b to F(x, y) = 0 at (x0, y0).

    Parameters:
    func (Callable[[float, float], Union[int, float]]): Implicit function
        F(x, y).
    x0, y0 (Union[int, float]): Point on the curve.
    step (Union[int, float]): Finite-difference step size (default: 1e-6).
    tol (Union[int, float]): Minimum |F_y| magnitude (default: 1e-12).

    Returns:
    Tuple[float, float]: (slope, y_intercept) of the tangent line.

    Examples:
    >>> m, b = implicit_tangent_line(lambda x, y: x * x + y * y - 25, 3, 4)
    >>> (round(m, 6), round(b, 6))
    (-0.75, 6.25)
    """
    slope = implicit_derivative(func, x0, y0, step=step, tol=tol)
    intercept = float(y0) - slope * float(x0)
    return (slope, intercept)


def _validate_bivariate_poly(
    terms: Mapping[Tuple[int, int], Number],
) -> BivariatePoly:
    """Validate a bivariate polynomial mapping {(exp_x, exp_y): coeff}."""
    if not isinstance(terms, Mapping):
        raise TypeError("terms must be a mapping of {(exp_x, exp_y): coeff}.")
    if len(terms) > MAX_POLY_TERMS:
        raise ValueError(
            f"terms exceeds maximum allowed limit of {MAX_POLY_TERMS}."
        )
    validated: BivariatePoly = {}
    for key, coeff in terms.items():
        if not isinstance(key, tuple) or len(key) != 2:
            raise ValueError("Each term key must be an (exp_x, exp_y) tuple.")
        ex = validate_integer(
            key[0], name="exp_x", min_value=0, max_value=MAX_POLY_EXPONENT
        )
        ey = validate_integer(
            key[1], name="exp_y", min_value=0, max_value=MAX_POLY_EXPONENT
        )
        vc = float(
            validate_real_number(
                coeff, name="coeff", min_value=-MAX_COORD, max_value=MAX_COORD
            )
        )
        if vc != 0.0:
            validated[(ex, ey)] = vc
    return validated


def _eval_bivariate_poly(
    poly: BivariatePoly, x: float, y: float
) -> float:
    """Evaluate a validated bivariate polynomial at (x, y)."""
    total = 0.0
    for (ex, ey), coeff in poly.items():
        try:
            term = coeff * (x**ex) * (y**ey)
        except OverflowError as exc:
            raise ValueError(
                "Polynomial evaluation overflowed float range."
            ) from exc
        total += term
    return float(validate_real_number(total, name="polynomial_value"))


def polynomial_implicit_partials(
    terms: Mapping[Tuple[int, int], Number],
) -> Tuple[BivariatePoly, BivariatePoly]:
    """
    Compute exact partial derivatives (F_x, F_y) of a bivariate polynomial.

    A bivariate polynomial F(x, y) = sum c_{i,j} x^i y^j is represented as
    {(i, j): c_{i,j}}.

    Parameters:
    terms (Mapping[Tuple[int, int], Union[int, float]]): Mapping of
        (exp_x, exp_y) exponents to numeric coefficients.

    Returns:
    Tuple[BivariatePoly, BivariatePoly]: Exact (F_x, F_y) polynomial dicts.

    Examples:
    >>> fx, fy = polynomial_implicit_partials({(2, 0): 1, (0, 2): 1, (0, 0): -25})
    >>> (fx, fy)
    ({(1, 0): 2.0}, {(0, 1): 2.0})
    """
    validated = _validate_bivariate_poly(terms)
    fx: BivariatePoly = {}
    fy: BivariatePoly = {}
    for (ex, ey), coeff in validated.items():
        if ex > 0:
            fx[(ex - 1, ey)] = coeff * ex
        if ey > 0:
            fy[(ex, ey - 1)] = coeff * ey
    return fx, fy


def polynomial_implicit_derivative(
    terms: Mapping[Tuple[int, int], Number],
    x: Number,
    y: Number,
    *,
    tol: Number = 1e-12,
) -> float:
    """
    Compute exact dy/dx = -F_x(x, y) / F_y(x, y) for a bivariate polynomial.

    Parameters:
    terms (Mapping[Tuple[int, int], Union[int, float]]): Polynomial terms
        {(exp_x, exp_y): coeff} for F(x, y) = 0.
    x (Union[int, float]): X-coordinate of the evaluation point.
    y (Union[int, float]): Y-coordinate of the evaluation point.
    tol (Union[int, float]): Minimum |F_y| magnitude (default: 1e-12).

    Returns:
    float: Exact implicit derivative dy/dx at (x, y).

    Examples:
    >>> circle = {(2, 0): 1, (0, 2): 1, (0, 0): -25}
    >>> polynomial_implicit_derivative(circle, 3, 4)
    -0.75
    """
    vx = float(
        validate_real_number(
            x, name="x", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    vy = float(
        validate_real_number(
            y, name="y", min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )
    vtol = float(
        validate_real_number(tol, name="tol", min_value=0, max_value=1.0)
    )
    fx_poly, fy_poly = polynomial_implicit_partials(terms)
    fx_val = _eval_bivariate_poly(fx_poly, vx, vy)
    fy_val = _eval_bivariate_poly(fy_poly, vx, vy)
    if abs(fy_val) <= vtol:
        raise ValueError(
            "Partial derivative dF/dy is zero (vertical tangent or singular "
            "point)."
        )
    return -fx_val / fy_val
