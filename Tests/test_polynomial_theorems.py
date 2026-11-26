"""Unit tests for Horner scheme, Rational Root Theorem, Vieta, and Descartes."""
import pytest

from Math.Algebra.Polynomials.descartes_rule_of_signs import (
    descartes_root_bounds,
    descartes_sign_changes,
)
from Math.Algebra.Polynomials.horner_scheme import (
    horner_divide,
    horner_eval_with_derivative,
    horner_evaluate,
)
from Math.Algebra.Polynomials.rational_root_theorem import (
    find_rational_roots,
    rational_root_candidates,
)
from Math.Algebra.Polynomials.vieta_formulas import (
    polynomial_from_roots,
    vieta_relations,
)


def test_horner_evaluate_and_derivative():
    # P(x) = 1 + 2x + 3x^2 => P(2) = 17, P'(2) = 2 + 6(2) = 14
    poly = [1, 2, 3]
    assert horner_evaluate(poly, 2) == pytest.approx(17.0)
    assert horner_evaluate([], 5) == pytest.approx(0.0)
    val, deriv = horner_eval_with_derivative(poly, 2)
    assert val == pytest.approx(17.0)
    assert deriv == pytest.approx(14.0)


def test_horner_divide():
    # (x^3 - 6x^2 + 11x - 6) / (x - 1) = x^2 - 5x + 6, remainder 0
    quotient, rem = horner_divide([-6, 11, -6, 1], 1)
    assert quotient == pytest.approx([6.0, -5.0, 1.0])
    assert rem == pytest.approx(0.0)

    # Constant and zero polynomials
    assert horner_divide([5], 3) == ([], 5.0)
    assert horner_divide([], 3) == ([], 0.0)


def test_horner_validation():
    with pytest.raises(TypeError):
        horner_evaluate([1, 2], True)
    with pytest.raises(ValueError):
        horner_evaluate([1, 2], float("inf"))
    with pytest.raises(TypeError):
        horner_divide([1, 2], "2")


def test_rational_root_theorem():
    # (x - 1)(x - 2)(x - 3) = x^3 - 6x^2 + 11x - 6 => [-6, 11, -6, 1]
    assert find_rational_roots([-6, 11, -6, 1]) == [(1, 1), (2, 1), (3, 1)]
    # 2x^2 + x - 1 = (2x - 1)(x + 1) => roots -1, 1/2
    assert find_rational_roots([-1, 1, 2]) == [(-1, 1), (1, 2)]
    # Root at 0: x^2 - x = x(x - 1)
    assert find_rational_roots([0, -1, 1]) == [(0, 1), (1, 1)]
    # Candidates deduplication
    cands = rational_root_candidates([-2, 1, 2])
    assert (1, 2) in cands and (-1, 2) in cands
    assert len(cands) == len(set(cands))
    # Constant polynomial has no roots
    assert rational_root_candidates([5]) == []


def test_rational_root_validation():
    with pytest.raises(ValueError):
        rational_root_candidates([])
    with pytest.raises(TypeError):
        rational_root_candidates([1.5, 2])
    with pytest.raises(ValueError):
        rational_root_candidates([10**7, 1])


def test_vieta_formulas():
    # (x - 2)(x - 3) = x^2 - 5x + 6
    assert vieta_relations([6, -5, 1]) == pytest.approx([5.0, 6.0])
    reconstructed = polynomial_from_roots([2, 3])
    assert reconstructed == pytest.approx([6.0, -5.0, 1.0])
    # Leading coeff scaling: 2(x - 1)(x + 2) = 2x^2 + 2x - 4
    scaled = polynomial_from_roots([1, -2], leading_coeff=2)
    assert scaled == pytest.approx([-4.0, 2.0, 2.0])
    assert vieta_relations(scaled) == pytest.approx([-1.0, -2.0])


def test_vieta_validation():
    with pytest.raises(ValueError):
        vieta_relations([5])
    with pytest.raises(ValueError):
        polynomial_from_roots([1, 2], leading_coeff=0)
    with pytest.raises(TypeError):
        polynomial_from_roots([True])


def test_descartes_rule_of_signs():
    # x^3 - 6x^2 + 11x - 6 => [-6, 11, -6, 1]: 3 sign changes
    assert descartes_sign_changes([-6, 11, -6, 1]) == 3
    bounds = descartes_root_bounds([-6, 11, -6, 1])
    assert bounds == {"positive": [3, 1], "negative": [0], "zero": [0]}

    # x^4 - x^2 = x^2(x - 1)(x + 1) => [0, 0, -1, 0, 1]
    bounds_zero = descartes_root_bounds([0, 0, -1, 0, 1])
    assert bounds_zero == {"positive": [1], "negative": [1], "zero": [2]}

    with pytest.raises(ValueError):
        descartes_sign_changes([])
    with pytest.raises(ValueError):
        descartes_root_bounds([0, 0])
