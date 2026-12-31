# Partial fraction decomposition and exact integration of rational functions
"""Partial fraction decomposition and exact rational definite integration."""

from typing import List, Sequence, Tuple, Union

from Math.Algebra.Systems_of_Equations.gaussian_elimination import (
    gaussian_elimination,
)
from Math.Calculus.Integration.definite_integral_area import (
    definite_integral_polynomial,
)
from Math.Calculus.Integration.integration_by_substitution import natural_log
from Math.utils.math_utils import (
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]

MAX_DEGREE = 50
MAX_BOUND = 1e100
_ZERO_TOL = 1e-12


def _trim_poly(coeffs: Sequence[float]) -> List[float]:
    """Strip trailing near-zero coefficients, preserving at least [0.0]."""
    out = [float(c) for c in coeffs]
    while len(out) > 1 and abs(out[-1]) <= _ZERO_TOL:
        out.pop()
    return out


def _eval_poly(coeffs: Sequence[float], x: float) -> float:
    """Evaluate ascending polynomial [c0, c1, ...] at x using Horner's rule."""
    acc = 0.0
    for coeff in reversed(coeffs):
        acc = acc * x + coeff
    return acc


def _mul_poly(poly_a: Sequence[float], poly_b: Sequence[float]) -> List[float]:
    """Multiply two ascending polynomials."""
    res = [0.0] * (len(poly_a) + len(poly_b) - 1)
    for i, ca in enumerate(poly_a):
        for j, cb in enumerate(poly_b):
            res[i + j] += ca * cb
    return _trim_poly(res)


def _pow_linear(root: float, power: int) -> List[float]:
    """Expand (x - root)^power as ascending polynomial coefficients."""
    poly = [1.0]
    factor = [-root, 1.0]
    for _ in range(power):
        poly = _mul_poly(poly, factor)
    return poly


def _parse_root_multiplicities(
    root_multiplicities: Sequence[Tuple[Number, int]],
) -> Tuple[List[Tuple[float, int]], int]:
    """Validate distinct (root, multiplicity) pairs and return total degree."""
    if (
        not isinstance(root_multiplicities, (list, tuple))
        or not root_multiplicities
    ):
        raise ValueError("root_multiplicities must be a non-empty sequence.")

    parsed: List[Tuple[float, int]] = []
    total_deg = 0
    for item in root_multiplicities:
        if not isinstance(item, (tuple, list)) or len(item) != 2:
            raise ValueError("Each item must be a (root, multiplicity) pair.")
        root = float(
            validate_real_number(
                item[0], name="root", min_value=-MAX_BOUND, max_value=MAX_BOUND
            )
        )
        mult = validate_integer(
            item[1], name="multiplicity", min_value=1, max_value=MAX_DEGREE
        )
        if any(abs(prev_r - root) <= _ZERO_TOL for prev_r, _ in parsed):
            raise ValueError("Roots in root_multiplicities must be distinct.")
        parsed.append((root, mult))
        total_deg += mult

    if total_deg > MAX_DEGREE:
        raise ValueError(f"Total denominator degree cannot exceed {MAX_DEGREE}.")
    return parsed, total_deg


def _expand_denominator(
    parsed: Sequence[Tuple[float, int]], lead: float
) -> List[float]:
    """Expand lead * prod((x - root)^mult) as ascending polynomial."""
    denom = [lead]
    for root, mult in parsed:
        denom = _mul_poly(denom, _pow_linear(root, mult))
    return denom


def _build_partial_fraction_basis(
    parsed: Sequence[Tuple[float, int]],
    lead: float,
) -> Tuple[List[List[float]], List[Tuple[float, int]]]:
    """Build basis polynomials denom / (x - r_i)^k and (root, power) metadata."""
    basis_polys: List[List[float]] = []
    meta: List[Tuple[float, int]] = []
    for i, (r_i, m_i) in enumerate(parsed):
        other_poly = [lead]
        for j, (r_j, m_j) in enumerate(parsed):
            if i != j:
                other_poly = _mul_poly(other_poly, _pow_linear(r_j, m_j))
        for power in range(1, m_i + 1):
            basis_polys.append(
                _mul_poly(other_poly, _pow_linear(r_i, m_i - power))
            )
            meta.append((r_i, power))
    return basis_polys, meta


def polynomial_long_division(
    numerator: Sequence[Number],
    denominator: Sequence[Number],
) -> Tuple[List[float], List[float]]:
    """
    Divide polynomial P(x) by nonzero Q(x) (ascending-power coefficients).

    Returns (quotient, remainder) satisfying P(x) = Q(x)*quotient(x) +
    remainder(x) with deg(remainder) < deg(Q).

    Parameters:
    numerator (Sequence[Number]): Ascending coefficients [c0, c1, ...] of P(x).
    denominator (Sequence[Number]): Ascending coefficients of nonzero Q(x).

    Returns:
    Tuple[List[float], List[float]]: (quotient, remainder) coefficient lists.

    Examples:
    >>> polynomial_long_division([-1, 0, 1], [-1, 1])
    ([1.0, 1.0], [0.0])
    """
    num = _trim_poly(
        validate_numeric_sequence(
            numerator, name="numerator", min_length=1, max_length=MAX_DEGREE + 1
        )
    )
    den = _trim_poly(
        validate_numeric_sequence(
            denominator,
            name="denominator",
            min_length=1,
            max_length=MAX_DEGREE + 1,
        )
    )
    if len(den) == 1 and abs(den[0]) <= _ZERO_TOL:
        raise ValueError("denominator polynomial cannot be identically zero.")

    deg_num = len(num) - 1
    deg_den = len(den) - 1
    if deg_num < deg_den:
        return [0.0], num

    rem = list(num)
    quot = [0.0] * (deg_num - deg_den + 1)
    lead_den = den[-1]

    for shift in range(deg_num - deg_den, -1, -1):
        factor = rem[shift + deg_den] / lead_den
        quot[shift] = factor
        for idx, coeff in enumerate(den):
            rem[shift + idx] -= factor * coeff

    return _trim_poly(quot), _trim_poly(rem)


def decompose_distinct_linear(
    numerator: Sequence[Number],
    roots: Sequence[Number],
    leading_coeff: Number = 1.0,
) -> Tuple[List[float], List[Tuple[float, float]]]:
    """
    Decompose P(x) / (leading_coeff * prod(x - r_i)) into partial fractions.

    Uses polynomial long division followed by the Heaviside cover-up method
    for distinct real linear factors.

    Parameters:
    numerator (Sequence[Number]): Ascending coefficients [c0, c1, ...] of P(x).
    roots (Sequence[Number]): Distinct real roots [r_1, r_2, ...].
    leading_coeff (Number): Non-zero leading factor of denominator (default 1).

    Returns:
    Tuple[List[float], List[Tuple[float, float]]]:
        (quotient_coeffs, [(A_1, r_1), (A_2, r_2), ...]) representing
        Q(x) + sum A_i / (x - r_i).

    Examples:
    >>> q, terms = decompose_distinct_linear([1], [1, -1])
    >>> q, [(round(a, 6), r) for a, r in terms]
    ([0.0], [(0.5, 1.0), (-0.5, -1.0)])
    """
    num_vals = validate_numeric_sequence(
        numerator, name="numerator", min_length=1, max_length=MAX_DEGREE + 1
    )
    root_vals = [
        float(r)
        for r in validate_numeric_sequence(
            roots, name="roots", min_length=1, max_length=MAX_DEGREE
        )
    ]
    lead = float(
        validate_real_number(
            leading_coeff,
            name="leading_coeff",
            min_value=-MAX_BOUND,
            max_value=MAX_BOUND,
            allow_zero=False,
        )
    )
    if any(
        abs(r_i - r_j) <= _ZERO_TOL
        for i, r_i in enumerate(root_vals)
        for r_j in root_vals[i + 1 :]
    ):
        raise ValueError("roots must be pairwise distinct.")

    denom = _expand_denominator([(r, 1) for r in root_vals], lead)
    quotient, remainder = polynomial_long_division(num_vals, denom)

    terms: List[Tuple[float, float]] = []
    for i, r_i in enumerate(root_vals):
        prod_other = lead
        for j, r_j in enumerate(root_vals):
            if i != j:
                prod_other *= r_i - r_j
        terms.append((_eval_poly(remainder, r_i) / prod_other, r_i))

    return quotient, terms


def decompose_repeated_linear(
    numerator: Sequence[Number],
    root_multiplicities: Sequence[Tuple[Number, int]],
    leading_coeff: Number = 1.0,
) -> Tuple[List[float], List[Tuple[float, float, int]]]:
    """
    Decompose P(x) / (leading_coeff * prod(x - r_i)^m_i) into partial fractions.

    Parameters:
    numerator (Sequence[Number]): Ascending coefficients [c0, c1, ...] of P(x).
    root_multiplicities (Sequence[Tuple[Number, int]]): Sequence of
        (root, multiplicity) pairs with distinct roots and multiplicity >= 1.
    leading_coeff (Number): Non-zero leading factor of denominator (default 1).

    Returns:
    Tuple[List[float], List[Tuple[float, float, int]]]:
        (quotient_coeffs, [(A, root, power), ...]) representing
        Q(x) + sum A / (x - root)^power.

    Examples:
    >>> q, terms = decompose_repeated_linear([1, 2], [(1, 2)])
    >>> q, [(round(a, 6), r, p) for a, r, p in terms]
    ([0.0], [(2.0, 1.0, 1), (3.0, 1.0, 2)])
    """
    num_vals = validate_numeric_sequence(
        numerator, name="numerator", min_length=1, max_length=MAX_DEGREE + 1
    )
    lead = float(
        validate_real_number(
            leading_coeff,
            name="leading_coeff",
            min_value=-MAX_BOUND,
            max_value=MAX_BOUND,
            allow_zero=False,
        )
    )
    parsed, total_deg = _parse_root_multiplicities(root_multiplicities)
    quotient, remainder = polynomial_long_division(
        num_vals, _expand_denominator(parsed, lead)
    )
    basis_polys, meta = _build_partial_fraction_basis(parsed, lead)

    coeffs = gaussian_elimination(
        [
            [
                basis_polys[col][row] if row < len(basis_polys[col]) else 0.0
                for col in range(total_deg)
            ]
            for row in range(total_deg)
        ],
        [
            remainder[row] if row < len(remainder) else 0.0
            for row in range(total_deg)
        ],
    )
    return quotient, [
        (coeffs[idx], meta[idx][0], meta[idx][1]) for idx in range(total_deg)
    ]


def integrate_partial_fractions(
    quotient: Sequence[Number],
    terms: Sequence[Tuple[Number, Number, int]],
    a: Number,
    b: Number,
) -> float:
    """
    Evaluate the exact definite integral of a partial-fraction expansion.

    Integrates Q(x) + sum A_j / (x - r_j)^k_j from ``a`` to ``b``, raising
    ValueError if any pole r_j lies inside [min(a, b), max(a, b)].

    Parameters:
    quotient (Sequence[Number]): Ascending coefficients of polynomial Q(x).
    terms (Sequence[Tuple[Number, Number, int]]): Terms (A, root, power).
    a (Number): Lower integration limit.
    b (Number): Upper integration limit.

    Returns:
    float: Exact definite integral value on [a, b].

    Examples:
    >>> q, terms = decompose_repeated_linear([1, 2], [(1, 2)])
    >>> round(integrate_partial_fractions(q, terms, 2, 3), 6)
    2.886294
    """
    low_lim = float(
        validate_real_number(
            a, name="a", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    high_lim = float(
        validate_real_number(
            b, name="b", min_value=-MAX_BOUND, max_value=MAX_BOUND
        )
    )
    if not isinstance(terms, (list, tuple)):
        raise TypeError("terms must be a list or tuple of (A, root, power).")

    total = definite_integral_polynomial(quotient, low_lim, high_lim)
    if low_lim == high_lim:
        return 0.0

    lo_bound = min(low_lim, high_lim)
    hi_bound = max(low_lim, high_lim)

    for item in terms:
        if not isinstance(item, (tuple, list)) or len(item) != 3:
            raise ValueError("Each term must be a 3-tuple (A, root, power).")
        coeff = float(
            validate_real_number(
                item[0], name="coeff", min_value=-MAX_BOUND, max_value=MAX_BOUND
            )
        )
        root = float(
            validate_real_number(
                item[1], name="root", min_value=-MAX_BOUND, max_value=MAX_BOUND
            )
        )
        power = validate_integer(
            item[2], name="power", min_value=1, max_value=MAX_DEGREE
        )
        if lo_bound <= root <= hi_bound:
            raise ValueError(
                f"Pole at x = {root} lies inside integration interval "
                f"[{lo_bound}, {hi_bound}]."
            )
        if power == 1:
            total += coeff * (
                natural_log(abs(high_lim - root))
                - natural_log(abs(low_lim - root))
            )
        else:
            exp = 1 - power
            total += (
                coeff
                * (((high_lim - root) ** exp) - ((low_lim - root) ** exp))
                / exp
            )

    return total
