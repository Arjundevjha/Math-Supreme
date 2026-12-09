# 1D unimodal golden-section search and local extrema classification
"""Golden-section search and local extrema finder for 1D functions."""
from typing import Any, Callable, Dict, List, Tuple, Union

from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
INV_PHI = (5.0 ** 0.5 - 1.0) / 2.0
INV_PHI2 = 1.0 - INV_PHI
MAX_SAMPLES = 10000


def _eval_scalar(
    func: Callable[[float], Number], x_val: float
) -> float:
    """Evaluate a 1D function and validate a finite numeric result."""
    return float(validate_real_number(func(x_val), name="func(x)"))


def _validate_interval(low: Number, high: Number) -> Tuple[float, float]:
    """Validate finite interval [low, high] with low < high."""
    lo_val = float(validate_real_number(low, name="low"))
    hi_val = float(validate_real_number(high, name="high"))
    if lo_val >= hi_val:
        raise ValueError("low must be strictly less than high.")
    return lo_val, hi_val


def golden_section_search(
    func: Callable[[float], Number],
    low: Number,
    high: Number,
    find_max: bool = False,
    tol: Number = 1e-9,
) -> Tuple[float, float]:
    """
    Find the minimum (or maximum) of a unimodal 1D function on [low, high].

    Parameters:
    func (Callable[[float], Number]): Objective function f(x).
    low (Number): Lower bracket bound.
    high (Number): Upper bracket bound (> low).
    find_max (bool): If True, search for maximum instead of minimum.
    tol (Number): Positive interval width tolerance (default: 1e-9).

    Returns:
    Tuple[float, float]: (x_opt, func(x_opt)).

    Examples:
    >>> x_opt, y_opt = golden_section_search(lambda x: (x - 3) ** 2, 0, 5)
    >>> (round(x_opt, 6), round(y_opt, 6))
    (3.0, 0.0)
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    if not isinstance(find_max, bool):
        raise TypeError("find_max must be a boolean.")
    a_val, b_val = _validate_interval(low, high)
    tol_val = float(
        validate_real_number(tol, name="tol", min_value=0.0, allow_zero=False)
    )

    sign = -1.0 if find_max else 1.0
    x1 = a_val + INV_PHI2 * (b_val - a_val)
    x2 = a_val + INV_PHI * (b_val - a_val)
    f1 = sign * _eval_scalar(func, x1)
    f2 = sign * _eval_scalar(func, x2)

    for _ in range(200):
        if (b_val - a_val) <= tol_val:
            break
        if f1 < f2:
            b_val, x2, f2 = x2, x1, f1
            x1 = a_val + INV_PHI2 * (b_val - a_val)
            f1 = sign * _eval_scalar(func, x1)
        else:
            a_val, x1, f1 = x1, x2, f2
            x2 = a_val + INV_PHI * (b_val - a_val)
            f2 = sign * _eval_scalar(func, x2)

    x_opt = 0.5 * (a_val + b_val)
    return x_opt, _eval_scalar(func, x_opt)


def _deriv1(
    func: Callable[[float], Number], x_val: float, h_val: float
) -> float:
    """Compute central first derivative at x_val."""
    return (
        _eval_scalar(func, x_val + h_val)
        - _eval_scalar(func, x_val - h_val)
    ) / (2.0 * h_val)


def _deriv2(
    func: Callable[[float], Number], x_val: float, h_val: float
) -> float:
    """Compute central second derivative at x_val."""
    return (
        _eval_scalar(func, x_val + h_val)
        - 2.0 * _eval_scalar(func, x_val)
        + _eval_scalar(func, x_val - h_val)
    ) / (h_val * h_val)


def _bisect_derivative(
    func: Callable[[float], Number],
    left: float,
    right: float,
    h_val: float,
    tol: float,
) -> float:
    """Refine a bracketed derivative root via bisection."""
    f_left = _deriv1(func, left, h_val)
    if abs(f_left) <= 1e-12:
        return left
    if abs(_deriv1(func, right, h_val)) <= 1e-12:
        return right

    lo_val, hi_val = left, right
    for _ in range(100):
        mid = 0.5 * (lo_val + hi_val)
        if (hi_val - lo_val) <= tol:
            return mid
        f_mid = _deriv1(func, mid, h_val)
        if abs(f_mid) <= 1e-14:
            return mid
        if (f_left < 0.0 and f_mid < 0.0) or (f_left > 0.0 and f_mid > 0.0):
            lo_val, f_left = mid, f_mid
        else:
            hi_val = mid
    return 0.5 * (lo_val + hi_val)


def _classify_extremum(
    func: Callable[[float], Number], root: float, h2_val: float
) -> Dict[str, Any]:
    """Classify a stationary point using second derivative sign."""
    d2_val = _deriv2(func, root, h2_val)
    if d2_val > 1e-6:
        kind = "minimum"
    elif d2_val < -1e-6:
        kind = "maximum"
    else:
        kind = "inflection"
    return {"x": root, "value": _eval_scalar(func, root), "type": kind}


def _sample_derivative_grid(
    func: Callable[[float], Number],
    lo_val: float,
    hi_val: float,
    num_samples: int,
) -> Tuple[List[float], List[float], float]:
    """Sample points and central first derivatives across [lo_val, hi_val]."""
    h1_val = min(1e-5, (hi_val - lo_val) / (num_samples * 10.0))
    step = (hi_val - lo_val) / num_samples
    xs = [lo_val + idx * step for idx in range(num_samples + 1)]
    derivs = [_deriv1(func, x_pt, h1_val) for x_pt in xs]
    return xs, derivs, h1_val


def _collect_extrema(
    func: Callable[[float], Number],
    grid: Tuple[List[float], List[float], float],
    tol_val: float,
) -> List[Dict[str, Any]]:
    """Scan derivative grid for sign changes, refine roots, and classify."""
    xs, derivs, h1_val = grid
    extrema: List[Dict[str, Any]] = []
    for idx in range(len(xs) - 1):
        d_left, d_right = derivs[idx], derivs[idx + 1]
        if (
            d_left == 0.0
            or (d_left < 0.0 < d_right)
            or (d_left > 0.0 > d_right)
        ):
            root = _bisect_derivative(
                func, xs[idx], xs[idx + 1], h1_val, tol_val
            )
            if extrema and abs(root - extrema[-1]["x"]) <= 1e-5:
                continue
            extrema.append(_classify_extremum(func, root, max(1e-4, h1_val)))
    return extrema


def find_local_extrema(
    func: Callable[[float], Number],
    low: Number,
    high: Number,
    samples: int = 200,
    tol: Number = 1e-8,
) -> List[Dict[str, Any]]:
    """
    Locate and classify local minima, maxima, and inflection points.

    Parameters:
    func (Callable[[float], Number]): Differentiable 1D function.
    low (Number): Lower domain bound.
    high (Number): Upper domain bound (> low).
    samples (int): Grid sample count (10 <= samples <= 10000, default: 200).
    tol (Number): Positive bisection tolerance (default: 1e-8).

    Returns:
    List[Dict[str, Any]]: List of {'x', 'value', 'type'} sorted by x.

    Examples:
    >>> ext = find_local_extrema(lambda x: x ** 2 - 4 * x, 0, 5)
    >>> (round(ext[0]["x"], 4), ext[0]["type"])
    (2.0, 'minimum')
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    lo_val, hi_val = _validate_interval(low, high)
    num_samples = validate_integer(
        samples, name="samples", min_value=10, max_value=MAX_SAMPLES
    )
    tol_val = float(
        validate_real_number(tol, name="tol", min_value=0.0, allow_zero=False)
    )
    grid = _sample_derivative_grid(func, lo_val, hi_val, num_samples)
    return _collect_extrema(func, grid, tol_val)
