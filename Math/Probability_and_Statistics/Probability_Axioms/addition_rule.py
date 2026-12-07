# Addition rule of probability for general and mutually exclusive events
"""Addition rule and mutually exclusive union in probability theory."""
from typing import Sequence, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
MAX_EVENTS = 100000


def validate_probability(value: Number, name: str = "probability") -> float:
    """
    Validate that a value is a finite probability in [0, 1].

    Parameters:
    value (Number): Numeric probability value.
    name (str): Parameter name for error messages.

    Returns:
    float: Validated probability in [0.0, 1.0].
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    val = float(value)
    if not 0.0 <= val <= 1.0:
        raise ValueError(f"{name} must be between 0 and 1 inclusive.")
    return val


def addition_rule(
    p_a: Number, p_b: Number, p_a_and_b: Number = 0.0
) -> float:
    """
    Compute P(A U B) = P(A) + P(B) - P(A and B).

    Parameters:
    p_a (Number): Probability of event A in [0, 1].
    p_b (Number): Probability of event B in [0, 1].
    p_a_and_b (Number): Joint probability P(A and B) in [0, 1] (default: 0.0).

    Returns:
    float: Union probability P(A U B) in [0.0, 1.0].

    Examples:
    >>> addition_rule(0.5, 0.4, 0.2)
    0.7
    """
    pa = validate_probability(p_a, "p_a")
    pb = validate_probability(p_b, "p_b")
    pab = validate_probability(p_a_and_b, "p_a_and_b")

    if pab > min(pa, pb) + 1e-12:
        raise ValueError("p_a_and_b cannot exceed min(p_a, p_b).")
    union = pa + pb - pab
    if union > 1.0 + 1e-12:
        raise ValueError("Total union probability cannot exceed 1.0.")
    return max(0.0, min(1.0, union))


def mutually_exclusive_union(probabilities: Sequence[Number]) -> float:
    """
    Compute P(A_1 U A_2 U ... U A_n) for mutually exclusive events.

    Parameters:
    probabilities (Sequence[Number]): Sequence of event probabilities.

    Returns:
    float: Sum of probabilities in [0.0, 1.0].

    Examples:
    >>> mutually_exclusive_union([0.2, 0.3, 0.4])
    0.9
    """
    if not isinstance(probabilities, (list, tuple)):
        raise TypeError("probabilities must be a list or tuple.")
    if not probabilities:
        raise ValueError("probabilities cannot be empty.")
    if len(probabilities) > MAX_EVENTS:
        raise ValueError(
            f"Number of events exceeds maximum limit of {MAX_EVENTS}."
        )

    total = 0.0
    for prob in probabilities:
        total += validate_probability(prob, "probability")
    if total > 1.0 + 1e-12:
        raise ValueError(
            "Sum of mutually exclusive probabilities cannot exceed 1.0."
        )
    return min(1.0, total)
