"""Propositional Logic package: parsing, truth tables, and equivalence."""
# pylint: disable=invalid-name

from .logical_equivalence_checker import (
    are_logically_equivalent,
    classify_formula,
    find_counterexample,
    is_contradiction,
    is_satisfiable,
    is_tautology,
    logically_implies,
)
from .truth_table_generator import (
    evaluate_expression,
    extract_variables,
    format_truth_table,
    generate_callable_truth_table,
    generate_truth_table,
)

__all__ = [
    "are_logically_equivalent",
    "classify_formula",
    "evaluate_expression",
    "extract_variables",
    "find_counterexample",
    "format_truth_table",
    "generate_callable_truth_table",
    "generate_truth_table",
    "is_contradiction",
    "is_satisfiable",
    "is_tautology",
    "logically_implies",
]
