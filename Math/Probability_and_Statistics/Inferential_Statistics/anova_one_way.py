# F-distribution survival function and one-way ANOVA test
"""One-way Analysis of Variance (ANOVA) and F-distribution p-values."""
from typing import Dict, List, Sequence, Union

from Math.Numerical_Methods.Special_Functions.beta_function import (
    regularized_incomplete_beta,
)
from Math.Probability_and_Statistics.Descriptive_Statistics.mean import mean
from Math.utils.math_utils import (
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_GROUPS = 500
MAX_DF = 1000000


def f_distribution_sf(
    f_stat: Number, df_between: int, df_within: int
) -> float:
    """
    Compute the upper-tail survival probability P(F >= f_stat).

    Parameters:
    f_stat (Number): F-test statistic.
    df_between (int): Numerator degrees of freedom (1 <= df1 <= 1000000).
    df_within (int): Denominator degrees of freedom (1 <= df2 <= 1000000).

    Returns:
    float: Upper-tail probability (p-value) in [0.0, 1.0].

    Examples:
    >>> f_distribution_sf(0.0, 2, 10)
    1.0
    """
    f_val = float(validate_real_number(f_stat, name="f_stat"))
    df1 = validate_integer(
        df_between, name="df_between", min_value=1, max_value=MAX_DF
    )
    df2 = validate_integer(
        df_within, name="df_within", min_value=1, max_value=MAX_DF
    )
    if f_val <= 0.0:
        return 1.0

    x_val = df2 / (df2 + df1 * f_val)
    return max(
        0.0,
        min(1.0, regularized_incomplete_beta(x_val, 0.5 * df2, 0.5 * df1)),
    )


def _validate_anova_groups(
    groups: Sequence[Sequence[Number]],
) -> tuple:
    """Validate ANOVA sample groups and return (group_lists, flat_values)."""
    if not isinstance(groups, (list, tuple)):
        raise TypeError("groups must be a list or tuple of sample sequences.")
    num_groups = len(groups)
    if num_groups < 2 or num_groups > MAX_GROUPS:
        raise ValueError(
            f"groups must contain between 2 and {MAX_GROUPS} groups."
        )

    validated_groups: List[List[float]] = []
    all_values: List[float] = []
    for idx, grp in enumerate(groups):
        clean = [
            float(val)
            for val in validate_numeric_sequence(
                grp, name=f"groups[{idx}]", min_length=1
            )
        ]
        validated_groups.append(clean)
        all_values.extend(clean)

    if len(all_values) <= num_groups:
        raise ValueError(
            "Total observations must exceed the number of groups."
        )
    return validated_groups, all_values


def one_way_anova(groups: Sequence[Sequence[Number]]) -> Dict[str, float]:
    """
    Perform a one-way Analysis of Variance (ANOVA) across >= 2 groups.

    Parameters:
    groups (Sequence[Sequence[Number]]): Sequence of non-empty sample groups.

    Returns:
    Dict[str, float]: f_statistic, p_value, df_between, df_within,
        ss_between, ss_within, ms_between, and ms_within.

    Examples:
    >>> res = one_way_anova([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    >>> (round(res["f_statistic"], 4), res["df_between"], res["df_within"])
    (27.0, 2, 6)
    """
    validated_groups, all_values = _validate_anova_groups(groups)
    grand_mean = mean(all_values)
    ss_between = 0.0
    ss_within = 0.0
    for grp in validated_groups:
        grp_mean = mean(grp)
        diff = grp_mean - grand_mean
        ss_between += len(grp) * diff * diff
        ss_within += sum((val - grp_mean) * (val - grp_mean) for val in grp)

    df_between = len(validated_groups) - 1
    df_within = len(all_values) - len(validated_groups)
    ms_between = ss_between / df_between
    ms_within = ss_within / df_within
    if ms_within == 0.0:
        raise ValueError(
            "Within-group variance is zero; ANOVA F-statistic is undefined."
        )

    f_stat = ms_between / ms_within
    return {
        "f_statistic": f_stat,
        "p_value": f_distribution_sf(f_stat, df_between, df_within),
        "df_between": df_between,
        "df_within": df_within,
        "ss_between": ss_between,
        "ss_within": ss_within,
        "ms_between": ms_between,
        "ms_within": ms_within,
    }
