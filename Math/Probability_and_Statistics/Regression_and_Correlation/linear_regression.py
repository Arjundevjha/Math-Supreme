# Simple Ordinary Least Squares (OLS) linear regression
"""Simple linear regression (OLS) and prediction utilities."""
from typing import Dict, List, Sequence, Union

from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.Probability_and_Statistics.Regression_and_Correlation.pearson_correlation import (
    NEG_INF,
    POS_INF,
    validate_paired_data,
    validate_real_sequence,
)

Number = Union[int, float]


def simple_linear_regression(
    x_values: Sequence[Number], y_values: Sequence[Number]
) -> Dict[str, float]:
    """
    Fit a simple linear regression line y = slope * x + intercept using
    Ordinary Least Squares (OLS).

    Parameters:
    x_values (Sequence[Number]): Independent variable observations (len >= 2).
    y_values (Sequence[Number]): Dependent variable observations of same len.

    Returns:
    Dict[str, float]: Dictionary with keys 'slope', 'intercept', 'r_squared',
        and 'mse'.

    Examples:
    >>> res = simple_linear_regression([1, 2, 3], [3, 5, 7])
    >>> (round(res["slope"], 4), round(res["intercept"], 4))
    (2.0, 1.0)
    """
    xs, ys = validate_paired_data(x_values, y_values, min_len=2)
    mean_x = mean(xs)
    mean_y = mean(ys)

    ss_xx = sum((x - mean_x) * (x - mean_x) for x in xs)
    if ss_xx == 0.0:
        raise ValueError(
            "Cannot fit linear regression when all x_values are identical."
        )

    ss_xy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    slope = ss_xy / ss_xx
    intercept = mean_y - slope * mean_x

    residuals = [y - (slope * x + intercept) for x, y in zip(xs, ys)]
    ss_res = sum(r * r for r in residuals)
    ss_tot = sum((y - mean_y) * (y - mean_y) for y in ys)
    mse = ss_res / len(xs)
    r_squared = 1.0 if ss_tot == 0.0 else max(0.0, 1.0 - ss_res / ss_tot)

    return {
        "slope": slope,
        "intercept": intercept,
        "r_squared": r_squared,
        "mse": mse,
    }


def predict_linear(
    x_values: Sequence[Number], slope: Number, intercept: Number
) -> List[float]:
    """
    Predict y values from x_values given linear model slope and intercept.

    Parameters:
    x_values (Sequence[Number]): Input x values.
    slope (Number): Line slope.
    intercept (Number): Line y-intercept.

    Returns:
    List[float]: Predicted values [slope * x + intercept for x in x_values].

    Examples:
    >>> predict_linear([1, 2, 3], 2.0, 1.0)
    [3.0, 5.0, 7.0]
    """
    xs = validate_real_sequence(x_values, "x_values", min_len=1)
    for param, name in ((slope, "slope"), (intercept, "intercept")):
        if isinstance(param, bool) or not isinstance(param, (int, float)):
            raise TypeError(f"{name} must be a numeric value (int or float).")
        if not NEG_INF < param < POS_INF:
            raise ValueError(f"{name} must be a finite number.")
    s_val = float(slope)
    b_val = float(intercept)
    return [s_val * x + b_val for x in xs]
