# Double definite integral evaluation over rectangular and general regions
"""Double definite integrals over rectangular and general 2D regions."""
from typing import Callable, Sequence, Tuple, Union

from Math.Numerical_Methods.Integration.simpson_rule import simpson_rule
from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
MAX_GRID_N = 1000


def _validate_bounds_pair(
    bounds: Sequence[Number], name: str
) -> Tuple[float, float]:
    """Validate a 2-element [lower, upper] finite bound sequence."""
    if not isinstance(bounds, (list, tuple)) or len(bounds) != 2:
        raise ValueError(f"{name} must be a 2-element (low, high) sequence.")
    low = float(validate_real_number(bounds[0], name=f"{name}[0]"))
    high = float(validate_real_number(bounds[1], name=f"{name}[1]"))
    return low, high


def _validate_even_n(n_val: int, name: str) -> int:
    """Validate positive even Simpson subinterval count up to MAX_GRID_N."""
    count = validate_integer(
        n_val, name=name, min_value=2, max_value=MAX_GRID_N
    )
    if count % 2 != 0:
        raise ValueError(f"{name} must be an even integer.")
    return count


def double_integral_rectangular(
    func: Callable[[float, float], Number],
    x_bounds: Sequence[Number],
    y_bounds: Sequence[Number],
    nx: int = 100,
    ny: int = 100,
) -> float:
    """
    Evaluate double integral of f(x, y) over [x0, x1] x [y0, y1].

    Parameters:
    func (Callable[[float, float], Number]): Integrand f(x, y).
    x_bounds (Sequence[Number]): Pair (x_min, x_max).
    y_bounds (Sequence[Number]): Pair (y_min, y_max).
    nx (int): Even subintervals in x (default: 100).
    ny (int): Even subintervals in y (default: 100).

    Returns:
    float: Approximate double integral value.

    Examples:
    >>> f = lambda x, y: x + y
    >>> round(double_integral_rectangular(f, [0, 1], [0, 2]), 4)
    3.0
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    x_lo, x_hi = _validate_bounds_pair(x_bounds, "x_bounds")
    y_lo, y_hi = _validate_bounds_pair(y_bounds, "y_bounds")
    n_x = _validate_even_n(nx, "nx")
    n_y = _validate_even_n(ny, "ny")

    return simpson_rule(
        lambda x_val: simpson_rule(
            lambda y_val: func(x_val, y_val), y_lo, y_hi, n=n_y
        ),
        x_lo,
        x_hi,
        n=n_x,
    )


def double_integral_general(
    func: Callable[[float, float], Number],
    x_bounds: Sequence[Number],
    y_bounds_funcs: Sequence[Callable[[float], Number]],
    nx: int = 100,
    ny: int = 100,
) -> float:
    """
    Evaluate double integral of f(x, y) over x in [a, b], y in [g(x), h(x)].

    Parameters:
    func (Callable[[float, float], Number]): Integrand f(x, y).
    x_bounds (Sequence[Number]): Pair (x_min, x_max).
    y_bounds_funcs (Sequence[Callable]): Pair (y_lower_fn, y_upper_fn).
    nx (int): Even subintervals in x (default: 100).
    ny (int): Even subintervals in y (default: 100).

    Returns:
    float: Approximate double integral value.

    Examples:
    >>> yb = (lambda x: 0, lambda x: x)
    >>> round(double_integral_general(lambda x, y: 1, [0, 1], yb), 4)
    0.5
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    x_lo, x_hi = _validate_bounds_pair(x_bounds, "x_bounds")
    if (
        not isinstance(y_bounds_funcs, (list, tuple))
        or len(y_bounds_funcs) != 2
    ):
        raise ValueError(
            "y_bounds_funcs must be a 2-element (y_lower_fn, y_upper_fn)."
        )
    y_lo_fn, y_hi_fn = y_bounds_funcs
    if not (callable(y_lo_fn) and callable(y_hi_fn)):
        raise TypeError("Both entries in y_bounds_funcs must be callable.")
    n_x = _validate_even_n(nx, "nx")
    n_y = _validate_even_n(ny, "ny")

    def _inner_slice(x_val: float) -> float:
        y_lo = float(validate_real_number(y_lo_fn(x_val), name="y_lo"))
        y_hi = float(validate_real_number(y_hi_fn(x_val), name="y_hi"))
        if y_lo == y_hi:
            return 0.0
        return simpson_rule(
            lambda y_val: func(x_val, y_val), y_lo, y_hi, n=n_y
        )

    return simpson_rule(_inner_slice, x_lo, x_hi, n=n_x)
