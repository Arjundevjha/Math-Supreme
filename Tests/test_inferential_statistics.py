"""Unit tests for inferential statistics tests and confidence intervals."""
import pytest

from Math.Probability_and_Statistics.Inferential_Statistics import (
    chi_square_cdf,
    chi_square_goodness_of_fit,
    chi_square_independence,
    f_distribution_sf,
    inverse_standard_normal,
    one_sample_t_test,
    one_sample_z_test,
    one_way_anova,
    required_sample_size_z,
    student_t_cdf,
    z_confidence_interval,
    z_critical_value,
)
from Math.utils.math_utils import POS_INF


def test_z_confidence_intervals_and_z_test():
    """Verify inverse normal, critical Z, Z-CI, Z-test, and sample size."""
    assert inverse_standard_normal(0.5) == 0.0
    assert z_critical_value(0.95) == pytest.approx(1.9599639845, rel=1e-7)
    assert z_critical_value(0.99) == pytest.approx(2.5758293035, rel=1e-7)

    lo, hi = z_confidence_interval(100.0, 15.0, 25, 0.95)
    assert lo == pytest.approx(94.120108, rel=1e-5)
    assert hi == pytest.approx(105.879892, rel=1e-5)

    res_two = one_sample_z_test([104, 108, 100, 108], 100.0, 4.0)
    assert res_two["sample_mean"] == pytest.approx(105.0)
    assert res_two["standard_error"] == pytest.approx(2.0)
    assert res_two["z_statistic"] == pytest.approx(2.5)
    assert res_two["p_value"] == pytest.approx(0.01241933, rel=1e-5)

    res_gt = one_sample_z_test(
        [104, 108, 100, 108], 100.0, 4.0, alternative="greater"
    )
    assert res_gt["p_value"] == pytest.approx(res_two["p_value"] / 2.0)
    res_lt = one_sample_z_test(
        [104, 108, 100, 108], 100.0, 4.0, alternative="less"
    )
    assert res_gt["p_value"] + res_lt["p_value"] == pytest.approx(1.0)

    assert required_sample_size_z(15.0, 3.0, 0.95) == 97


def test_student_t_and_one_sample_t_test():
    """Verify Student-t CDF symmetry and one-sample t-test results."""
    assert student_t_cdf(0.0, 10) == 0.5
    assert student_t_cdf(-2.0, 5) + student_t_cdf(2.0, 5) == pytest.approx(
        1.0
    )
    # Textbook 97.5th percentile for df=9 is 2.262157
    assert student_t_cdf(2.262157, 9) == pytest.approx(0.975, abs=1e-5)

    res = one_sample_t_test([2, 4, 6, 8], 5.0)
    assert res["t_statistic"] == pytest.approx(0.0)
    assert res["degrees_of_freedom"] == 3
    assert res["p_value"] == pytest.approx(1.0)

    res_alt = one_sample_t_test([10, 12, 14, 16, 18], 10.0)
    assert res_alt["t_statistic"] == pytest.approx(2.82842712, rel=1e-6)
    assert res_alt["p_value"] == pytest.approx(0.04742066, rel=1e-4)

    res_gt = one_sample_t_test(
        [10, 12, 14, 16, 18], 10.0, alternative="greater"
    )
    assert res_gt["p_value"] == pytest.approx(res_alt["p_value"] / 2.0)


def test_chi_square_tests():
    """Verify chi-square CDF, goodness-of-fit, and 2x2 independence."""
    assert chi_square_cdf(0.0, 4) == 0.0
    assert chi_square_cdf(3.841459, 1) == pytest.approx(0.95, abs=1e-5)

    gof = chi_square_goodness_of_fit([30, 20, 25, 25], [25, 25, 25, 25])
    assert gof["chi_square_statistic"] == pytest.approx(2.0)
    assert gof["degrees_of_freedom"] == 3
    assert gof["p_value"] == pytest.approx(0.5724067, rel=1e-5)

    indep = chi_square_independence([[30, 10], [10, 30]])
    assert indep["chi_square_statistic"] == pytest.approx(20.0)
    assert indep["degrees_of_freedom"] == 1
    for row in indep["expected"]:
        assert row == pytest.approx([20.0, 20.0])
    assert indep["p_value"] < 1e-4


def test_one_way_anova():
    """Verify F-distribution survival function and one-way ANOVA."""
    assert f_distribution_sf(0.0, 2, 6) == 1.0
    res = one_way_anova([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert res["ss_between"] == pytest.approx(54.0)
    assert res["ss_within"] == pytest.approx(6.0)
    assert res["df_between"] == 2
    assert res["df_within"] == 6
    assert res["ms_between"] == pytest.approx(27.0)
    assert res["ms_within"] == pytest.approx(1.0)
    assert res["f_statistic"] == pytest.approx(27.0)
    assert res["p_value"] == pytest.approx(0.0009996, rel=1e-3)


def test_inferential_stats_validation():
    """Verify strict domain, typing, and edge error handling."""
    with pytest.raises(ValueError):
        inverse_standard_normal(1.0)
    with pytest.raises(ValueError):
        z_critical_value(0.0)
    with pytest.raises(ValueError):
        one_sample_z_test([1, 2], 1.0, 2.0, alternative="invalid")
    with pytest.raises(TypeError):
        one_sample_z_test([1, 2], 1.0, 2.0, alternative=123)
    with pytest.raises(ValueError):
        required_sample_size_z(1.0, 0.0)

    with pytest.raises(ValueError):
        student_t_cdf(POS_INF, 5)
    with pytest.raises(ValueError):
        one_sample_t_test([5, 5, 5], 5.0)
    with pytest.raises(ValueError):
        one_sample_t_test([1], 1.0)

    with pytest.raises(ValueError):
        chi_square_goodness_of_fit([0, 0, 0])
    with pytest.raises(ValueError):
        chi_square_goodness_of_fit([10, 10], [10, 0])
    with pytest.raises(ValueError):
        chi_square_independence([[1, 2], [3]])
    with pytest.raises(ValueError):
        chi_square_independence([[0, 0], [5, 5]])

    with pytest.raises(ValueError):
        one_way_anova([[1, 2]])
    with pytest.raises(ValueError):
        one_way_anova([[1], [2], [3]])
    with pytest.raises(ValueError):
        one_way_anova([[2, 2], [4, 4]])
