"""Logical equivalence, tautology, satisfiability, and entailment checks."""
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .truth_table_generator import (
    MAX_VARIABLES,
    _validate_var_names,
    evaluate_ast,
    parse_formula,
)


def _merge_variables(
    vars_a: Sequence[str],
    vars_b: Sequence[str],
    explicit: Optional[Sequence[str]],
) -> List[str]:
    """Build and validate a unified ordered variable list for two formulas."""
    needed = sorted(set(vars_a) | set(vars_b))
    if explicit is None:
        if len(needed) > MAX_VARIABLES:
            raise ValueError(f"Maximum of {MAX_VARIABLES} variables supported.")
        return needed

    ordered = _validate_var_names(explicit, MAX_VARIABLES)
    missing = [var for var in needed if var not in ordered]
    if missing:
        raise ValueError(
            f"variables is missing formula var(s): {', '.join(missing)}."
        )
    return ordered


def _iter_truth_assignments(
    ordered_vars: Sequence[str],
) -> List[Dict[str, bool]]:
    """Enumerate all boolean assignments for ``ordered_vars``."""
    n_vars = len(ordered_vars)
    assignments: List[Dict[str, bool]] = []
    for mask in range(1 << n_vars):
        vals = [
            bool((mask >> (n_vars - 1 - idx)) & 1) for idx in range(n_vars)
        ]
        assignments.append(dict(zip(ordered_vars, vals)))
    return assignments


def _eval_single_formula(expression: str) -> Tuple[List[bool], List[str]]:
    """Parse ``expression`` once and return all truth-table outcomes."""
    ast, variables = parse_formula(expression)
    if len(variables) > MAX_VARIABLES:
        raise ValueError(f"Maximum of {MAX_VARIABLES} variables supported.")
    outcomes = [
        evaluate_ast(ast, assignment)
        for assignment in _iter_truth_assignments(variables)
    ]
    return outcomes, variables


def find_counterexample(
    expr_a: str, expr_b: str, variables: Optional[Sequence[str]] = None
) -> Optional[Dict[str, bool]]:
    """
    Find a variable assignment where ``expr_a`` and ``expr_b`` disagree.

    Parameters:
    expr_a (str): First propositional logic expression.
    expr_b (str): Second propositional logic expression.
    variables (Optional[Sequence[str]]): Optional explicit variable list.

    Returns:
    Optional[Dict[str, bool]]: First counterexample assignment, or ``None`` if
        both formulas are logically equivalent.

    Examples:
    >>> ce = find_counterexample("P -> Q", "Q -> P")
    >>> ce is not None and ce["P"] != ce["Q"]
    True
    """
    ast_a, vars_a = parse_formula(expr_a)
    ast_b, vars_b = parse_formula(expr_b)
    ordered_vars = _merge_variables(vars_a, vars_b, variables)

    for assignment in _iter_truth_assignments(ordered_vars):
        if evaluate_ast(ast_a, assignment) != evaluate_ast(ast_b, assignment):
            return assignment
    return None


def are_logically_equivalent(expr_a: str, expr_b: str) -> bool:
    """
    Return ``True`` if ``expr_a`` and ``expr_b`` share identical truth values.

    Parameters:
    expr_a (str): First propositional formula.
    expr_b (str): Second propositional formula.

    Returns:
    bool: True when logically equivalent across all assignments.

    Examples:
    >>> are_logically_equivalent("~(P & Q)", "~P | ~Q")
    True
    """
    return find_counterexample(expr_a, expr_b) is None


def is_tautology(expression: str) -> bool:
    """
    Return ``True`` if ``expression`` evaluates to ``True`` on all inputs.

    Parameters:
    expression (str): Propositional formula.

    Returns:
    bool: True if tautology, else False.

    Examples:
    >>> is_tautology("P | ~P")
    True
    """
    outcomes, _ = _eval_single_formula(expression)
    return all(outcomes)


def is_contradiction(expression: str) -> bool:
    """
    Return ``True`` if ``expression`` evaluates to ``False`` on all inputs.

    Parameters:
    expression (str): Propositional formula.

    Returns:
    bool: True if contradiction, else False.

    Examples:
    >>> is_contradiction("P & ~P")
    True
    """
    outcomes, _ = _eval_single_formula(expression)
    return not any(outcomes)


def is_satisfiable(expression: str) -> bool:
    """
    Return ``True`` if at least one assignment makes ``expression`` ``True``.

    Parameters:
    expression (str): Propositional formula.

    Returns:
    bool: True if satisfiable, else False.

    Examples:
    >>> is_satisfiable("P & Q")
    True
    """
    outcomes, _ = _eval_single_formula(expression)
    return any(outcomes)


def classify_formula(expression: str) -> str:
    """
    Classify ``expression`` as ``'tautology'``, ``'contradiction'``, or
    ``'contingency'``.

    Parameters:
    expression (str): Propositional formula.

    Returns:
    str: Classification string.

    Examples:
    >>> classify_formula("P & ~P")
    'contradiction'
    """
    outcomes, _ = _eval_single_formula(expression)
    if all(outcomes):
        return "tautology"
    if not any(outcomes):
        return "contradiction"
    return "contingency"


def logically_implies(premise: str, conclusion: str) -> bool:
    """
    Return ``True`` if ``premise`` semantically entails ``conclusion``.

    Checks that there is no truth assignment where ``premise`` is ``True``
    and ``conclusion`` is ``False``.

    Parameters:
    premise (str): Premise propositional formula.
    conclusion (str): Conclusion propositional formula.

    Returns:
    bool: True if ``premise |= conclusion``, else False.

    Examples:
    >>> logically_implies("P & (P -> Q)", "Q")
    True
    """
    ast_p: Tuple[Any, ...]
    ast_c: Tuple[Any, ...]
    ast_p, vars_p = parse_formula(premise)
    ast_c, vars_c = parse_formula(conclusion)
    ordered_vars = _merge_variables(vars_p, vars_c, None)

    for assignment in _iter_truth_assignments(ordered_vars):
        if evaluate_ast(ast_p, assignment) and not evaluate_ast(
            ast_c, assignment
        ):
            return False
    return True
