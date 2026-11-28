# Conditional probability and joint probability calculations
"""Conditional probability P(A|B) and joint probability P(A and B)."""
from typing import Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    validate_probability,
)

Number = Union[int, float]


def conditional_probability(p_a_and_b: Number, p_b: Number) -> float:
    """
    Compute conditional probability P(A|B) = P(A and B) / P(B).

    Parameters:
    p_a_and_b (Number): Joint probability P(A and B) in [0, 1].
    p_b (Number): Conditioning event probability P(B) in (0, 1].

    Returns:
    float: Conditional probability P(A|B) in [0.0, 1.0].

    Examples:
    >>> conditional_probability(0.15, 0.5)
    0.3
    """
    pab = validate_probability(p_a_and_b, "p_a_and_b")
    pb = validate_probability(p_b, "p_b")
    if pb == 0.0:
        raise ValueError("Conditioning probability p_b must be greater than 0.")
    if pab > pb + 1e-12:
        raise ValueError("p_a_and_b cannot exceed p_b.")
    return min(1.0, pab / pb)


def joint_probability(p_a_given_b: Number, p_b: Number) -> float:
    """
    Compute joint probability P(A and B) = P(A|B) * P(B).

    Parameters:
    p_a_given_b (Number): Conditional probability P(A|B) in [0, 1].
    p_b (Number): Probability P(B) in [0, 1].

    Returns:
    float: Joint probability P(A and B) in [0.0, 1.0].

    Examples:
    >>> joint_probability(0.6, 0.5)
    0.3
    """
    pagb = validate_probability(p_a_given_b, "p_a_given_b")
    pb = validate_probability(p_b, "p_b")
    return pagb * pb
