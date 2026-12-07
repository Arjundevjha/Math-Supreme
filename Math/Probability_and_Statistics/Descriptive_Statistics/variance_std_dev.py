# Population and sample variance and standard deviation
"""Module for calculating variance and standard deviation."""
from typing import Sequence, Union

from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_DATA_LEN = 1000000


def _validate_dataset(data: Sequence[Number]) -> Sequence[Number]:
    """Validate that data is a finite numeric list or tuple."""
    if not isinstance(data, (list, tuple)):
        raise TypeError("Input data must be a list or tuple.")
    if len(data) > MAX_DATA_LEN:
        raise ValueError(
            f"Input data length exceeds maximum limit of {MAX_DATA_LEN}."
        )
    for item in data:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError(
                "All elements in data must be integers or floats."
            )
        if not NEG_INF < item < POS_INF:
            raise ValueError("All elements in data must be finite numbers.")
    return data


def variance(data: Sequence[Number], sample: bool = False) -> float:
    """
    Calculate the population or sample variance of a dataset.

    Parameters:
    data (Sequence[Number]): List or tuple of numeric values.
    sample (bool): If True, divide by (n - 1); if False, divide by n.

    Returns:
    float: Population or sample variance.

    Examples:
    >>> variance([2, 4, 4, 4, 5, 5, 7, 9])
    4.0
    """
    if not isinstance(sample, bool):
        raise TypeError("sample flag must be a boolean.")
    validated = _validate_dataset(data)
    n = len(validated)
    if sample and n < 2:
        raise ValueError("Sample variance requires at least 2 data points.")
    if not sample and n < 1:
        raise ValueError(
            "Population variance requires at least 1 data point."
        )

    avg = mean(list(validated))
    sq_diff = sum((x - avg) * (x - avg) for x in validated)
    denom = n - 1 if sample else n
    return sq_diff / denom


def standard_deviation(
    data: Sequence[Number], sample: bool = False
) -> float:
    """
    Calculate the population or sample standard deviation of a dataset.

    Parameters:
    data (Sequence[Number]): List or tuple of numeric values.
    sample (bool): If True, compute sample std dev; else population std dev.

    Returns:
    float: Population or sample standard deviation.

    Examples:
    >>> standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
    2.0
    """
    return variance(data, sample=sample) ** 0.5
