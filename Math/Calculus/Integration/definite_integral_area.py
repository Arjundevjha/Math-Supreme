# Definite integral, geometric area under/between curves, and average value
"""Numerical definite integration and geometric area computations."""

from typing import Callable, Sequence, Tuple, Union

from Math.Calculus.Integration.NumIntegration import integrate_polynomial
from Math.utils.math_utils import (
    evaluate_real_callable,
    validate_integer,
    validate_real_number,
)

Number = Union[int, float]
RealFunc = Callable[[float], Number]

MAX_BOUND = 1e100
MAX_SUBINTERVALS = 200_000
VALID_METHODS = ("simpson", "trapezoidal", "midpoint")


def _validate_callable(func: object, name: str) -> RealFunc:
    """Ensure ``func`` is callable."""
    if not callable(func):
        raise TypeError(f"{name} must be callable.")
    return func  # type: ignore[return-value]


def _validate_bounds(a: object, b: object) -> Tuple[float, float]:
    """Validate finite real integration bounds within [-MAX_BOUND, MAX_BOUND]."""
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
    return low, high


def _validate_integration_params(n: object, method: object) -> Tuple[int, str]:
    """Validate subinterval count ``n`` and quadrature ``method``."""
    steps = validate_integer(
        n, name="n", min_value=1, max_value=MAX_SUBINTERVALS
    )
    if not isinstance(method, str) or method not in VALID_METHODS:
        raise ValueError(
            f"method must be one of {VALID_METHODS}, got {method!r}."
        )
    if method == "simpson" and steps % 2 != 0:
        raise ValueError("n must be an even positive integer for simpson.")
    return steps, method


def _integrate_on_ordered_interval(
    func: RealFunc, low: float, high: float, n: int, method: str
) -> float:
    """Compute definite integral on [low, high] where low < high."""
    h = (high - low) / n

    if method == "midpoint":
        total = 0.0
        for idx in range(n):
            x_mid = low + (idx + 0.5) * h
            total += evaluate_real_callable(func, x_mid, "func(x)")
        return total * h

    y_start = evaluate_real_callable(func, low, "func(a)")
    y_end = evaluate_real_callable(func, high, "func(b)")

    if method == "trapezoidal":
        total = 0.5 * (y_start + y_end)
        for idx in range(1, n):
            total += evaluate_real_callable(func, low + idx * h, "func(x)")
        return total * h

    # Composite Simpson's 1/3 rule (n is guaranteed even)
    odd_sum = 0.0
    even_sum = 0.0
    for idx in range(1, n):
        y_val = evaluate_real_callable(func, low + idx * h, "func(x)")
        if idx % 2 == 1:
            odd_sum += y_val
        else:
            even_sum += y_val
    return (h / 3.0) * (y_start + y_end + 4.0 * odd_sum + 2.0 * even_sum)


def _eval_horner(coeffs: Sequence[float], x: float) -> float:
    """Evaluate dense polynomial [c0, c1, ...] at x using Horner's scheme."""
    acc = 0.0
    for coeff in reversed(coeffs):
        acc = acc * x + coeff
    return acc


def definite_integral(
    func: RealFunc,
    a: Number,
    b: Number,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Approximate the signed definite integral of ``func`` from ``a`` to ``b``.

    Parameters:
    func (RealFunc): Real-valued callable f(x).
    a (Number): Lower integration limit.
    b (Number): Upper integration limit.
    n (int): Number of subintervals (must be even for 'simpson', default 1000).
    method (str): Quadrature rule ('simpson', 'trapezoidal', or 'midpoint').

    Returns:
    float: Approximate value of the signed definite integral.

    Examples:
    >>> round(definite_integral(lambda x: x * x, 0, 3, n=100), 6)
    9.0
    """
    fn = _validate_callable(func, "func")
    low, high = _validate_bounds(a, b)
    steps, rule = _validate_integration_params(n, method)

    if low == high:
        return 0.0
    if low > high:
        return -_integrate_on_ordered_interval(fn, high, low, steps, rule)
    return _integrate_on_ordered_interval(fn, low, high, steps, rule)


def area_under_curve(
    func: RealFunc,
    a: Number,
    b: Number,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Approximate the unsigned geometric area between ``func`` and the x-axis.

    Parameters:
    func (RealFunc): Real-valued callable f(x).
    a (Number): First interval endpoint.
    b (Number): Second interval endpoint.
    n (int): Number of subintervals (must be even for 'simpson', default 1000).
    method (str): Quadrature rule ('simpson', 'trapezoidal', or 'midpoint').

    Returns:
    float: Non-negative geometric area integral of |f(x)| over [min(a,b), max(a,b)].

    Examples:
    >>> round(area_under_curve(lambda x: x, -2, 2, n=200), 6)
    4.0
    """
    fn = _validate_callable(func, "func")
    low, high = _validate_bounds(a, b)
    steps, rule = _validate_integration_params(n, method)

    if low == high:
        return 0.0
    if low > high:
        low, high = high, low

    def abs_fn(x: float) -> float:
        return abs(evaluate_real_callable(fn, x, "func(x)"))

    return _integrate_on_ordered_interval(abs_fn, low, high, steps, rule)


def area_between_curves(  # pylint: disable=too-many-arguments
    f: RealFunc,
    g: RealFunc,
    a: Number,
    b: Number,
    *,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Approximate the geometric area enclosed between two curves ``f`` and ``g``.

    Parameters:
    f (RealFunc): First real-valued callable f(x).
    g (RealFunc): Second real-valued callable g(x).
    a (Number): First interval endpoint.
    b (Number): Second interval endpoint.
    n (int): Number of subintervals (must be even for 'simpson', default 1000).
    method (str): Quadrature rule ('simpson', 'trapezoidal', or 'midpoint').

    Returns:
    float: Non-negative area integral of |f(x) - g(x)| over [min(a,b), max(a,b)].

    Examples:
    >>> round(area_between_curves(lambda x: x, lambda x: x * x, 0, 1, n=100), 6)
    0.166667
    """
    fn_f = _validate_callable(f, "f")
    fn_g = _validate_callable(g, "g")
    low, high = _validate_bounds(a, b)
    steps, rule = _validate_integration_params(n, method)

    if low == high:
        return 0.0
    if low > high:
        low, high = high, low

    def diff_fn(x: float) -> float:
        val_f = evaluate_real_callable(fn_f, x, "f(x)")
        val_g = evaluate_real_callable(fn_g, x, "g(x)")
        return abs(val_f - val_g)

    return _integrate_on_ordered_interval(diff_fn, low, high, steps, rule)


def average_value_of_function(
    func: RealFunc,
    a: Number,
    b: Number,
    n: int = 1000,
    method: str = "simpson",
) -> float:
    """
    Approximate the average value of ``func`` over the interval [a, b].

    Parameters:
    func (RealFunc): Real-valued callable f(x).
    a (Number): Lower interval endpoint.
    b (Number): Upper interval endpoint (must differ from ``a``).
    n (int): Number of subintervals (must be even for 'simpson', default 1000).
    method (str): Quadrature rule ('simpson', 'trapezoidal', or 'midpoint').

    Returns:
    float: Average value (1 / (b - a)) * integral_a^b f(x) dx.

    Examples:
    >>> round(average_value_of_function(lambda x: x * x, 0, 3, n=100), 6)
    3.0
    """
    low, high = _validate_bounds(a, b)
    if low == high:
        raise ValueError("Interval [a, b] must have non-zero width (a != b).")
    integral_val = definite_integral(func, low, high, n=n, method=method)
    return integral_val / (high - low)


def definite_integral_polynomial(
    poly: Sequence[Number], a: Number, b: Number
) -> float:
    """
    Compute the exact definite integral of a dense polynomial over [a, b].

    Uses ``integrate_polynomial`` and the Fundamental Theorem of Calculus.

    Parameters:
    poly (Sequence[Number]): Dense polynomial coefficients [c0, c1, c2, ...].
    a (Number): Lower integration limit.
    b (Number): Upper integration limit.

    Returns:
    float: Exact definite integral F(b) - F(a).

    Examples:
    >>> definite_integral_polynomial([0, 0, 1], 0, 3)
    9.0
    """
    low, high = _validate_bounds(a, b)
    antiderivative = integrate_polynomial(poly)
    if not antiderivative or low == high:
        return 0.0
    return _eval_horner(antiderivative, high) - _eval_horner(
        antiderivative, low
    )


__all__ = [
    "area_between_curves",
    "area_under_curve",
    "average_value_of_function",
    "definite_integral",
    "definite_integral_polynomial",
]
