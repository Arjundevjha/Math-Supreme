"""Unit tests for probability distributions and the Central Limit Theorem."""
import pytest

from Math.Probability_and_Statistics.Distributions import (
    binomial_cdf,
    binomial_pmf,
    binomial_stats,
    clt_from_population,
    clt_sample_mean_cdf,
    clt_sample_mean_probability,
    error_function,
    exp_real,
    exponential_cdf,
    exponential_pdf,
    exponential_quantile,
    exponential_stats,
    geometric_cdf,
    geometric_pmf,
    geometric_stats,
    normal_cdf,
    normal_interval_probability,
    normal_pdf,
    poisson_cdf,
    poisson_pmf,
    poisson_stats,
    standard_error,
    uniform_cdf,
    uniform_pdf,
    uniform_quantile,
    uniform_stats,
    z_score,
)
from Math.utils.math_utils import NEG_INF, PI, POS_INF


def test_normal_distribution_and_helpers():
    """Verify exp_real, error_function, Z-score, PDF, CDF, and intervals."""
    assert exp_real(0) == 1.0
    assert exp_real(-800.0) == 0.0
    assert exp_real(1.0) == pytest.approx(2.718281828459045, rel=1e-12)
    assert error_function(0) == 0.0
    assert error_function(1.0) == pytest.approx(
        -error_function(-1.0), abs=1e-12
    )

    assert z_score(15, mean=10, std_dev=2.5) == pytest.approx(2.0)
    assert normal_pdf(0.0) == pytest.approx(1.0 / ((2.0 * PI) ** 0.5))
    assert normal_cdf(5.0, mean=5.0, std_dev=2.0) == 0.5

    # Empirical 68-95-99.7 rule
    assert normal_interval_probability(-1, 1) == pytest.approx(
        0.6827, abs=1e-4
    )
    assert normal_interval_probability(-2, 2) == pytest.approx(
        0.9545, abs=1e-4
    )
    assert normal_interval_probability(-3, 3) == pytest.approx(
        0.9973, abs=1e-4
    )
    assert normal_interval_probability(2, 2) == pytest.approx(0.0)


def test_binomial_distribution():
    """Verify binomial PMF sums, edge probabilities, CDF, and moments."""
    assert binomial_pmf(4, 2, 0.5) == pytest.approx(0.375)
    assert binomial_pmf(5, 0, 0.0) == 1.0
    assert binomial_pmf(5, 2, 0.0) == 0.0
    assert binomial_pmf(5, 5, 1.0) == 1.0
    assert binomial_pmf(5, 4, 1.0) == 0.0

    total = sum(binomial_pmf(6, k, 0.35) for k in range(7))
    assert total == pytest.approx(1.0)
    assert binomial_cdf(6, -1, 0.35) == 0.0
    assert binomial_cdf(6, 6, 0.35) == 1.0
    assert binomial_cdf(6, 3, 0.35) == pytest.approx(
        sum(binomial_pmf(6, k, 0.35) for k in range(4))
    )

    stats = binomial_stats(10, 0.2)
    assert stats["mean"] == pytest.approx(2.0)
    assert stats["variance"] == pytest.approx(1.6)
    assert stats["std_dev"] == pytest.approx(1.6 ** 0.5)


def test_poisson_distribution():
    """Verify Poisson PMF, CDF recurrence, and moments."""
    assert poisson_pmf(0, 2.0) == pytest.approx(exp_real(-2.0))
    assert poisson_pmf(3, 2.0) == pytest.approx(
        exp_real(-2.0) * 8.0 / 6.0, rel=1e-12
    )
    assert poisson_cdf(-1, 2.0) == 0.0
    assert poisson_cdf(2, 2.0) == pytest.approx(
        poisson_pmf(0, 2.0) + poisson_pmf(1, 2.0) + poisson_pmf(2, 2.0)
    )
    # Tail probability for lambda=3 sums close to 1 by k=30
    assert poisson_cdf(30, 3.0) == pytest.approx(1.0, abs=1e-12)

    stats = poisson_stats(4.0)
    assert stats == {"mean": 4.0, "variance": 4.0, "std_dev": 2.0}


def test_exponential_distribution():
    """Verify exponential PDF, CDF, quantile round-trip, and stats."""
    assert exponential_pdf(-0.1, 2.0) == 0.0
    assert exponential_pdf(0.0, 2.0) == 2.0
    assert exponential_cdf(-0.1, 2.0) == 0.0
    assert exponential_quantile(0.0, 2.0) == 0.0

    for prob in (0.1, 0.5, 0.9):
        q_val = exponential_quantile(prob, 1.5)
        assert exponential_cdf(q_val, 1.5) == pytest.approx(prob, rel=1e-12)

    stats = exponential_stats(2.0)
    assert stats["mean"] == pytest.approx(0.5)
    assert stats["variance"] == pytest.approx(0.25)
    assert stats["std_dev"] == pytest.approx(0.5)
    assert exponential_cdf(stats["median"], 2.0) == pytest.approx(0.5)


def test_uniform_distribution():
    """Verify continuous uniform PDF, CDF, quantile, and moments."""
    assert uniform_pdf(0.0, 1.0, 3.0) == 0.0
    assert uniform_pdf(2.0, 1.0, 3.0) == pytest.approx(0.5)
    assert uniform_cdf(0.5, 1.0, 3.0) == 0.0
    assert uniform_cdf(1.5, 1.0, 3.0) == pytest.approx(0.25)
    assert uniform_cdf(4.0, 1.0, 3.0) == 1.0
    assert uniform_quantile(0.25, 1.0, 3.0) == pytest.approx(1.5)

    stats = uniform_stats(0.0, 12.0)
    assert stats["mean"] == pytest.approx(6.0)
    assert stats["variance"] == pytest.approx(12.0)
    assert stats["std_dev"] == pytest.approx(12.0 ** 0.5)


def test_geometric_distribution():
    """Verify 1-indexed geometric PMF, CDF, and moments."""
    assert geometric_pmf(1, 0.5) == pytest.approx(0.5)
    assert geometric_pmf(3, 0.5) == pytest.approx(0.125)
    assert geometric_pmf(1, 1.0) == 1.0
    assert geometric_pmf(2, 1.0) == 0.0
    assert geometric_cdf(0, 0.5) == 0.0
    assert geometric_cdf(3, 0.5) == pytest.approx(0.875)
    assert geometric_cdf(4, 1.0) == 1.0

    stats = geometric_stats(0.25)
    assert stats["mean"] == pytest.approx(4.0)
    assert stats["variance"] == pytest.approx(12.0)
    assert stats["std_dev"] == pytest.approx(12.0 ** 0.5)


def test_central_limit_theorem():
    """Verify standard error scaling, sample mean probabilities, and CLT."""
    assert standard_error(10.0, 25) == pytest.approx(2.0)
    assert clt_sample_mean_cdf(50.0, 50.0, 12.0, 36) == 0.5
    assert clt_sample_mean_probability(
        48.0, 52.0, 50.0, 12.0, 36
    ) == pytest.approx(0.6827, abs=1e-4)

    res = clt_from_population([2, 4, 4, 4, 5, 5, 7, 9], 4)
    assert res["population_mean"] == pytest.approx(5.0)
    assert res["population_std_dev"] == pytest.approx(2.0)
    assert res["standard_error"] == pytest.approx(1.0)


def test_distributions_validation_and_bounds():
    """Verify strict type, finiteness, range, and DoS bound enforcement."""
    with pytest.raises(TypeError):
        normal_pdf(True)
    with pytest.raises(ValueError):
        exp_real(POS_INF)
    with pytest.raises(ValueError):
        exp_real(710.0)
    with pytest.raises(ValueError):
        normal_cdf(0.0, std_dev=0.0)
    with pytest.raises(ValueError):
        normal_interval_probability(2.0, 1.0)

    with pytest.raises(ValueError):
        binomial_pmf(1001, 1, 0.5)
    with pytest.raises(ValueError):
        binomial_pmf(5, 6, 0.5)
    with pytest.raises(TypeError):
        binomial_pmf(True, 0, 0.5)

    with pytest.raises(ValueError):
        poisson_pmf(1001, 1.0)
    with pytest.raises(ValueError):
        poisson_pmf(1, 0.0)
    with pytest.raises(ValueError):
        poisson_stats(701.0)

    with pytest.raises(ValueError):
        exponential_pdf(1.0, 0.0)
    with pytest.raises(ValueError):
        exponential_quantile(1.0, 1.0)

    with pytest.raises(ValueError):
        uniform_pdf(1.0, 5.0, 5.0)
    with pytest.raises(ValueError):
        uniform_quantile(1.2, 0.0, 1.0)

    with pytest.raises(ValueError):
        geometric_pmf(0, 0.5)
    with pytest.raises(ValueError):
        geometric_pmf(1, 0.0)
    with pytest.raises(ValueError):
        geometric_pmf(100001, 0.5)

    with pytest.raises(ValueError):
        standard_error(1.0, 0)
    with pytest.raises(ValueError):
        standard_error(1.0, 10000001)
    with pytest.raises(ValueError):
        clt_from_population([5, 5, 5], 4)
    with pytest.raises(ValueError):
        clt_from_population([1, NEG_INF], 2)
