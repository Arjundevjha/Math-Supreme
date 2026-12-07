# Shannon entropy H(X) for discrete probability distributions
"""Shannon entropy and internal logarithm helpers without standard math."""
from typing import Sequence, Union

from Math.Probability_and_Statistics.Probability_Axioms.addition_rule import (
    MAX_EVENTS,
    validate_probability,
)
from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
LN_2 = 0.6931471805599453


def natural_log(x: Number) -> float:
    """
    Compute the natural logarithm ln(x) for x > 0 using range reduction
    and the series ln(m) = 2 * sum(((m - 1)/(m + 1))^(2k + 1) / (2k + 1)).

    Parameters:
    x (Number): Positive finite number.

    Returns:
    float: Natural logarithm ln(x).
    """
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError("x must be a numeric value (int or float).")
    if not NEG_INF < x < POS_INF or x <= 0.0:
        raise ValueError("x must be a finite positive number.")
    if x == 1.0:
        return 0.0

    m = float(x)
    k = 0
    while m >= 1.5:
        m *= 0.5
        k += 1
    while m < 0.5:
        m *= 2.0
        k -= 1

    z = (m - 1.0) / (m + 1.0)
    z_sq = z * z
    term = z
    total = 0.0
    for idx in range(50):
        delta = term / (2 * idx + 1)
        total += delta
        if abs(delta) < 1e-16:
            break
        term *= z_sq

    return 2.0 * total + k * LN_2


def log_base(x: Number, base: Number = 2.0) -> float:
    """
    Compute log_base(x) = ln(x) / ln(base) for x > 0 and base > 0, base != 1.

    Parameters:
    x (Number): Positive finite value.
    base (Number): Logarithm base (> 0, != 1).

    Returns:
    float: Logarithm of x to the given base.
    """
    if isinstance(base, bool) or not isinstance(base, (int, float)):
        raise TypeError("base must be a numeric value (int or float).")
    if not NEG_INF < base < POS_INF or base <= 0.0 or base == 1.0:
        raise ValueError("base must be finite, positive, and not equal to 1.")
    return natural_log(x) / natural_log(base)


def shannon_entropy(
    probabilities: Sequence[Number], base: Number = 2.0
) -> float:
    """
    Compute the Shannon entropy H(X) = -sum(p_i * log_base(p_i)) of a
    discrete probability distribution.

    Parameters:
    probabilities (Sequence[Number]): Discrete probabilities summing to 1.
    base (Number): Logarithm base (default: 2.0 for bits).

    Returns:
    float: Non-negative Shannon entropy H(X).

    Examples:
    >>> round(shannon_entropy([0.5, 0.5]), 6)
    1.0
    """
    if not isinstance(probabilities, (list, tuple)):
        raise TypeError("probabilities must be a list or tuple.")
    if not probabilities:
        raise ValueError("probabilities cannot be empty.")
    if len(probabilities) > MAX_EVENTS:
        raise ValueError(
            f"Number of outcomes exceeds maximum limit of {MAX_EVENTS}."
        )

    probs = [validate_probability(p, "probability") for p in probabilities]
    if abs(sum(probs) - 1.0) > 1e-9:
        raise ValueError("Sum of probabilities must equal 1.0.")

    # Validate base even if all probabilities are 0 or 1
    _ = log_base(2.0, base)

    entropy = 0.0
    for p in probs:
        if p > 0.0:
            entropy -= p * log_base(p, base)
    return max(0.0, entropy)
