# Control systems transfer function poles, zeros, stability, and Bode response
"""Control systems poles, zeros, BIBO stability, and Bode response."""
from typing import Dict, List, Sequence, Union

from Math.Algebra.Complex_Numbers.polar_form import to_polar
from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
)
from Math.utils.math_utils import (
    NEG_INF,
    PI,
    is_finite_number,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_POLY_DEGREE = 32


def _strip_leading_zeros(coeffs: List[float]) -> List[float]:
    """Strip leading zero coefficients, keeping at least one element."""
    idx = 0
    while idx < len(coeffs) - 1 and coeffs[idx] == 0.0:
        idx += 1
    return coeffs[idx:]


def _validate_polynomial(
    coeffs: Sequence[Number],
    name: str,
    *,
    allow_zero_poly: bool = True,
) -> List[float]:
    """Validate polynomial coefficients (descending powers of s)."""
    raw = [
        float(val)
        for val in validate_numeric_sequence(coeffs, name, min_length=1)
    ]
    stripped = _strip_leading_zeros(raw)
    if len(stripped) - 1 > MAX_POLY_DEGREE:
        raise ValueError(
            f"{name} degree exceeds maximum limit of {MAX_POLY_DEGREE}."
        )
    if not allow_zero_poly and len(stripped) == 1 and stripped[0] == 0.0:
        raise ValueError(f"{name} cannot be the zero polynomial.")
    return stripped


def _eval_poly_complex(coeffs: Sequence[float], z: complex) -> complex:
    """Evaluate polynomial in descending power order at complex z via Horner."""
    acc = 0j
    for coeff in coeffs:
        acc = acc * z + coeff
    return acc


def _durand_kerner_roots(poly: List[float]) -> List[complex]:
    """Find all complex roots of a degree >= 3 polynomial via Durand-Kerner."""
    degree = len(poly) - 1
    lead = poly[0]
    monic = [coeff / lead for coeff in poly]
    radius = 1.0 + max(abs(coeff) for coeff in monic[1:])
    roots = [radius * ((0.4 + 0.9j) ** idx) for idx in range(degree)]

    for _ in range(1000):
        max_delta = 0.0
        for i in range(degree):
            prod = 1.0 + 0j
            for j in range(degree):
                if i != j:
                    prod *= roots[i] - roots[j]
            if prod == 0j:
                continue
            delta = _eval_poly_complex(monic, roots[i]) / prod
            roots[i] -= delta
            max_delta = max(max_delta, abs(delta))
        if max_delta < 1e-12:
            break
    return roots


def find_polynomial_roots(coeffs: Sequence[Number]) -> List[complex]:
    """
    Find all complex roots of a polynomial in descending powers of s.

    Uses exact formulas for degrees 1 and 2, and Durand-Kerner iteration for
    degrees 3 through 32.

    Parameters:
    coeffs (Sequence[Number]): Polynomial coefficients [a_n, ..., a_0].

    Returns:
    List[complex]: List of complex roots.
    """
    poly = _validate_polynomial(coeffs, "coeffs", allow_zero_poly=False)
    degree = len(poly) - 1
    if degree == 0:
        return []
    if degree == 1:
        return [complex(-poly[1] / poly[0], 0.0)]
    if degree == 2:
        a_val, b_val, c_val = poly
        disc = b_val * b_val - 4.0 * a_val * c_val
        denom = 2.0 * a_val
        if disc >= 0.0:
            sqrt_d = disc ** 0.5
            return [
                complex((-b_val + sqrt_d) / denom, 0.0),
                complex((-b_val - sqrt_d) / denom, 0.0),
            ]
        sqrt_d = (-disc) ** 0.5
        return [
            complex(-b_val / denom, sqrt_d / denom),
            complex(-b_val / denom, -sqrt_d / denom),
        ]
    return _durand_kerner_roots(poly)


def transfer_function_poles_zeros(
    numerator: Sequence[Number],
    denominator: Sequence[Number],
) -> Dict[str, List[complex]]:
    """
    Compute zeros and poles of a rational transfer function H(s) = N(s)/D(s).

    Parameters:
    numerator (Sequence[Number]): Numerator coefficients in descending powers.
    denominator (Sequence[Number]): Non-zero denominator coefficients.

    Returns:
    Dict[str, List[complex]]: Dictionary with ``zeros`` and ``poles``.
    """
    num = _validate_polynomial(numerator, "numerator", allow_zero_poly=True)
    den = _validate_polynomial(
        denominator, "denominator", allow_zero_poly=False
    )
    zeros = (
        []
        if len(num) == 1 and num[0] == 0.0
        else find_polynomial_roots(num)
    )
    poles = find_polynomial_roots(den)
    return {"zeros": zeros, "poles": poles}


def is_bibo_stable(
    denominator: Sequence[Number],
    tolerance: Number = 1e-12,
) -> bool:
    """
    Check if a continuous-time LTI system is BIBO stable (Re(pole) < -tol).

    Parameters:
    denominator (Sequence[Number]): Non-zero denominator coefficients.
    tolerance (Number): Non-negative stability margin (default: 1e-12).

    Returns:
    bool: True if all poles lie strictly in the open left-half plane.
    """
    tol = float(validate_real_number(tolerance, "tolerance", min_value=0.0))
    den = _validate_polynomial(
        denominator, "denominator", allow_zero_poly=False
    )
    poles = find_polynomial_roots(den)
    return all(pole.real < -tol for pole in poles)


def dc_gain(
    numerator: Sequence[Number],
    denominator: Sequence[Number],
) -> float:
    """
    Compute DC gain H(0) = N(0) / D(0) of a transfer function.

    Parameters:
    numerator (Sequence[Number]): Numerator coefficients in descending powers.
    denominator (Sequence[Number]): Non-zero denominator coefficients.

    Returns:
    float: Steady-state DC gain H(0).
    """
    num = _validate_polynomial(numerator, "numerator", allow_zero_poly=True)
    den = _validate_polynomial(
        denominator, "denominator", allow_zero_poly=False
    )
    if den[-1] == 0.0:
        raise ValueError("DC gain is undefined when D(0) is zero.")
    return num[-1] / den[-1]


def evaluate_transfer_function(
    numerator: Sequence[Number],
    denominator: Sequence[Number],
    s: Union[int, float, complex],
) -> complex:
    """
    Evaluate rational transfer function H(s) = N(s) / D(s) at complex s.

    Parameters:
    numerator (Sequence[Number]): Numerator coefficients in descending powers.
    denominator (Sequence[Number]): Non-zero denominator coefficients.
    s (Union[int, float, complex]): Complex frequency point.

    Returns:
    complex: Transfer function value H(s).
    """
    if isinstance(s, bool) or not isinstance(s, (int, float, complex)):
        raise TypeError("s must be int, float, or complex.")
    s_val = complex(s)
    if not (is_finite_number(s_val.real) and is_finite_number(s_val.imag)):
        raise ValueError("s must be a finite complex number.")

    num = _validate_polynomial(numerator, "numerator", allow_zero_poly=True)
    den = _validate_polynomial(
        denominator, "denominator", allow_zero_poly=False
    )
    den_val = _eval_poly_complex(den, s_val)
    if den_val == 0j:
        raise ValueError("Transfer function has a pole at s (D(s) == 0).")
    return _eval_poly_complex(num, s_val) / den_val


def bode_response(
    numerator: Sequence[Number],
    denominator: Sequence[Number],
    frequencies_rad: Sequence[Number],
) -> Dict[str, List[float]]:
    """
    Compute Bode magnitude, dB magnitude, and phase (deg) over frequencies.

    Parameters:
    numerator (Sequence[Number]): Numerator coefficients in descending powers.
    denominator (Sequence[Number]): Non-zero denominator coefficients.
    frequencies_rad (Sequence[Number]): Positive angular frequencies (rad/s).

    Returns:
    Dict[str, List[float]]: Dictionary with ``frequency_rad``, ``magnitude``,
        ``magnitude_db``, and ``phase_deg``.
    """
    freqs = validate_numeric_sequence(
        frequencies_rad, "frequencies_rad", min_length=1
    )
    ln10 = natural_log(10.0)
    response: Dict[str, List[float]] = {
        "frequency_rad": [],
        "magnitude": [],
        "magnitude_db": [],
        "phase_deg": [],
    }

    for idx, freq in enumerate(freqs):
        w_val = float(
            validate_real_number(
                freq,
                f"frequencies_rad[{idx}]",
                min_value=0.0,
                allow_zero=False,
            )
        )
        h_val = evaluate_transfer_function(
            numerator, denominator, complex(0.0, w_val)
        )
        mag, phase_rad = to_polar(h_val.real, h_val.imag)
        mag_db = (
            NEG_INF
            if mag == 0.0
            else 20.0 * natural_log(mag) / ln10
        )
        response["frequency_rad"].append(w_val)
        response["magnitude"].append(mag)
        response["magnitude_db"].append(mag_db)
        response["phase_deg"].append(phase_rad * 180.0 / PI)

    return response
