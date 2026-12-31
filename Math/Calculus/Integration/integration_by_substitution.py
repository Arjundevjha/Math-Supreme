# Integration by u-substitution (definite, linear, power, and verification)
"""Definite integration via u-substitution without stdlib math."""

from typing import Callable, Tuple, Union

from Math.Calculus.Integration.definite_integral_area import (
    definite_integral,
)
from Math.utils.math_utils import (
    evaluate_real_callable,
    validate_real_number,
)

Number = Union[int, float]
RealFunc = Callable[[float], Number]

MAX_BOUND = 1e100
_LN2 = 0.693147180559945309417232121458176568


def _validate_callable(func: object, name: str) -> RealFunc:
    """Ensure ``func`` is callable."""
    if not callable(func):
        raise TypeError(f"{name} must be callable.")
    return func  # type: ignore[return-value]


def _natural_log(x: float) -> float:
    """Compute ln(x) for x > 0 via range reduction and atanh series."""
    if x <= 0.0:
        raise ValueError("Logarithm argument must be strictly positive.")
    k = 0
    m = x
    while m >= 2.0:
        m *= 0.5
        k += 1
    while m < 1.0:
        m *= 2.0
        k -= 1
    # Reduce further around 1 using sqrt(2) threshold for fast convergence
    y = (m - 1.0) / (m + 1.0)
    y2 = y * y
    term = y
    total = 0.0
    denom = 1
    while abs(term) > 1e-16:
        total += term / denom
        term *= y2
        denom += 2
    return 2.0 * total + k * _LN2


def substitute_definite_integral(
    outer_func: RealFunc,
    u_func: RealFunc,
    bounds: Tuple[Number, Number],
    *,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Evaluate integral_a^b f(u(x)) * u'(x) dx via u-substitution.

    Transforms limits [a, b] to [u(a), u(b)] and evaluates
    integral_{u(a)}^{u(b)} f(u) du.

    Parameters:
    outer_func (RealFunc): Outer integrand f(u).
    u_func (RealFunc): Inner substitution function u(x).
    bounds (Tuple[Number, Number]): Pair (a, b) of integration limits in x.
    n (int): Subinterval count for quadrature (keyword-only, default 1000).
    method (str): Quadrature method ('simpson', 'trapezoidal', 'midpoint').

    Returns:
    float: Approximate definite integral value.

    Examples:
    >>> round(
    ...     substitute_definite_integral(
    ...         lambda u: u * u, lambda x: x * x + 1, (0, 1), n=100
    ...     ),
    ...     6,
    ... )
    2.333333
    """
    _validate_callable(outer_func, "outer_func")
    _validate_callable(u_func, "u_func")
    if not isinstance(bounds, (tuple, list)) or len(bounds) != 2:
        raise ValueError("bounds must be a 2-tuple (a, b).")
    low = float(
        validate_real_number(
            bounds[0], name="a", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    high = float(
        validate_real_number(
            bounds[1], name="b", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    u_a = evaluate_real_callable(u_func, low, "u_func(a)")
    u_b = evaluate_real_callable(u_func, high, "u_func(b)")
    return definite_integral(outer_func, u_a, u_b, n=n, method=method)


def linear_substitution_integral(
    outer_func: RealFunc,
    linear_coeffs: Tuple[Number, Number],
    bounds: Tuple[Number, Number],
    *,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Evaluate integral_a^b f(slope * x + intercept) dx via linear substitution.

    Uses u = slope * x + intercept, giving (1 / slope) * integral_{u(a)}^{u(b)}
    f(u) du for non-zero slope.

    Parameters:
    outer_func (RealFunc): Outer integrand f(u).
    linear_coeffs (Tuple[Number, Number]): Pair (slope, intercept) with
        non-zero slope.
    bounds (Tuple[Number, Number]): Pair (a, b) of integration limits.
    n (int): Subinterval count for quadrature (keyword-only, default 1000).
    method (str): Quadrature method ('simpson', 'trapezoidal', 'midpoint').

    Returns:
    float: Approximate definite integral value.

    Examples:
    >>> round(
    ...     linear_substitution_integral(
    ...         lambda u: u * u, (2, 1), (0, 1), n=100
    ...     ),
    ...     6,
    ... )
    4.333333
    """
    _validate_callable(outer_func, "outer_func")
    if not isinstance(linear_coeffs, (tuple, list)) or len(linear_coeffs) != 2:
        raise ValueError("linear_coeffs must be a 2-tuple (slope, intercept).")
    m_val = float(
        validate_real_number(
            linear_coeffs[0],
            name="slope",
            min_value=-MAX_BOUND,
            max_value=MAX_BOUND,
            allow_zero=False,
        )
    )
    c_val = float(
        validate_real_number(
            linear_coeffs[1],
            name="intercept",
            min_value=-MAX_BOUND,
            max_value=MAX_BOUND,
        )
    )
    if not isinstance(bounds, (tuple, list)) or len(bounds) != 2:
        raise ValueError("bounds must be a 2-tuple (a, b).")
    a_val = float(
        validate_real_number(
            bounds[0], name="a", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    b_val = float(
        validate_real_number(
            bounds[1], name="b", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    u_a = m_val * a_val + c_val
    u_b = m_val * b_val + c_val
    return definite_integral(outer_func, u_a, u_b, n=n, method=method) / m_val


def power_substitution_integral(
    u_func: RealFunc,
    power: Number,
    a: Number,
    b: Number,
) -> float:
    """
    Evaluate integral_a^b [u(x)]^power * u'(x) dx in closed form.

    Parameters:
    u_func (RealFunc): Inner substitution function u(x).
    power (Number): Real exponent k.
    a (Number): Lower integration limit.
    b (Number): Upper integration limit.

    Returns:
    float: Exact value [u^(k+1)/(k+1)]_{u(a)}^{u(b)} (or ln|u(b)/u(a)| if k=-1).

    Examples:
    >>> round(power_substitution_integral(lambda x: x * x + 1, 2, 0, 1), 6)
    2.333333
    """
    _validate_callable(u_func, "u_func")
    k_val = float(
        validate_real_number(power, name="power", min_value=-1e6, max_value=1e6)
    )
    low = float(
        validate_real_number(
            a, name="a", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    high = float(
        validate_real_number(
            b, name="b", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    u_a = evaluate_real_callable(u_func, low, "u_func(a)")
    u_b = evaluate_real_callable(u_func, high, "u_func(b)")

    if u_a == u_b:
        return 0.0

    if k_val == -1.0:
        if u_a == 0.0 or u_b == 0.0 or (u_a < 0.0 < u_b) or (u_b < 0.0 < u_a):
            raise ValueError(
                "u(x) crosses or hits zero on [a, b], making 1/u singular."
            )
        return _natural_log(abs(u_b)) - _natural_log(abs(u_a))

    if k_val < 0.0 and (
        u_a == 0.0 or u_b == 0.0 or (u_a < 0.0 < u_b) or (u_b < 0.0 < u_a)
    ):
        raise ValueError(
            "u(x) crosses or hits zero on [a, b] with negative exponent."
        )

    next_pow = k_val + 1.0
    is_int_pow = next_pow == int(next_pow)
    if not is_int_pow and (u_a < 0.0 or u_b < 0.0):
        raise ValueError(
            "Fractional exponent requires non-negative u(a) and u(b)."
        )

    val_b = u_b**next_pow
    val_a = u_a**next_pow
    result = (val_b - val_a) / next_pow
    return float(validate_real_number(result, name="result"))


def verify_substitution(
    outer_func: RealFunc,
    u_func: RealFunc,
    u_prime: RealFunc,
    bounds: Tuple[Number, Number],
    *,
    tol: Number = 1e-5,
) -> Tuple[bool, float, float]:
    """
    Compare direct integration of f(u(x))*u'(x) against u-substitution.

    Parameters:
    outer_func (RealFunc): Outer function f(u).
    u_func (RealFunc): Substitution u(x).
    u_prime (RealFunc): Derivative u'(x).
    bounds (Tuple[Number, Number]): Integration limits (a, b).
    tol (Number): Absolute/relative agreement tolerance (default 1e-5).

    Returns:
    Tuple[bool, float, float]: (matches, direct_integral, substituted_integral).

    Examples:
    >>> ok, d_val, s_val = verify_substitution(
    ...     lambda u: u * u,
    ...     lambda x: x * x + 1,
    ...     lambda x: 2 * x,
    ...     (0, 1),
    ... )
    >>> ok
    True
    """
    _validate_callable(outer_func, "outer_func")
    _validate_callable(u_func, "u_func")
    _validate_callable(u_prime, "u_prime")
    if not isinstance(bounds, (tuple, list)) or len(bounds) != 2:
        raise ValueError("bounds must be a 2-tuple (a, b).")
    tol_val = float(validate_real_number(tol, name="tol", min_value=0.0))
    a_val, b_val = bounds[0], bounds[1]

    def composed(x: float) -> float:
        return evaluate_real_callable(
            outer_func,
            evaluate_real_callable(u_func, x, "u_func(x)"),
            "outer_func(u(x))",
        ) * evaluate_real_callable(u_prime, x, "u_prime(x)")

    direct_val = definite_integral(composed, a_val, b_val)
    sub_val = substitute_definite_integral(outer_func, u_func, bounds)
    scale = max(1.0, abs(direct_val), abs(sub_val))
    return abs(direct_val - sub_val) <= tol_val * scale, direct_val, sub_val
