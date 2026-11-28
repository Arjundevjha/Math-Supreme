# Law of Total Probability over a partition of the sample space
"""Law of Total Probability for partitioned hypothesis spaces."""
from typing import Sequence, Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    MAX_EVENTS,
    validate_probability,
)

Number = Union[int, float]


def law_of_total_probability(
    priors: Sequence[Number], likelihoods: Sequence[Number]
) -> float:
    """
    Compute P(B) = sum(P(A_i) * P(B | A_i)) over a partition {A_i}.

    Parameters:
    priors (Sequence[Number]): Prior probabilities P(A_i) summing to 1.
    likelihoods (Sequence[Number]): Conditional probabilities P(B | A_i).

    Returns:
    float: Total probability P(B) in [0.0, 1.0].

    Examples:
    >>> round(law_of_total_probability([0.3, 0.7], [0.2, 0.5]), 4)
    0.41
    """
    if not isinstance(priors, (list, tuple)) or not isinstance(
        likelihoods, (list, tuple)
    ):
        raise TypeError("priors and likelihoods must be lists or tuples.")
    if not priors or len(priors) != len(likelihoods):
        raise ValueError(
            "priors and likelihoods must be non-empty and of equal length."
        )
    if len(priors) > MAX_EVENTS:
        raise ValueError(
            f"Number of hypotheses exceeds maximum limit of {MAX_EVENTS}."
        )

    prior_vals = [validate_probability(p, "prior") for p in priors]
    like_vals = [validate_probability(lk, "likelihood") for lk in likelihoods]

    if abs(sum(prior_vals) - 1.0) > 1e-9:
        raise ValueError("Sum of prior probabilities must equal 1.0.")

    total = sum(p * lk for p, lk in zip(prior_vals, like_vals))
    return min(1.0, max(0.0, total))
