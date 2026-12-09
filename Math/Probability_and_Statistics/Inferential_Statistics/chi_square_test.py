# Chi-square CDF, goodness-of-fit test, and independence test
"""Chi-square CDF, goodness-of-fit, and contingency independence tests."""
from typing import Any, Dict, List, Optional, Sequence, Union

from Math.Numerical_Methods.Special_Functions.gamma_function import (
    regularized_lower_gamma,
    regularized_upper_gamma,
)
from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
MAX_DF = 1000000
MAX_TABLE_DIM = 200


def _validate_nonneg_vector(
    values: Sequence[Number], name: str, allow_zero: bool = True
) -> List[float]:
    """Validate a sequence of >= 2 real numbers (non-negative or positive)."""
    if not isinstance(values, (list, tuple)):
        raise TypeError(f"{name} must be a list or tuple.")
    if len(values) < 2:
        raise ValueError(f"{name} must contain at least 2 entries.")
    if len(values) > MAX_TABLE_DIM * MAX_TABLE_DIM:
        raise ValueError(f"{name} exceeds maximum allowed length.")
    return [
        float(
            validate_real_number(
                val,
                name=f"{name}[{idx}]",
                min_value=0.0,
                allow_zero=allow_zero,
            )
        )
        for idx, val in enumerate(values)
    ]


def chi_square_cdf(x: Number, df: int) -> float:
    """
    Compute the chi-square cumulative distribution function P(X <= x).

    Parameters:
    x (Number): Evaluation point.
    df (int): Degrees of freedom (1 <= df <= 1000000).

    Returns:
    float: Cumulative probability in [0.0, 1.0].

    Examples:
    >>> round(chi_square_cdf(3.841459, 1), 2)
    0.95
    """
    x_val = float(validate_real_number(x, name="x"))
    df_val = validate_integer(df, name="df", min_value=1, max_value=MAX_DF)
    if x_val <= 0.0:
        return 0.0
    return regularized_lower_gamma(0.5 * df_val, 0.5 * x_val)


def chi_square_goodness_of_fit(
    observed: Sequence[Number],
    expected: Optional[Sequence[Number]] = None,
) -> Dict[str, float]:
    """
    Perform Pearson's chi-square goodness-of-fit test.

    Parameters:
    observed (Sequence[Number]): Observed non-negative counts (len >= 2).
    expected (Optional[Sequence[Number]]): Positive expected counts, or None
        for a uniform expected distribution matching sum(observed).

    Returns:
    Dict[str, float]: chi_square_statistic, degrees_of_freedom, and p_value.

    Examples:
    >>> res = chi_square_goodness_of_fit([25, 25, 25, 25])
    >>> (res["chi_square_statistic"], res["p_value"])
    (0.0, 1.0)
    """
    obs = _validate_nonneg_vector(observed, "observed", allow_zero=True)
    total_obs = sum(obs)
    if total_obs <= 0.0:
        raise ValueError("Sum of observed counts must be positive.")

    if expected is None:
        exp = [total_obs / len(obs)] * len(obs)
    else:
        exp = _validate_nonneg_vector(expected, "expected", allow_zero=False)
        if len(exp) != len(obs):
            raise ValueError("observed and expected must have equal length.")

    stat = sum(
        ((o_val - e_val) * (o_val - e_val)) / e_val
        for o_val, e_val in zip(obs, exp)
    )
    df_val = len(obs) - 1
    p_val = regularized_upper_gamma(0.5 * df_val, 0.5 * stat)
    return {
        "chi_square_statistic": stat,
        "degrees_of_freedom": df_val,
        "p_value": max(0.0, min(1.0, p_val)),
    }


def _validate_contingency_table(
    contingency_table: Sequence[Sequence[Number]],
) -> List[List[float]]:
    """Validate a rectangular r x c (r, c >= 2) non-negative count matrix."""
    if not isinstance(contingency_table, (list, tuple)):
        raise TypeError("contingency_table must be a list or tuple of rows.")
    rows = len(contingency_table)
    if rows < 2 or rows > MAX_TABLE_DIM:
        raise ValueError(
            f"contingency_table must have between 2 and {MAX_TABLE_DIM} rows."
        )

    first_row = contingency_table[0]
    if not isinstance(first_row, (list, tuple)):
        raise TypeError("Each row in contingency_table must be list/tuple.")
    cols = len(first_row)
    if cols < 2 or cols > MAX_TABLE_DIM:
        raise ValueError(
            f"contingency_table must have 2 to {MAX_TABLE_DIM} columns."
        )

    table: List[List[float]] = []
    for r_idx, row in enumerate(contingency_table):
        if not isinstance(row, (list, tuple)):
            raise TypeError(
                "Each row in contingency_table must be list/tuple."
            )
        if len(row) != cols:
            raise ValueError("All rows must have equal column counts.")
        table.append(
            [
                float(
                    validate_real_number(
                        val, name=f"table[{r_idx}][{c_idx}]", min_value=0.0
                    )
                )
                for c_idx, val in enumerate(row)
            ]
        )
    return table


def _expected_and_chi_stat(
    table: List[List[float]],
) -> tuple:
    """Compute expected counts matrix and chi-square statistic for table."""
    row_sums = [sum(row) for row in table]
    col_sums = [
        sum(table[r][c] for r in range(len(table)))
        for c in range(len(table[0]))
    ]
    grand_total = sum(row_sums)
    if grand_total <= 0.0:
        raise ValueError("Contingency table total count must be positive.")
    if any(r_sum <= 0.0 for r_sum in row_sums) or any(
        c_sum <= 0.0 for c_sum in col_sums
    ):
        raise ValueError("Every row and column total must be positive.")

    expected_table: List[List[float]] = []
    stat = 0.0
    for r_idx, row in enumerate(table):
        exp_row: List[float] = []
        for c_idx, obs_val in enumerate(row):
            exp_val = (row_sums[r_idx] * col_sums[c_idx]) / grand_total
            exp_row.append(exp_val)
            diff = obs_val - exp_val
            stat += (diff * diff) / exp_val
        expected_table.append(exp_row)
    return expected_table, stat


def chi_square_independence(
    contingency_table: Sequence[Sequence[Number]],
) -> Dict[str, Any]:
    """
    Perform Pearson's chi-square test of independence on an r x c table.

    Parameters:
    contingency_table (Sequence[Sequence[Number]]): r x c observed counts
        with r >= 2 and c >= 2.

    Returns:
    Dict[str, Any]: chi_square_statistic, degrees_of_freedom, p_value, and
        expected frequency matrix.

    Examples:
    >>> res = chi_square_independence([[20, 20], [30, 30]])
    >>> (res["degrees_of_freedom"], res["p_value"])
    (1, 1.0)
    """
    table = _validate_contingency_table(contingency_table)
    expected_table, stat = _expected_and_chi_stat(table)
    df_val = (len(table) - 1) * (len(table[0]) - 1)
    p_val = regularized_upper_gamma(0.5 * df_val, 0.5 * stat)
    return {
        "chi_square_statistic": stat,
        "degrees_of_freedom": df_val,
        "p_value": max(0.0, min(1.0, p_val)),
        "expected": expected_table,
    }
