# Eulerian paths/circuits and Hamiltonian paths/cycles in simple graphs
"""Eulerian path/circuit (Hierholzer) and Hamiltonian path/cycle solvers."""
from collections import deque
from typing import Any, List, Mapping, Optional, Sequence, Set, Tuple

from Math.Discrete_Math.Graph_Theory.bfs_dfs import validate_graph_dict

MAX_HAMILTONIAN_VERTICES = 16


def _build_simple_undirected_edges(
    graph: Mapping[Any, Sequence[Any]],
) -> Tuple[List[Any], List[List[Tuple[int, int]]], int]:
    """Build indexed vertices, (nbr_idx, edge_id) lists, and edge count."""
    adj = validate_graph_dict(graph)
    vertices = list(adj.keys())
    index_of = {vertex: idx for idx, vertex in enumerate(vertices)}
    incident: List[List[Tuple[int, int]]] = [[] for _ in vertices]
    seen_pairs: Set[Tuple[int, int]] = set()
    edge_id = 0

    for u_vert, neighbors in adj.items():
        u_idx = index_of[u_vert]
        for v_vert in neighbors:
            v_idx = index_of[v_vert]
            if u_idx == v_idx:
                raise ValueError(
                    "Self-loops are not supported in simple graphs."
                )
            pair = (u_idx, v_idx) if u_idx < v_idx else (v_idx, u_idx)
            if pair not in seen_pairs:
                seen_pairs.add(pair)
                incident[u_idx].append((v_idx, edge_id))
                incident[v_idx].append((u_idx, edge_id))
                edge_id += 1
    return vertices, incident, edge_id


def _classify_eulerian(
    incident: List[List[Tuple[int, int]]], num_edges: int
) -> Tuple[str, int]:
    """Classify Eulerian status and return (status, start_vertex_index)."""
    if num_edges == 0:
        return "none", -1

    non_isolated = [idx for idx, inc in enumerate(incident) if inc]
    visited = {non_isolated[0]}
    queue = deque([non_isolated[0]])
    while queue:
        curr = queue.popleft()
        for nbr_idx, _ in incident[curr]:
            if nbr_idx not in visited:
                visited.add(nbr_idx)
                queue.append(nbr_idx)

    if len(visited) != len(non_isolated):
        return "none", -1

    odd_vertices = [idx for idx in non_isolated if len(incident[idx]) % 2 == 1]
    if not odd_vertices:
        return "eulerian_circuit", non_isolated[0]
    if len(odd_vertices) == 2:
        return "eulerian_path", odd_vertices[0]
    return "none", -1


def eulerian_status(graph: Mapping[Any, Sequence[Any]]) -> str:
    """
    Classify whether an undirected graph has an Eulerian circuit or path.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.

    Returns:
    str: 'eulerian_circuit', 'eulerian_path', or 'none'.

    Examples:
    >>> eulerian_status({0: [1, 2], 1: [0, 2], 2: [0, 1]})
    'eulerian_circuit'
    """
    _, incident, num_edges = _build_simple_undirected_edges(graph)
    status, _ = _classify_eulerian(incident, num_edges)
    return status


def find_eulerian_path(
    graph: Mapping[Any, Sequence[Any]],
) -> Optional[List[Any]]:
    """
    Find an Eulerian path or circuit using Hierholzer's algorithm.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.

    Returns:
    Optional[List[Any]]: Vertex sequence traversing every edge once, or None.

    Examples:
    >>> path = find_eulerian_path({0: [1], 1: [0, 2], 2: [1]})
    >>> len(path)
    3
    """
    vertices, incident, num_edges = _build_simple_undirected_edges(graph)
    status, start_idx = _classify_eulerian(incident, num_edges)
    if status == "none":
        return None

    used_edge = [False] * num_edges
    next_pos = [0] * len(vertices)
    stack = [start_idx]
    circuit: List[int] = []

    while stack:
        curr = stack[-1]
        inc_list = incident[curr]
        while next_pos[curr] < len(inc_list) and used_edge[
            inc_list[next_pos[curr]][1]
        ]:
            next_pos[curr] += 1
        if next_pos[curr] < len(inc_list):
            nbr_idx, e_id = inc_list[next_pos[curr]]
            next_pos[curr] += 1
            used_edge[e_id] = True
            stack.append(nbr_idx)
        else:
            circuit.append(stack.pop())

    circuit.reverse()
    return [vertices[idx] for idx in circuit]


def _hamiltonian_backtrack(
    path: List[int],
    visited: List[bool],
    neighbor_sets: List[Set[int]],
    cycle: bool,
) -> bool:
    """Search recursively for a Hamiltonian path or cycle on indexed graph."""
    total = len(neighbor_sets)
    if len(path) == total:
        return (not cycle) or (path[0] in neighbor_sets[path[-1]])

    curr = path[-1]
    for nbr in sorted(neighbor_sets[curr]):
        if not visited[nbr]:
            visited[nbr] = True
            path.append(nbr)
            if _hamiltonian_backtrack(path, visited, neighbor_sets, cycle):
                return True
            path.pop()
            visited[nbr] = False
    return False


def find_hamiltonian_path(
    graph: Mapping[Any, Sequence[Any]], cycle: bool = False
) -> Optional[List[Any]]:
    """
    Find a Hamiltonian path or cycle (for graphs up to 16 vertices).

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.
    cycle (bool): If True, require a closed Hamiltonian cycle.

    Returns:
    Optional[List[Any]]: Vertex sequence, or None if none exists.

    Examples:
    >>> find_hamiltonian_path({0: [1], 1: [0, 2], 2: [1]})
    [0, 1, 2]
    """
    if not isinstance(cycle, bool):
        raise TypeError("cycle must be a boolean.")
    vertices, incident, _ = _build_simple_undirected_edges(graph)
    total = len(vertices)
    if total > MAX_HAMILTONIAN_VERTICES:
        raise ValueError(
            f"Number of vertices exceeds limit of {MAX_HAMILTONIAN_VERTICES}."
        )
    if total == 0:
        return None
    if total == 1:
        return None if cycle else [vertices[0]]

    neighbor_sets = [{nbr for nbr, _ in inc} for inc in incident]
    starts = [0] if cycle else list(range(total))
    for start in starts:
        visited = [False] * total
        visited[start] = True
        path = [start]
        if _hamiltonian_backtrack(path, visited, neighbor_sets, cycle):
            result = [vertices[idx] for idx in path]
            if cycle:
                result.append(vertices[start])
            return result
    return None
