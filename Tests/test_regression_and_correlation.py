"""Unit tests for linear regression, Pearson, and Spearman correlation."""
import pytest

from Math.Probability_and_Statistics.Regression_and_Correlation.linear_regression import (
    predict_linear,
    simple_linear_regression,
)
from Math.Probability_and_Statistics.Regression_and_Correlation.pearson_correlation import (
    covariance,
    pearson_correlation,
)
from Math.Probability_and_Statistics.Regression_and_Correlation.spearman_rank import (
    assign_ranks,
    spearman_rank_correlation,
)


def test_linear_regression_and_predict():
    # Exact line y = 2x + 1
    model = simple_linear_regression([1, 2, 3, 4], [3, 5, 7, 9])
    assert model["slope"] == pytest.approx(2.0)
    assert model["intercept"] == pytest.approx(1.0)
    assert model["r_squared"] == pytest.approx(1.0)
    assert model["mse"] == pytest.approx(0.0)

    preds = predict_linear([0, 5], model["slope"], model["intercept"])
    assert preds == pytest.approx([1.0, 11.0])

    # Constant x rejected
    with pytest.raises(ValueError):
        simple_linear_regression([2, 2, 2], [1, 2, 3])
    with pytest.raises(TypeError):
        predict_linear([1, 2], True, 0.0)


def test_covariance_and_pearson():
    assert covariance([1, 2, 3], [2, 4, 6], sample=True) == pytest.approx(2.0)
    assert covariance([1, 2, 3], [2, 4, 6], sample=False) == pytest.approx(
        4.0 / 3.0
    )
    assert pearson_correlation([1, 2, 3, 4], [2, 4, 6, 8]) == pytest.approx(
        1.0
    )
    assert pearson_correlation([1, 2, 3, 4], [8, 6, 4, 2]) == pytest.approx(
        -1.0
    )

    with pytest.raises(ValueError):
        pearson_correlation([1, 1, 1], [1, 2, 3])
    with pytest.raises(ValueError):
        pearson_correlation([1, 2], [1, 2, 3])
    with pytest.raises(TypeError):
        pearson_correlation([1, True], [2, 3])


def test_spearman_rank_and_ties():
    assert assign_ranks([10, 30, 20, 20]) == [1.0, 4.0, 2.5, 2.5]
    # Strictly monotonic non-linear relationship => rho = 1.0
    assert spearman_rank_correlation(
        [1, 2, 3, 4, 5], [1, 8, 27, 64, 125]
    ) == pytest.approx(1.0)
    # Reversed monotonic => rho = -1.0
    assert spearman_rank_correlation(
        [1, 2, 3, 4], [100, 50, 10, 1]
    ) == pytest.approx(-1.0)
    # Tied values
    rho_tied = spearman_rank_correlation([1, 2, 2, 4], [10, 20, 20, 40])
    assert rho_tied == pytest.approx(1.0)
