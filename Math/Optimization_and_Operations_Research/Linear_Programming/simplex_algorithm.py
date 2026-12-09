# Simplex algorithm for standard-form linear programming with Bland's rule
"""Simplex LP maximization and minimization solvers using Bland's rule."""
from typing import Any, Dict, List, Sequence, Tuple, Union

from Math.utils.math_utils import (
    POS_INF,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_LP_DIM = 200
MAX_SIMPLEX_ITER = 10000
EPS = 1e-10


def _validate_lp_inputs(
    objective: Sequence[Number],
    constraints_lhs: Sequence[Sequence[Number]],
    constraints_rhs: Sequence[Number],
    max_iter: int,
) -> Tuple[List[float], List[List[float]], List[float], int]:
    """Validate standard-form LP inputs (b >= 0)."""
    obj = [
        float(val)
        for val in validate_numeric_sequence(
            objective, name="objective", min_length=1, max_length=MAX_LP_DIM
        )
    ]
    n_vars = len(obj)

    if not isinstance(constraints_lhs, (list, tuple)):
        raise TypeError("constraints_lhs must be a list or tuple of rows.")
    m_cons = len(constraints_lhs)
    if m_cons < 1 or m_cons > MAX_LP_DIM:
        raise ValueError(
            f"constraints_lhs must have 1 to {MAX_LP_DIM} constraints."
        )

    lhs: List[List[float]] = []
    for r_idx, row in enumerate(constraints_lhs):
        row_vals = [
            float(val)
            for val in validate_numeric_sequence(
                row,
                name=f"constraints_lhs[{r_idx}]",
                min_length=n_vars,
                max_length=n_vars,
            )
        ]
        if len(row_vals) != n_vars:
            raise ValueError("Each constraint row must match objective len.")
        lhs.append(row_vals)

    rhs_raw = validate_numeric_sequence(
        constraints_rhs,
        name="constraints_rhs",
        min_length=m_cons,
        max_length=m_cons,
    )
    rhs: List[float] = [
        float(validate_real_number(val, name=f"rhs[{idx}]", min_value=0.0))
        for idx, val in enumerate(rhs_raw)
    ]
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=MAX_SIMPLEX_ITER
    )
    return obj, lhs, rhs, iters


def _pivot_tableau(
    tableau: List[List[float]], leave_row: int, enter_col: int
) -> None:
    """Perform an in-place simplex pivot around (leave_row, enter_col)."""
    pivot_val = tableau[leave_row][enter_col]
    num_cols = len(tableau[0])
    for col in range(num_cols):
        tableau[leave_row][col] /= pivot_val

    for row_idx, row in enumerate(tableau):
        if row_idx == leave_row:
            continue
        factor = row[enter_col]
        if abs(factor) > 0.0:
            for col in range(num_cols):
                row[col] -= factor * tableau[leave_row][col]


def _select_leaving_row(
    tableau: List[List[float]],
    basis: List[int],
    enter_col: int,
    m_cons: int,
) -> int:
    """Select leaving row via minimum ratio test with Bland's tie-breaker."""
    best_row = -1
    best_ratio = POS_INF
    for r_idx in range(m_cons):
        coeff = tableau[r_idx][enter_col]
        if coeff > EPS:
            ratio = tableau[r_idx][-1] / coeff
            if ratio < best_ratio - EPS or (
                abs(ratio - best_ratio) <= EPS
                and basis[r_idx] < basis[best_row]
            ):
                best_ratio = ratio
                best_row = r_idx
    if best_row == -1:
        raise ValueError("Linear program is unbounded.")
    return best_row


def _build_tableau(
    obj: List[float], lhs: List[List[float]], rhs: List[float]
) -> Tuple[List[List[float]], List[int]]:
    """Construct the initial simplex tableau and slack basis indices."""
    m_cons, n_vars = len(lhs), len(obj)
    tableau: List[List[float]] = []
    for r_idx in range(m_cons):
        slack = [1.0 if col == r_idx else 0.0 for col in range(m_cons)]
        tableau.append(lhs[r_idx] + slack + [rhs[r_idx]])
    tableau.append([-val for val in obj] + [0.0] * (m_cons + 1))
    basis = [n_vars + idx for idx in range(m_cons)]
    return tableau, basis


def _run_simplex_loop(
    tableau: List[List[float]],
    basis: List[int],
    n_vars: int,
    iters: int,
) -> int:
    """Iterate simplex pivots until optimality or raise if max_iter hit."""
    m_cons = len(basis)
    pivots = 0
    for step in range(1, iters + 1):
        enter_col = next(
            (
                col
                for col in range(n_vars + m_cons)
                if tableau[m_cons][col] < -EPS
            ),
            -1,
        )
        if enter_col == -1:
            return pivots
        leave_row = _select_leaving_row(tableau, basis, enter_col, m_cons)
        _pivot_tableau(tableau, leave_row, enter_col)
        basis[leave_row] = enter_col
        pivots = step
    raise ValueError("Simplex exceeded max_iter without converging.")


def simplex_maximize(
    objective: Sequence[Number],
    constraints_lhs: Sequence[Sequence[Number]],
    constraints_rhs: Sequence[Number],
    max_iter: int = 1000,
) -> Dict[str, Any]:
    """
    Maximize c^T x subject to A x <= b, x >= 0 (with b >= 0) via Simplex.

    Parameters:
    objective (Sequence[Number]): Objective coefficients c of length n.
    constraints_lhs (Sequence[Sequence[Number]]): Constraint matrix A (m x n).
    constraints_rhs (Sequence[Number]): Non-negative RHS bounds b (length m).
    max_iter (int): Maximum pivot iterations (1 <= max_iter <= 10000).

    Returns:
    Dict[str, Any]: status, optimal_value, solution, and iterations.

    Examples:
    >>> res = simplex_maximize([3, 2], [[2, 1], [1, 1], [1, 0]], [100, 80, 40])
    >>> (round(res["optimal_value"], 4), round(res["solution"][0], 4))
    (180.0, 20.0)
    """
    obj, lhs, rhs, iters = _validate_lp_inputs(
        objective, constraints_lhs, constraints_rhs, max_iter
    )
    tableau, basis = _build_tableau(obj, lhs, rhs)
    n_vars = len(obj)
    pivots = _run_simplex_loop(tableau, basis, n_vars, iters)

    solution = [0.0] * n_vars
    for r_idx, var_idx in enumerate(basis):
        if var_idx < n_vars:
            solution[var_idx] = tableau[r_idx][-1]

    return {
        "status": "optimal",
        "optimal_value": tableau[-1][-1],
        "solution": solution,
        "iterations": pivots,
    }


def simplex_minimize(
    objective: Sequence[Number],
    constraints_lhs: Sequence[Sequence[Number]],
    constraints_rhs: Sequence[Number],
    max_iter: int = 1000,
) -> Dict[str, Any]:
    """
    Minimize c^T x subject to A x <= b, x >= 0 (with b >= 0) via Simplex.

    Parameters:
    objective (Sequence[Number]): Objective coefficients c of length n.
    constraints_lhs (Sequence[Sequence[Number]]): Constraint matrix A (m x n).
    constraints_rhs (Sequence[Number]): Non-negative RHS bounds b (length m).
    max_iter (int): Maximum pivot iterations (1 <= max_iter <= 10000).

    Returns:
    Dict[str, Any]: status, optimal_value, solution, and iterations.

    Examples:
    >>> res = simplex_minimize([-3, -2], [[2, 1], [1, 1]], [100, 80])
    >>> round(res["optimal_value"], 4)
    -180.0
    """
    obj = [
        -float(val)
        for val in validate_numeric_sequence(
            objective, name="objective", min_length=1, max_length=MAX_LP_DIM
        )
    ]
    res = simplex_maximize(obj, constraints_lhs, constraints_rhs, max_iter)
    res["optimal_value"] = -res["optimal_value"]
    return res
