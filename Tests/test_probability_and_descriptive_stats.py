"""Unit tests for Probability Axioms and Descriptive Statistics extensions."""
import pytest

from Math.Probability_and_Statistics.Descriptive_Statistics.five_number_summary import (
    five_number_summary,
)
from Math.Probability_and_Statistics.Descriptive_Statistics.variance_std_dev import (
    standard_deviation,
    variance,
)
from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    addition_rule,
    mutually_exclusive_union,
)
from Math.Probability_and_Statistics.Probability_Axioms.bayes_theorem import (
    bayes_posterior_distribution,
    bayes_theorem,
)
from Math.Probability_and_Statistics.Probability_Axioms.conditional_probability import (
    conditional_probability,
    joint_probability,
)
from Math.Probability_and_Statistics.Probability_Axioms.total_probability import (
    law_of_total_probability,
)


def test_addition_rule_and_union():
    assert addition_rule(0.5, 0.4, 0.2) == pytest.approx(0.7)
    assert addition_rule(0.3, 0.5) == pytest.approx(0.8)
    assert mutually_exclusive_union([0.2, 0.3, 0.4]) == pytest.approx(0.9)

    with pytest.raises(ValueError):
        addition_rule(0.5, 0.4, 0.6)
    with pytest.raises(ValueError):
        mutually_exclusive_union([0.6, 0.5])
    with pytest.raises(TypeError):
        addition_rule(True, 0.5)


def test_conditional_and_joint_probability():
    assert conditional_probability(0.15, 0.5) == pytest.approx(0.3)
    assert joint_probability(0.6, 0.5) == pytest.approx(0.3)

    with pytest.raises(ValueError):
        conditional_probability(0.2, 0.0)
    with pytest.raises(ValueError):
        conditional_probability(0.6, 0.5)


def test_total_probability_and_bayes():
    # Classic medical test: 1% prevalence, 90% sensitivity, 9% false positive
    priors = [0.01, 0.99]
    likelihoods = [0.90, 0.09]
    marginal = law_of_total_probability(priors, likelihoods)
    assert marginal == pytest.approx(0.0981)

    posterior = bayes_theorem(0.01, 0.90, marginal)
    assert posterior == pytest.approx(0.009 / 0.0981)

    dist = bayes_posterior_distribution(priors, likelihoods)
    assert sum(dist) == pytest.approx(1.0)
    assert dist[0] == pytest.approx(posterior)

    with pytest.raises(ValueError):
        law_of_total_probability([0.4, 0.4], [0.5, 0.5])
    with pytest.raises(ValueError):
        bayes_theorem(0.5, 0.9, 0.1)


def test_variance_and_std_dev():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    assert variance(data) == pytest.approx(4.0)
    assert standard_deviation(data) == pytest.approx(2.0)
    assert variance(data, sample=True) == pytest.approx(32.0 / 7.0)
    assert standard_deviation(data, sample=True) == pytest.approx(
        (32.0 / 7.0) ** 0.5
    )

    with pytest.raises(ValueError):
        variance([])
    with pytest.raises(ValueError):
        variance([5], sample=True)
    with pytest.raises(TypeError):
        variance([1, True])
    with pytest.raises(ValueError):
        variance([1, float("nan")])


def test_five_number_summary():
    # Odd length
    odd = five_number_summary([7, 1, 5, 3, 2, 6, 4])
    assert odd == {
        "min": 1.0,
        "q1": 2.0,
        "median": 4.0,
        "q3": 6.0,
        "max": 7.0,
        "iqr": 4.0,
    }

    # Even length
    even = five_number_summary([10, 20, 30, 40])
    assert even == {
        "min": 10.0,
        "q1": 15.0,
        "median": 25.0,
        "q3": 35.0,
        "max": 40.0,
        "iqr": 20.0,
    }

    # Single element
    single = five_number_summary([42])
    assert single["iqr"] == 0.0
    assert single["median"] == 42.0

    with pytest.raises(ValueError):
        five_number_summary([])
