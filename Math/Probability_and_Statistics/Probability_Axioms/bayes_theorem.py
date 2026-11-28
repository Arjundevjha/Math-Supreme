# Bayes' Theorem for updating prior probabilities given evidence
"""Bayes' theorem for single-hypothesis and full-distribution updates."""
from typing import List, Sequence, Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)
from Math.Probability_and_Statistics.Probability_Axioms.total_probability import (
    law_of_total_probability,
)

Number = Union[int, float]


def bayes_theorem(
    prior: Number, likelihood: Number, marginal: Number
) -> float:
    """
    Compute posterior probability P(A|B) = P(B|A) * P(A) / P(B).

    Parameters:
    prior (Number): Prior probability P(A) in [0, 1].
    likelihood (Number): Likelihood P(B|A) in [0, 1].
    marginal (Number): Marginal probability P(B) in (0, 1].

    Returns:
    float: Posterior probability P(A|B) in [0.0, 1.0].

    Examples:
    >>> round(bayes_theorem(0.01, 0.9, 0.098), 4)
    0.0918
    """
    p_a = validate_probability(prior, "prior")
    p_b_given_a = validate_probability(likelihood, "likelihood")
    p_b = validate_probability(marginal, "marginal")

    if p_b == 0.0:
        raise ValueError("marginal probability must be greater than 0.")
    posterior = (p_b_given_a * p_a) / p_b
    if posterior > 1.0 + 1e-12:
        raise ValueError(
            "Posterior exceeds 1.0; inputs are inconsistent with Bayes' rule."
        )
    return min(1.0, posterior)


def bayes_posterior_distribution(
    priors: Sequence[Number], likelihoods: Sequence[Number]
) -> List[float]:
    """
    Compute the posterior probability distribution P(A_i | B) for all
    hypotheses A_i in a partition.

    Parameters:
    priors (Sequence[Number]): Prior probabilities P(A_i) summing to 1.
    likelihoods (Sequence[Number]): Likelihoods P(B | A_i).

    Returns:
    List[float]: Posterior probabilities P(A_i | B) summing to 1.0.

    Examples:
    >>> [round(x, 4) for x in bayes_posterior_distribution([0.5, 0.5], [0.8, 0.2])]
    [0.8, 0.2]
    """
    marginal = law_of_total_probability(priors, likelihoods)
    if marginal == 0.0:
        raise ValueError(
            "Marginal probability is zero; posterior distribution is undefined."
        )
    return [
        bayes_theorem(p, lk, marginal) for p, lk in zip(priors, likelihoods)
    ]
