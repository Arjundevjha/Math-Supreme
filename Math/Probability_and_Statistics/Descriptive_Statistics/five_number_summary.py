# Five-number summary (min, Q1, median, Q3, max) and IQR
"""Module for computing the five-number summary and interquartile range."""
from typing import Dict, Sequence, Union

from Math.Probability_and_Statistics.Descriptive_Statistics.median import median
from Math.Probability_and_Statistics.Descriptive_Statistics.variance_std_dev import (
    _validate_dataset,
)

Number = Union[int, float]


def five_number_summary(data: Sequence[Number]) -> Dict[str, float]:
    """
    Compute the five-number summary (min, q1, median, q3, max) and IQR.

    Parameters:
    data (Sequence[Number]): Non-empty list or tuple of numeric values.

    Returns:
    Dict[str, float]: Dictionary with keys 'min', 'q1', 'median', 'q3',
        'max', and 'iqr'.

    Examples:
    >>> five_number_summary([1, 2, 3, 4, 5, 6, 7])
    {'min': 1.0, 'q1': 2.0, 'median': 4.0, 'q3': 6.0, 'max': 7.0, 'iqr': 4.0}
    """
    validated = _validate_dataset(data)
    if not validated:
        raise ValueError("Input data cannot be empty.")

    sorted_vals = sorted(float(x) for x in validated)
    n = len(sorted_vals)
    if n == 1:
        val = sorted_vals[0]
        return {
            "min": val,
            "q1": val,
            "median": val,
            "q3": val,
            "max": val,
            "iqr": 0.0,
        }

    mid = n // 2
    lower_half = sorted_vals[:mid]
    upper_half = sorted_vals[mid:] if n % 2 == 0 else sorted_vals[mid + 1:]

    q1 = float(median(lower_half))
    med = float(median(sorted_vals))
    q3 = float(median(upper_half))
    return {
        "min": sorted_vals[0],
        "q1": q1,
        "median": med,
        "q3": q3,
        "max": sorted_vals[-1],
        "iqr": q3 - q1,
    }
