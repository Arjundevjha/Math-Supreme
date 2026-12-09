# Transportation problem solvers: NW Corner, Least-Cost, and MODI
"""Northwest Corner, Least-Cost, and MODI optimal transportation solvers."""
from collections import deque
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

from Math.utils.math_utils import (
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
MAX_TRANS_DIM = 100
EPS = 1e-10


def _validate_supply_demand(
    supply: Sequence[Number], demand: Sequence[Number]
) -> Tuple[List[float], List[float]]:
    """Validate non-negative supply and demand vectors."""
    sup_raw = validate_numeric_sequence(
        supply, name="supply", min_length=1, max_length=MAX_TRANS_DIM
    )
    dem_raw = validate_numeric_sequence(
        demand, name="demand", min_length=1, max_length=MAX_TRANS_DIM
    )
    sup = [
        float(validate_real_number(v, name=f"supply[{i}]", min_value=0.0))
        for i, v in enumerate(sup_raw)
    ]
    dem = [
        float(validate_real_number(v, name=f"demand[{j}]", min_value=0.0))
        for j, v in enumerate(dem_raw)
    ]
    return sup, dem


def _validate_cost_matrix(
    costs: Sequence[Sequence[Number]], rows: int, cols: int
) -> List[List[float]]:
    """Validate a rows x cols finite numeric cost matrix."""
    if not isinstance(costs, (list, tuple)) or len(costs) != rows:
        raise ValueError(f"costs must be a sequence of {rows} rows.")
    matrix: List[List[float]] = []
    for r_idx, row in enumerate(costs):
        row_vals = validate_numeric_sequence(
            row, name=f"costs[{r_idx}]", min_length=cols, max_length=cols
        )
        matrix.append([float(val) for val in row_vals])
    return matrix


def _balance_problem(
    sup: List[float], dem: List[float], cost_mat: List[List[float]]
) -> Tuple[List[float], List[float], List[List[float]], bool]:
    """Balance unequal total supply and demand using a zero-cost dummy."""
    diff = sum(sup) - sum(dem)
    if abs(diff) <= 1e-9:
        return list(sup), list(dem), [list(r) for r in cost_mat], True
    if diff > 0.0:
        return (
            list(sup),
            list(dem) + [diff],
            [list(r) + [0.0] for r in cost_mat],
            False,
        )
    return (
        list(sup) + [-diff],
        list(dem),
        [list(r) for r in cost_mat] + [[0.0] * len(dem)],
        False,
    )


def _compute_total_cost(
    alloc: List[List[float]], cost_mat: List[List[float]]
) -> float:
    """Compute total transportation cost sum(alloc[r][c] * cost[r][c])."""
    return sum(
        alloc[r][c] * cost_mat[r][c]
        for r in range(len(alloc))
        for c in range(len(alloc[0]))
    )


def northwest_corner_method(
    supply: Sequence[Number], demand: Sequence[Number]
) -> List[List[float]]:
    """
    Compute an initial basic feasible solution via Northwest Corner rule.

    Parameters:
    supply (Sequence[Number]): Non-negative source capacities.
    demand (Sequence[Number]): Non-negative destination demands summing
        equal to total supply.

    Returns:
    List[List[float]]: Allocation matrix of shape len(supply) x len(demand).

    Examples:
    >>> northwest_corner_method([20, 30], [25, 25])
    [[20.0, 0.0], [5.0, 25.0]]
    """
    sup, dem = _validate_supply_demand(supply, demand)
    if abs(sum(sup) - sum(dem)) > 1e-9:
        raise ValueError(
            "Total supply must equal total demand for northwest corner."
        )

    rows, cols = len(sup), len(dem)
    alloc = [[0.0] * cols for _ in range(rows)]
    r_idx, c_idx = 0, 0
    while r_idx < rows and c_idx < cols:
        qty = min(sup[r_idx], dem[c_idx])
        alloc[r_idx][c_idx] = qty
        sup[r_idx] -= qty
        dem[c_idx] -= qty
        if sup[r_idx] <= 1e-12 and r_idx < rows - 1:
            r_idx += 1
        elif dem[c_idx] <= 1e-12 and c_idx < cols - 1:
            c_idx += 1
        else:
            r_idx += 1
            c_idx += 1
    return alloc


def _least_cost_bfs(
    sup: List[float], dem: List[float], cost_mat: List[List[float]]
) -> Tuple[List[List[float]], Set[Tuple[int, int]]]:
    """Build a spanning-tree basic feasible solution of size m + n - 1."""
    rows, cols = len(sup), len(dem)
    rem_sup = list(sup)
    rem_dem = list(dem)
    alloc = [[0.0] * cols for _ in range(rows)]
    active_rows = set(range(rows))
    active_cols = set(range(cols))
    basis: Set[Tuple[int, int]] = set()

    while active_rows and active_cols:
        best_cell = min(
            ((r, c) for r in active_rows for c in active_cols),
            key=lambda cell: (cost_mat[cell[0]][cell[1]], cell[0], cell[1]),
        )
        r_idx, c_idx = best_cell
        qty = min(rem_sup[r_idx], rem_dem[c_idx])
        alloc[r_idx][c_idx] = qty
        basis.add((r_idx, c_idx))

        if len(active_rows) == 1 and len(active_cols) == 1:
            break
        if rem_sup[r_idx] <= rem_dem[c_idx] and len(active_rows) > 1:
            rem_dem[c_idx] -= qty
            active_rows.remove(r_idx)
        else:
            rem_sup[r_idx] -= qty
            active_cols.remove(c_idx)
    return alloc, basis


def least_cost_method(
    supply: Sequence[Number],
    demand: Sequence[Number],
    costs: Sequence[Sequence[Number]],
) -> Dict[str, Any]:
    """
    Compute an initial feasible transportation plan via Least-Cost method.

    Auto-balances mismatched supply and demand using a zero-cost dummy.

    Parameters:
    supply (Sequence[Number]): Non-negative source capacities.
    demand (Sequence[Number]): Non-negative destination demands.
    costs (Sequence[Sequence[Number]]): Cost matrix len(supply) x len(demand).

    Returns:
    Dict[str, Any]: allocation, total_cost, and balanced flag.

    Examples:
    >>> res = least_cost_method([20, 30], [25, 25], [[4, 1], [3, 2]])
    >>> res["total_cost"]
    105.0
    """
    sup, dem = _validate_supply_demand(supply, demand)
    cost_mat = _validate_cost_matrix(costs, len(sup), len(dem))
    b_sup, b_dem, b_costs, balanced = _balance_problem(sup, dem, cost_mat)
    alloc, _ = _least_cost_bfs(b_sup, b_dem, b_costs)
    return {
        "allocation": alloc,
        "total_cost": _compute_total_cost(alloc, b_costs),
        "balanced": balanced,
    }


def _build_basis_links(
    rows: int, cols: int, basis: Set[Tuple[int, int]]
) -> Tuple[List[List[int]], List[List[int]]]:
    """Index basic cells by row and by column for potential traversal."""
    row_to_cols: List[List[int]] = [[] for _ in range(rows)]
    col_to_rows: List[List[int]] = [[] for _ in range(cols)]
    for r_idx, c_idx in basis:
        row_to_cols[r_idx].append(c_idx)
        col_to_rows[c_idx].append(r_idx)
    return row_to_cols, col_to_rows


def _compute_potentials(
    rows: int,
    cols: int,
    basis: Set[Tuple[int, int]],
    cost_mat: List[List[float]],
) -> Tuple[List[float], List[float]]:
    """Compute dual potentials u[0..rows-1], v[0..cols-1] on basic tree."""
    u_vals: List[Optional[float]] = [None] * rows
    v_vals: List[Optional[float]] = [None] * cols
    row_to_cols, col_to_rows = _build_basis_links(rows, cols, basis)

    u_vals[0] = 0.0
    queue: deque = deque([("r", 0)])
    while queue:
        kind, idx = queue.popleft()
        if kind == "r":
            for col in row_to_cols[idx]:
                if v_vals[col] is None:
                    v_vals[col] = cost_mat[idx][col] - float(u_vals[idx])
                    queue.append(("c", col))
        else:
            for row in col_to_rows[idx]:
                if u_vals[row] is None:
                    u_vals[row] = cost_mat[row][idx] - float(v_vals[idx])
                    queue.append(("r", row))

    return [0.0 if val is None else val for val in u_vals], [
        0.0 if val is None else val for val in v_vals
    ]


def _find_stepping_loop(
    basis: Set[Tuple[int, int]], enter_cell: Tuple[int, int]
) -> List[Tuple[int, int]]:
    """Find closed alternating horizontal/vertical cycle from enter_cell."""
    start_r, start_c = enter_cell
    queue: deque = deque([(start_r, start_c, "h", [enter_cell])])
    visited = {(start_r, start_c, "h"), (start_r, start_c, "v")}

    while queue:
        r_cur, c_cur, direction, path = queue.popleft()
        next_dir = "v" if direction == "h" else "h"
        if direction == "h":
            candidates = [
                (r_cur, col)
                for row, col in basis
                if row == r_cur and col != c_cur
            ]
            if len(path) >= 3 and r_cur == start_r and start_c != c_cur:
                return path
        else:
            candidates = [
                (row, c_cur)
                for row, col in basis
                if col == c_cur and row != r_cur
            ]
            if len(path) >= 3 and c_cur == start_c and start_r != r_cur:
                return path

        for nxt in sorted(candidates):
            state = (nxt[0], nxt[1], next_dir)
            if state not in visited:
                visited.add(state)
                queue.append((nxt[0], nxt[1], next_dir, path + [nxt]))

    raise ValueError("Failed to find closed stepping-stone loop.")


def _pivot_modi(
    alloc: List[List[float]],
    basis: Set[Tuple[int, int]],
    enter_cell: Tuple[int, int],
) -> None:
    """Update allocation and basis along the unique stepping-stone loop."""
    loop = _find_stepping_loop(basis, enter_cell)
    minus_cells = loop[1::2]
    theta = min(alloc[r][c] for r, c in minus_cells)
    leave_cell = next(
        cell for cell in minus_cells if alloc[cell[0]][cell[1]] == theta
    )

    for idx, (r_idx, c_idx) in enumerate(loop):
        if idx % 2 == 0:
            alloc[r_idx][c_idx] += theta
        else:
            alloc[r_idx][c_idx] = max(0.0, alloc[r_idx][c_idx] - theta)
            if alloc[r_idx][c_idx] <= EPS:
                alloc[r_idx][c_idx] = 0.0

    basis.add(enter_cell)
    basis.remove(leave_cell)


def _find_entering_cell(
    basis: Set[Tuple[int, int]],
    potentials: Tuple[List[float], List[float]],
    cost_mat: List[List[float]],
) -> Optional[Tuple[int, int]]:
    """Return the most negative reduced-cost non-basic cell, or None."""
    u_vals, v_vals = potentials
    best_delta = 0.0
    enter_cell: Optional[Tuple[int, int]] = None
    for r_idx, row in enumerate(cost_mat):
        for c_idx, cost in enumerate(row):
            if (r_idx, c_idx) in basis:
                continue
            delta = cost - (u_vals[r_idx] + v_vals[c_idx])
            if delta < best_delta - EPS:
                best_delta = delta
                enter_cell = (r_idx, c_idx)
    return enter_cell


def _run_modi_loop(
    alloc: List[List[float]],
    basis: Set[Tuple[int, int]],
    b_costs: List[List[float]],
    iters: int,
) -> int:
    """Iterate MODI dual potential checks and stepping-stone pivots."""
    rows, cols = len(b_costs), len(b_costs[0])
    pivots = 0
    for step in range(1, iters + 1):
        potentials = _compute_potentials(rows, cols, basis, b_costs)
        enter_cell = _find_entering_cell(basis, potentials, b_costs)
        if enter_cell is None:
            return pivots
        _pivot_modi(alloc, basis, enter_cell)
        pivots = step
    raise ValueError("MODI solver exceeded max_iter without converging.")


def solve_transportation(
    supply: Sequence[Number],
    demand: Sequence[Number],
    costs: Sequence[Sequence[Number]],
    max_iter: int = 1000,
) -> Dict[str, Any]:
    """
    Solve a transportation problem to global optimality via MODI (u-v) method.

    Auto-balances unequal supply and demand using a zero-cost dummy.

    Parameters:
    supply (Sequence[Number]): Non-negative source capacities.
    demand (Sequence[Number]): Non-negative destination demands.
    costs (Sequence[Sequence[Number]]): Cost matrix len(supply) x len(demand).
    max_iter (int): Maximum MODI pivots (1 <= max_iter <= 10000).

    Returns:
    Dict[str, Any]: allocation, total_cost, iterations, and balanced flag.

    Examples:
    >>> res = solve_transportation([20, 30], [25, 25], [[4, 1], [3, 2]])
    >>> res["total_cost"]
    105.0
    """
    sup, dem = _validate_supply_demand(supply, demand)
    cost_mat = _validate_cost_matrix(costs, len(sup), len(dem))
    iters = validate_integer(
        max_iter, name="max_iter", min_value=1, max_value=10000
    )
    b_sup, b_dem, b_costs, balanced = _balance_problem(sup, dem, cost_mat)
    alloc, basis = _least_cost_bfs(b_sup, b_dem, b_costs)
    pivots = _run_modi_loop(alloc, basis, b_costs, iters)

    return {
        "allocation": alloc,
        "total_cost": _compute_total_cost(alloc, b_costs),
        "iterations": pivots,
        "balanced": balanced,
    }
