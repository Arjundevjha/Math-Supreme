"""Interval representation, validation, and formatting for inequalities."""
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple

from Math.utils.math_utils import NEG_INF, POS_INF, validate_real_number

MAX_COEFF_BOUND = 10**100
VALID_OPERATORS: Tuple[str, ...] = ("<", "<=", ">", ">=")
FLIP_OPERATOR: Dict[str, str] = {
    "<": ">",
    "<=": ">=",
    ">": "<",
    ">=": "<=",
}


def normalize_zero(value: float) -> float:
    """Convert signed negative zero ``-0.0`` to canonical ``0.0``."""
    return 0.0 if value == 0.0 else float(value)


def _format_bound(value: float) -> str:
    """Format an interval endpoint as ``'-inf'``, ``'inf'``, or number."""
    if value == NEG_INF:
        return "-inf"
    if value == POS_INF:
        return "inf"
    clean = normalize_zero(value)
    if clean.is_integer() and abs(clean) < 1e15:
        return str(int(clean))
    return f"{clean:.10g}"


@dataclass(frozen=True)
class Interval:
    """Immutable real-number interval with open/closed boundary flags."""

    lower: float
    upper: float
    lower_inclusive: bool
    upper_inclusive: bool

    def contains(self, x: float) -> bool:
        """
        Return ``True`` if finite real number ``x`` lies in this interval.

        Examples:
        >>> Interval(1.0, 5.0, True, False).contains(1.0)
        True
        """
        val = float(validate_real_number(x, "x"))
        above = val >= self.lower if self.lower_inclusive else val > self.lower
        below = val <= self.upper if self.upper_inclusive else val < self.upper
        return above and below

    def to_notation(self) -> str:
        """
        Format the interval in standard bracket/parenthesis notation.

        Examples:
        >>> Interval(1.0, 5.0, True, False).to_notation()
        '[1, 5)'
        """
        left = "[" if self.lower_inclusive else "("
        right = "]" if self.upper_inclusive else ")"
        return f"{left}{_format_bound(self.lower)}, {_format_bound(self.upper)}{right}"


def validate_operator(operator: object) -> str:
    """Validate an inequality comparison operator string."""
    if not isinstance(operator, str):
        raise TypeError("operator must be a string in {'<', '<=', '>', '>='}.")
    if operator not in VALID_OPERATORS:
        raise ValueError(
            "operator must be one of '<', '<=', '>', or '>='."
        )
    return operator


def validate_coeff(value: object, name: str) -> float:
    """Validate a finite numeric coefficient bounded by [-10^100, 10^100]."""
    num = validate_real_number(
        value,
        name,
        min_value=-MAX_COEFF_BOUND,
        max_value=MAX_COEFF_BOUND,
    )
    return float(num)


def validate_linear_params(
    a: object, b: object, operator: object, rhs: object
) -> Tuple[float, float, str, float]:
    """Validate linear parameters ``(a, b, operator, rhs)``."""
    return (
        validate_coeff(a, "a"),
        validate_coeff(b, "b"),
        validate_operator(operator),
        validate_coeff(rhs, "rhs"),
    )


def compare_values(lhs: float, operator: str, rhs: float) -> bool:
    """Evaluate ``lhs <operator> rhs`` for validated numbers and operator."""
    if operator == "<":
        return lhs < rhs
    if operator == "<=":
        return lhs <= rhs
    if operator == ">":
        return lhs > rhs
    return lhs >= rhs


def all_reals() -> List[Interval]:
    """Return a single-element list representing ``(-inf, inf)``."""
    return [Interval(NEG_INF, POS_INF, False, False)]


def intersect_intervals(
    first: Interval, second: Interval
) -> Optional[Interval]:
    """
    Compute the intersection of two intervals, or ``None`` if disjoint.

    Examples:
    >>> intersect_intervals(Interval(1, 5, True, False), Interval(3, 7, False, True))
    Interval(lower=3, upper=5, lower_inclusive=False, upper_inclusive=False)
    """
    if first.lower > second.lower:
        lower, lower_inc = first.lower, first.lower_inclusive
    elif second.lower > first.lower:
        lower, lower_inc = second.lower, second.lower_inclusive
    else:
        lower = first.lower
        lower_inc = first.lower_inclusive and second.lower_inclusive

    if first.upper < second.upper:
        upper, upper_inc = first.upper, first.upper_inclusive
    elif second.upper < first.upper:
        upper, upper_inc = second.upper, second.upper_inclusive
    else:
        upper = first.upper
        upper_inc = first.upper_inclusive and second.upper_inclusive

    if lower > upper:
        return None
    if lower == upper and not (lower_inc and upper_inc):
        return None
    return Interval(lower, upper, lower_inc, upper_inc)


def intersect_interval_lists(
    left: Sequence[Interval], right: Sequence[Interval]
) -> List[Interval]:
    """Intersect two union-of-intervals solution sets in sorted order."""
    merged: List[Interval] = []
    for iv_a in left:
        for iv_b in right:
            overlap = intersect_intervals(iv_a, iv_b)
            if overlap is not None:
                merged.append(overlap)
    merged.sort(key=lambda iv: (iv.lower, iv.upper))
    return merged


def format_solution_set(intervals: Sequence[Interval]) -> str:
    """
    Format a sequence of intervals as union notation or ``'empty'``.

    Examples:
    >>> format_solution_set([Interval(1.0, 2.0, True, True)])
    '[1, 2]'
    """
    if not intervals:
        return "empty"
    return " U ".join(iv.to_notation() for iv in intervals)
