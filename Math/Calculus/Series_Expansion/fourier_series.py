# Fourier series coefficients and evaluation on [-L, L]
"""Fourier series trigonometric coefficient calculation and evaluation."""
from typing import Callable, List, Sequence, Tuple, Union

from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.Numerical_Methods.Integration.simpson_rule import simpson_rule
from Math.utils.math_utils import (
    PI,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_HARMONICS = 100
MAX_SUBINTERVALS = 10000


def fourier_coefficients(
    func: Callable[[float], Number],
    half_period: Number = PI,
    num_harmonics: int = 10,
    num_subintervals: int = 200,
) -> Tuple[float, List[float], List[float]]:
    """
    Compute Fourier series coefficients (a_0, a_n, b_n) on [-L, L].

    Parameters:
    func (Callable[[float], Number]): Real periodic function on [-L, L].
    half_period (Number): Positive half-period L (default: PI).
    num_harmonics (int): Number of cosine/sine harmonics (1 <= N <= 100).
    num_subintervals (int): Even Simpson grid intervals (2 <= M <= 10000).

    Returns:
    Tuple[float, List[float], List[float]]: (a_0, a_coeffs, b_coeffs).

    Examples:
    >>> a0, a_c, b_c = fourier_coefficients(lambda x: 4.0, num_harmonics=2)
    >>> (round(a0, 4), round(a_c[0], 4) + 0.0, round(b_c[0], 4) + 0.0)
    (8.0, 0.0, 0.0)
    """
    if not callable(func):
        raise TypeError("func must be callable.")
    half_l = float(
        validate_real_number(
            half_period, name="half_period", min_value=0.0, allow_zero=False
        )
    )
    harmonics = validate_integer(
        num_harmonics,
        name="num_harmonics",
        min_value=1,
        max_value=MAX_HARMONICS,
    )
    sub_n = validate_integer(
        num_subintervals,
        name="num_subintervals",
        min_value=2,
        max_value=MAX_SUBINTERVALS,
    )
    if sub_n % 2 != 0:
        raise ValueError("num_subintervals must be an even integer.")

    a0_val = simpson_rule(func, -half_l, half_l, n=sub_n) / half_l
    a_coeffs: List[float] = []
    b_coeffs: List[float] = []
    for n_idx in range(1, harmonics + 1):
        freq = n_idx * PI / half_l
        a_n = (
            simpson_rule(
                lambda x_val, w=freq: func(x_val) * cosine(w * x_val),
                -half_l,
                half_l,
                n=sub_n,
            )
            / half_l
        )
        b_n = (
            simpson_rule(
                lambda x_val, w=freq: func(x_val) * sine(w * x_val),
                -half_l,
                half_l,
                n=sub_n,
            )
            / half_l
        )
        a_coeffs.append(a_n)
        b_coeffs.append(b_n)
    return a0_val, a_coeffs, b_coeffs


def evaluate_fourier_series(
    x: Number,
    a0: Number,
    a_coeffs: Sequence[Number],
    b_coeffs: Sequence[Number],
    half_period: Number = PI,
) -> float:
    """
    Evaluate truncated Fourier series a_0 / 2 + sum(a_n cos + b_n sin).

    Parameters:
    x (Number): Evaluation point.
    a0 (Number): Constant coefficient a_0.
    a_coeffs (Sequence[Number]): Cosine harmonic coefficients [a_1, ..., a_N].
    b_coeffs (Sequence[Number]): Sine harmonic coefficients [b_1, ..., b_N].
    half_period (Number): Positive half-period L (default: PI).

    Returns:
    float: Value of the truncated Fourier series at x.

    Examples:
    >>> evaluate_fourier_series(0.5, 6.0, [0.0], [0.0])
    3.0
    """
    x_val = float(validate_real_number(x, name="x"))
    a0_val = float(validate_real_number(a0, name="a0"))
    a_list = validate_numeric_sequence(
        a_coeffs, name="a_coeffs", min_length=1, max_length=MAX_HARMONICS
    )
    b_list = validate_numeric_sequence(
        b_coeffs,
        name="b_coeffs",
        min_length=len(a_list),
        max_length=len(a_list),
    )
    half_l = float(
        validate_real_number(
            half_period, name="half_period", min_value=0.0, allow_zero=False
        )
    )

    total = 0.5 * a0_val
    for n_idx, (a_n, b_n) in enumerate(zip(a_list, b_list), start=1):
        angle = n_idx * PI * x_val / half_l
        total += float(a_n) * cosine(angle) + float(b_n) * sine(angle)
    return total
