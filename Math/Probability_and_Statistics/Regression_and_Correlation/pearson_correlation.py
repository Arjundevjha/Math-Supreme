# Covariance and Pearson product-moment correlation coefficient
"""Covariance and Pearson correlation coefficient calculations."""
from typing import List, Sequence, Tuple, Union

from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_DATA_LEN = 1000000


def validate_real_sequence(
    values: Sequence[Number], name: str = "values", min_len: int = 1
) -> List[float]:
    """Validate a finite numeric list or tuple with minimum length."""
    if not isinstance(values, (list, tuple)):
        raise TypeError(f"{name} must be a list or tuple.")
    if len(values) < min_len:
        raise ValueError(f"{name} must contain at least {min_len} elements.")
    if len(values) > MAX_DATA_LEN:
        raise ValueError(
            f"{name} length exceeds maximum limit of {MAX_DATA_LEN}."
        )
    result: List[float] = []
    for item in values:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError(f"All elements in {name} must be int or float.")
        if not NEG_INF < item < POS_INF:
            raise ValueError(f"All elements in {name} must be finite numbers.")
        result.append(float(item))
    return result


def validate_paired_data(
    x_values: Sequence[Number],
    y_values: Sequence[Number],
    min_len: int = 2,
) -> Tuple[List[float], List[float]]:
    """Validate two equal-length finite numeric sequences."""
    xs = validate_real_sequence(x_values, "x_values", min_len=min_len)
    ys = validate_real_sequence(y_values, "y_values", min_len=min_len)
    if len(xs) != len(ys):
        raise ValueError("x_values and y_values must have the same length.")
    return xs, ys


def covariance(
    x_values: Sequence[Number],
    y_values: Sequence[Number],
    sample: bool = True,
) -> float:
    """
    Calculate the sample or population covariance between x_values and
    y_values.

    Parameters:
    x_values (Sequence[Number]): Independent variable observations.
    y_values (Sequence[Number]): Dependent variable observations.
    sample (bool): If True, divide by (n - 1); else divide by n.

    Returns:
    float: Covariance between x_values and y_values.

    Examples:
    >>> covariance([1, 2, 3], [2, 4, 6])
    2.0
    """
    if not isinstance(sample, bool):
        raise TypeError("sample flag must be a boolean.")
    min_len = 2 if sample else 1
    xs, ys = validate_paired_data(x_values, y_values, min_len=min_len)

    mean_x = mean(xs)
    mean_y = mean(ys)
    cross_sum = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    denom = len(xs) - 1 if sample else len(xs)
    return cross_sum / denom


def pearson_correlation(
    x_values: Sequence[Number], y_values: Sequence[Number]
) -> float:
    """
    Calculate the Pearson product-moment correlation coefficient r in [-1, 1].

    Parameters:
    x_values (Sequence[Number]): First numeric sequence (length >= 2).
    y_values (Sequence[Number]): Second numeric sequence of equal length.

    Returns:
    float: Pearson correlation coefficient r in [-1.0, 1.0].

    Examples:
    >>> round(pearson_correlation([1, 2, 3, 4], [2, 4, 6, 8]), 6)
    1.0
    """
    xs, ys = validate_paired_data(x_values, y_values, min_len=2)
    mean_x = mean(xs)
    mean_y = mean(ys)

    dx = [x - mean_x for x in xs]
    dy = [y - mean_y for y in ys]

    sum_x_sq = sum(val * val for val in dx)
    sum_y_sq = sum(val * val for val in dy)
    if sum_x_sq == 0.0 or sum_y_sq == 0.0:
        raise ValueError(
            "Pearson correlation is undefined when either sequence is constant."
        )

    numerator = sum(a * b for a, b in zip(dx, dy))
    r_val = numerator / ((sum_x_sq * sum_y_sq) ** 0.5)
    return max(-1.0, min(1.0, r_val))
