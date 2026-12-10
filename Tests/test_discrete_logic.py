"""Tests for Discrete Math Propositional Logic modules."""
import pytest

from Math.Discrete_Math.Logic import (
    are_logically_equivalent,
    classify_formula,
    evaluate_expression,
    extract_variables,
    find_counterexample,
    format_truth_table,
    generate_callable_truth_table,
    generate_truth_table,
    is_contradiction,
    is_satisfiable,
    is_tautology,
    logically_implies,
)


class TestTruthTableGenerator:
    """Tests for expression parsing, evaluation, and truth tables."""

    def test_extract_variables_and_constants(self) -> None:
        assert extract_variables("Q | (P & ~R) -> True") == ["P", "Q", "R"]
        assert extract_variables("T & ~F | 1 ^ 0") == []
        assert extract_variables("P implies Q iff not R") == ["P", "Q", "R"]

    def test_precedence_and_right_associative_implication(self) -> None:
        # Negation binds tighter than &, |, ^, ->, <->
        assert evaluate_expression("~P & Q", {"P": False, "Q": True}) is True
        assert evaluate_expression("~P & Q", {"P": True, "Q": True}) is False

        # & binds tighter than |
        assert (
            evaluate_expression(
                "P | Q & R", {"P": True, "Q": False, "R": False}
            )
            is True
        )

        # -> is right-associative: (False -> False) -> False is False,
        # whereas False -> (False -> False) is True!
        assert (
            evaluate_expression(
                "A -> B -> C", {"A": False, "B": False, "C": False}
            )
            is True
        )
        assert (
            evaluate_expression(
                "(A -> B) -> C", {"A": False, "B": False, "C": False}
            )
            is False
        )

    def test_unicode_and_boolean_constants(self) -> None:
        assert evaluate_expression("¬P ∧ (Q ∨ R)", {"P": False, "Q": False, "R": True}) is True
        assert evaluate_expression("P ^ Q", {"P": True, "Q": True}) is False
        assert evaluate_expression("P <-> Q", {"P": False, "Q": False}) is True
        assert evaluate_expression("T & 1 & True", {}) is True
        assert evaluate_expression("F | 0 | False", {}) is False

    def test_generate_and_format_truth_table(self) -> None:
        rows = generate_truth_table("P -> Q")
        assert len(rows) == 4
        assert rows == [
            {"P": False, "Q": False, "result": True},
            {"P": False, "Q": True, "result": True},
            {"P": True, "Q": False, "result": False},
            {"P": True, "Q": True, "result": True},
        ]
        formatted = format_truth_table("P & Q")
        assert "P | Q | result" in formatted
        assert "1 | 1 | 1" in formatted

        callable_rows = generate_callable_truth_table(
            ["A", "B"], lambda a, b: a != b
        )
        assert [r["result"] for r in callable_rows] == [False, True, True, False]

    def test_parser_and_input_validation(self) -> None:
        for bad_expr in ("", "   ", "(P & Q", "P & )", "P Q", "P @ Q", "& P"):
            with pytest.raises(ValueError):
                extract_variables(bad_expr)
        with pytest.raises(TypeError):
            extract_variables(123)  # type: ignore[arg-type]
        with pytest.raises(ValueError):
            extract_variables(" & ".join(["P"] * 500))  # > 1000 chars
        with pytest.raises(ValueError):
            too_many = " & ".join(f"X{i}" for i in range(13))
            generate_truth_table(too_many)
        with pytest.raises(ValueError):
            evaluate_expression("P & Q", {"P": True})
        with pytest.raises(TypeError):
            evaluate_expression("P", {"P": 1})  # type: ignore[dict-item]


class TestLogicalEquivalence:
    """Tests for equivalence checking, tautologies, and entailment."""

    def test_classic_logical_laws(self) -> None:
        assert are_logically_equivalent("~(P & Q)", "~P | ~Q") is True
        assert are_logically_equivalent("P -> Q", "~Q -> ~P") is True
        assert are_logically_equivalent("P -> Q", "~P | Q") is True
        assert are_logically_equivalent("P <-> Q", "(P -> Q) & (Q -> P)") is True
        assert are_logically_equivalent("P ^ Q", "(P | Q) & ~(P & Q)") is True

    def test_counterexample_for_non_equivalent(self) -> None:
        ce = find_counterexample("P -> Q", "Q -> P")
        assert ce is not None
        assert evaluate_expression("P -> Q", ce) != evaluate_expression(
            "Q -> P", ce
        )
        assert are_logically_equivalent("P -> Q", "Q -> P") is False

    def test_tautology_contradiction_satisfiable_classify(self) -> None:
        assert is_tautology("P | ~P") is True
        assert is_contradiction("P | ~P") is False
        assert is_satisfiable("P | ~P") is True
        assert classify_formula("P | ~P") == "tautology"

        assert is_tautology("P & ~P") is False
        assert is_contradiction("P & ~P") is True
        assert is_satisfiable("P & ~P") is False
        assert classify_formula("P & ~P") == "contradiction"

        assert is_tautology("P & Q") is False
        assert is_contradiction("P & Q") is False
        assert is_satisfiable("P & Q") is True
        assert classify_formula("P & Q") == "contingency"

    def test_entailment(self) -> None:
        # Modus ponens
        assert logically_implies("P & (P -> Q)", "Q") is True
        # Affirming the consequent is invalid
        assert logically_implies("Q & (P -> Q)", "P") is False
