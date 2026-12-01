# Spearman rank correlation coefficient with tie handling
"""Spearman rank correlation coefficient and average-rank assignment."""
from typing import List, Sequence, Union

from Math.Probability_and_Statistics.Regression_and_Correlation.pearson_correlation import (
    pearson_correlation,
    validate_paired_data,
    validate_real_sequence,
)

Number = Union[int, float]


def assign_ranks(values: Sequence[Number]) -> List[float]:
    """
    Assign 1-based average ranks to numeric values, resolving ties by the
    mean of tied rank positions.

    Parameters:
    values (Sequence[Number]): Non-empty sequence of finite numbers.

    Returns:
    List[float]: Rank for each element in the original order.

    Examples:
    >>> assign_ranks([10, 30, 20, 20])
    [1.0, 4.0, 2.5, 2.5]
    """
    nums = validate_real_sequence(values, "values", min_len=1)
    indexed = sorted(enumerate(nums), key=lambda pair: pair[1])

    ranks = [0.0] * len(nums)
    idx = 0
    while idx < len(indexed):
        end = idx + 1
        while end < len(indexed) and indexed[end][1] == indexed[idx][1]:
            end += 1
        # Average of 1-based positions (idx + 1) .. end
        avg_rank = 0.5 * ((idx + 1) + end)
        for pos in range(idx, end):
            ranks[indexed[pos][0]] = avg_rank
        idx = end
    return ranks


def spearman_rank_correlation(
    x_values: Sequence[Number], y_values: Sequence[Number]
) -> float:
    """
    Calculate Spearman's rank correlation coefficient rho in [-1, 1].

    Parameters:
    x_values (Sequence[Number]): First numeric sequence (length >= 2).
    y_values (Sequence[Number]): Second numeric sequence of equal length.

    Returns:
    float: Spearman rank correlation coefficient rho.

    Examples:
    >>> round(spearman_rank_correlation([1, 2, 3, 4], [1, 4, 9, 16]), 6)
    1.0
    """
    xs, ys = validate_paired_data(x_values, y_values, min_len=2)
    return pearson_correlation(assign_ranks(xs), assign_ranks(ys))
