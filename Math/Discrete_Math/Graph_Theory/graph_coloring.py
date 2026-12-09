# Graph coloring, bipartiteness test, and exact k-coloring solver
"""Welsh-Powell greedy coloring, BFS bipartiteness check, and k-coloring."""
from collections import deque
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from Math.Discrete_Math.Graph_Theory.bfs_dfs import validate_graph_dict
from Math.utils.math_utils import validate_integer

MAX_EXACT_VERTICES = 20


def _build_undirected_simple(
    graph: Mapping[Any, Sequence[Any]],
) -> Dict[Any, List[Any]]:
    """Normalize graph to simple undirected adjacency lists; reject loops."""
    adj = validate_graph_dict(graph)
    simple: Dict[Any, List[Any]] = {vertex: [] for vertex in adj}
    seen = {vertex: set() for vertex in adj}

    for u_vert, neighbors in adj.items():
        for v_vert in neighbors:
            if u_vert == v_vert:
                raise ValueError(
                    "Graph contains a self-loop; proper coloring is undefined."
                )
            if v_vert not in seen[u_vert]:
                seen[u_vert].add(v_vert)
                simple[u_vert].append(v_vert)
            if u_vert not in seen[v_vert]:
                seen[v_vert].add(u_vert)
                simple[v_vert].append(u_vert)
    return simple


def _order_by_degree_desc(simple: Dict[Any, List[Any]]) -> List[Any]:
    """Sort vertices by descending degree with insertion-order tie-break."""
    indexed = list(enumerate(simple.keys()))
    indexed.sort(key=lambda pair: (-len(simple[pair[1]]), pair[0]))
    return [vertex for _, vertex in indexed]


def _backtrack_color(
    idx: int,
    vertices: List[Any],
    simple: Dict[Any, List[Any]],
    num_colors: int,
    coloring: Dict[Any, int],
) -> bool:
    """Recursive backtracking search for a valid k-coloring."""
    if idx == len(vertices):
        return True
    vertex = vertices[idx]
    used = {
        coloring[nbr] for nbr in simple[vertex] if nbr in coloring
    }
    for color in range(num_colors):
        if color not in used:
            coloring[vertex] = color
            if _backtrack_color(
                idx + 1, vertices, simple, num_colors, coloring
            ):
                return True
            del coloring[vertex]
    return False


def greedy_graph_coloring(
    graph: Mapping[Any, Sequence[Any]],
) -> Dict[Any, int]:
    """
    Compute a proper vertex coloring using the Welsh-Powell greedy heuristic.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.

    Returns:
    Dict[Any, int]: Mapping vertex -> non-negative integer color.

    Examples:
    >>> cols = greedy_graph_coloring({0: [1], 1: [0]})
    >>> cols[0] != cols[1]
    True
    """
    simple = _build_undirected_simple(graph)
    vertices = _order_by_degree_desc(simple)
    coloring: Dict[Any, int] = {}

    for vertex in vertices:
        used = {
            coloring[nbr] for nbr in simple[vertex] if nbr in coloring
        }
        color = 0
        while color in used:
            color += 1
        coloring[vertex] = color
    return coloring


def is_bipartite(
    graph: Mapping[Any, Sequence[Any]],
) -> Tuple[bool, Dict[Any, int]]:
    """
    Determine whether a graph is bipartite (2-colorable) using BFS.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.

    Returns:
    Tuple[bool, Dict[Any, int]]: (True, coloring) or (False, {}).

    Examples:
    >>> is_bipartite({0: [1, 2], 1: [0, 2], 2: [0, 1]})
    (False, {})
    """
    adj = validate_graph_dict(graph)
    if any(
        u_vert == v_vert
        for u_vert, nbrs in adj.items()
        for v_vert in nbrs
    ):
        return False, {}

    simple = _build_undirected_simple(adj)
    coloring: Dict[Any, int] = {}

    for start in simple:
        if start in coloring:
            continue
        coloring[start] = 0
        queue = deque([start])
        while queue:
            current = queue.popleft()
            next_color = 1 - coloring[current]
            for nbr in simple[current]:
                if nbr not in coloring:
                    coloring[nbr] = next_color
                    queue.append(nbr)
                elif coloring[nbr] == coloring[current]:
                    return False, {}
    return True, coloring


def can_k_color(
    graph: Mapping[Any, Sequence[Any]], num_colors: int
) -> Optional[Dict[Any, int]]:
    """
    Find an exact k-coloring if one exists (for graphs up to 20 vertices).

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.
    num_colors (int): Maximum number of colors allowed (1 <= k <= 20).

    Returns:
    Optional[Dict[Any, int]]: Valid k-coloring dict, or None if impossible.

    Examples:
    >>> can_k_color({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 2) is None
    True
    """
    k_val = validate_integer(
        num_colors,
        name="num_colors",
        min_value=1,
        max_value=MAX_EXACT_VERTICES,
    )
    simple = _build_undirected_simple(graph)
    if len(simple) > MAX_EXACT_VERTICES:
        raise ValueError(
            f"Number of vertices exceeds limit of {MAX_EXACT_VERTICES}."
        )
    if not simple:
        return {}

    vertices = _order_by_degree_desc(simple)
    coloring: Dict[Any, int] = {}
    if _backtrack_color(0, vertices, simple, k_val, coloring):
        return coloring
    return None
