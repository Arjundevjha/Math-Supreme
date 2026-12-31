# Tests for Calculus partial fraction decomposition and integration module
"""Unit tests for Math.Calculus.Integration.partial_fractions."""

import pytest

from Math.Calculus.Integration.definite_integral_area import definite_integral
from Math.Calculus.Integration.partial_fractions import (
    decompose_distinct_linear,
    decompose_repeated_linear,
    integrate_partial_fractions,
    polynomial_long_division,
)


def test_polynomial_long_division() -> None:
    """Verify exact quotient and remainder for proper and improper ratios."""
    # (x^2 - 1) / (x - 1) = x + 1 remainder 0
    q_val, r_val = polynomial_long_division([-1, 0, 1], [-1, 1])
    assert q_val == pytest.approx([1.0, 1.0])
    assert r_val == pytest.approx([0.0])

    # (2x^3 + 3x + 1) / (x^2 + 1) = 2x remainder (x + 1)
    q_val, r_val = polynomial_long_division([1, 3, 0, 2], [1, 0, 1])
    assert q_val == pytest.approx([0.0, 2.0])
    assert r_val == pytest.approx([1.0, 1.0])

    # Proper fraction returns quotient [0.0] and unchanged remainder
    q_val, r_val = polynomial_long_division([5, 1], [1, 0, 1])
    assert q_val == pytest.approx([0.0])
    assert r_val == pytest.approx([5.0, 1.0])

    with pytest.raises(ValueError):
        polynomial_long_division([1, 2], [0.0])


def test_decompose_distinct_linear() -> None:
    """Verify Heaviside cover-up decomposition with and without quotient."""
    # 1 / ((x - 1)(x + 1)) = 0.5/(x - 1) - 0.5/(x + 1)
    quot, terms = decompose_distinct_linear([1], [1, -1])
    assert quot == pytest.approx([0.0])
    assert terms[0][0] == pytest.approx(0.5)
    assert terms[1][0] == pytest.approx(-0.5)

    # Improper with leading coeff: (2x^2 + 3) / (2(x - 1)(x - 2))
    # = 1 + (3x - 1)/(2(x-1)(x-2)) -> A1 = -1, A2 = 2.5
    quot, terms = decompose_distinct_linear([3, 0, 2], [1, 2], leading_coeff=2)
    assert quot == pytest.approx([1.0])
    # Reconstruct value at x = 5: (2*25 + 3) / (2*4*3) = 53/24
    recon = quot[0] + sum(a / (5.0 - r) for a, r in terms)
    assert recon == pytest.approx(53.0 / 24.0, rel=1e-12)


def test_decompose_repeated_linear() -> None:
    """Verify repeated linear factor decomposition via linear system."""
    # (2x + 1) / (x - 1)^2 = 2/(x - 1) + 3/(x - 1)^2
    quot, terms = decompose_repeated_linear([1, 2], [(1, 2)])
    assert quot == pytest.approx([0.0])
    assert terms == [
        (pytest.approx(2.0), 1.0, 1),
        (pytest.approx(3.0), 1.0, 2),
    ]

    # Mixed distinct + repeated: (x^2 + 1) / ((x - 1)^2 (x + 2))
    quot, terms = decompose_repeated_linear([1, 0, 1], [(1, 2), (-2, 1)])
    assert quot == pytest.approx([0.0])
    for x_val in (0.0, 2.0, 4.5, -5.0):
        expected = (x_val**2 + 1.0) / (((x_val - 1.0) ** 2) * (x_val + 2.0))
        recon = sum(a / ((x_val - r) ** p) for a, r, p in terms)
        assert recon == pytest.approx(expected, rel=1e-11)


def test_integrate_partial_fractions() -> None:
    """Verify exact definite integration matches numerical quadrature."""
    # int_2^3 (2x + 1)/(x - 1)^2 dx = [2 ln|x-1| - 3/(x-1)]_2^3 = 2 ln 2 + 1.5
    quot, terms = decompose_repeated_linear([1, 2], [(1, 2)])
    exact = integrate_partial_fractions(quot, terms, 2, 3)
    numeric = definite_integral(
        lambda x: (2 * x + 1) / ((x - 1) ** 2), 2, 3, n=400
    )
    assert exact == pytest.approx(numeric, rel=1e-9)

    # Improper rational function: int_3^5 (x^3 + 2) / ((x - 1)(x - 2)) dx
    quot_imp, terms_imp = decompose_repeated_linear(
        [2, 0, 0, 1], [(1, 1), (2, 1)]
    )
    exact_imp = integrate_partial_fractions(quot_imp, terms_imp, 3, 5)
    numeric_imp = definite_integral(
        lambda x: (x**3 + 2) / ((x - 1) * (x - 2)), 3, 5, n=400
    )
    assert exact_imp == pytest.approx(numeric_imp, rel=1e-9)

    # Reversed bounds negate the integral; equal bounds give 0
    assert integrate_partial_fractions(quot, terms, 3, 2) == pytest.approx(
        -exact, rel=1e-12
    )
    assert integrate_partial_fractions(quot, terms, 2, 2) == 0.0


def test_partial_fractions_validation() -> None:
    """Verify pole detection, duplicate root checks, and input validation."""
    with pytest.raises(ValueError):
        decompose_distinct_linear([1], [2, 2])
    with pytest.raises(ValueError):
        decompose_distinct_linear([1], [1], leading_coeff=0)
    with pytest.raises(ValueError):
        decompose_repeated_linear([1], [])
    with pytest.raises(ValueError):
        decompose_repeated_linear([1], [(1, 2), (1, 1)])
    with pytest.raises(ValueError):
        decompose_repeated_linear([1], [(1, 0)])
    # Pole at x = 1 inside [0, 2]
    quot, terms = decompose_repeated_linear([1, 2], [(1, 2)])
    with pytest.raises(ValueError):
        integrate_partial_fractions(quot, terms, 0, 2)
    with pytest.raises(TypeError):
        integrate_partial_fractions([0], "bad", 2, 3)  # type: ignore[arg-type]
