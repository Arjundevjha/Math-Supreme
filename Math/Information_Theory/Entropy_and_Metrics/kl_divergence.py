# Kullback-Leibler divergence D_KL(P || Q)
"""Kullback-Leibler divergence between two discrete distributions."""
from typing import Sequence, Union

from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    log_base,
)
from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    MAX_EVENTS,
    validate_probability,
)

Number = Union[int, float]


def kl_divergence(
    p_dist: Sequence[Number],
    q_dist: Sequence[Number],
    base: Number = 2.0,
) -> float:
    """
    Compute the Kullback-Leibler divergence D_KL(P || Q) =
    sum(p_i * log_base(p_i / q_i)).

    Parameters:
    p_dist (Sequence[Number]): True probability distribution P summing to 1.
    q_dist (Sequence[Number]): Reference distribution Q summing to 1.
    base (Number): Logarithm base (default: 2.0 for bits).

    Returns:
    float: Non-negative KL divergence D_KL(P || Q).

    Examples:
    >>> kl_divergence([0.5, 0.5], [0.5, 0.5])
    0.0
    """
    if not isinstance(p_dist, (list, tuple)) or not isinstance(
        q_dist, (list, tuple)
    ):
        raise TypeError("p_dist and q_dist must be lists or tuples.")
    if not p_dist or len(p_dist) != len(q_dist):
        raise ValueError(
            "p_dist and q_dist must be non-empty and of equal length."
        )
    if len(p_dist) > MAX_EVENTS:
        raise ValueError(
            f"Distribution length exceeds maximum limit of {MAX_EVENTS}."
        )

    p_vals = [validate_probability(p, "p_dist") for p in p_dist]
    q_vals = [validate_probability(q, "q_dist") for q in q_dist]

    if abs(sum(p_vals) - 1.0) > 1e-9 or abs(sum(q_vals) - 1.0) > 1e-9:
        raise ValueError("Both p_dist and q_dist must sum to 1.0.")

    _ = log_base(2.0, base)

    divergence = 0.0
    for p_i, q_i in zip(p_vals, q_vals):
        if p_i > 0.0:
            if q_i == 0.0:
                raise ValueError(
                    "q_dist cannot be zero where p_dist is positive."
                )
            divergence += p_i * log_base(p_i / q_i, base)
    return max(0.0, divergence)
