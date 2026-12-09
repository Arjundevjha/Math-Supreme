# Dijkstra's shortest path algorithm for non-negative weighted graphs
"""Dijkstra's single-source shortest path and path reconstruction."""
import heapq
from typing import Any, Dict, List, Mapping, Sequence, Tuple, Union

from Math.Discrete_Math.Graph_Theory.adjacency_matrix import MAX_VERTICES
from Math.utils.math_utils import POS_INF, validate_real_number

Number = Union[int, float]


def _validate_weighted_graph(
    graph: Mapping[Any, Sequence[Tuple[Any, Number]]],
) -> Dict[Any, List[Tuple[Any, float]]]:
    """Validate a weighted adjacency-list dict with non-negative weights."""
    if not isinstance(graph, dict):
        raise TypeError("graph must be a dictionary.")

    normalized: Dict[Any, List[Tuple[Any, float]]] = {}
    for vertex, edges in graph.items():
        if not isinstance(edges, (list, tuple)):
            raise TypeError("Each adjacency entry must be a list or tuple.")
        parsed_edges: List[Tuple[Any, float]] = []
        for edge in edges:
            if not isinstance(edge, (list, tuple)) or len(edge) != 2:
                raise ValueError(
                    "Each weighted edge must be a (neighbor, weight) pair."
                )
            neighbor, raw_weight = edge
            weight = float(
                validate_real_number(
                    raw_weight, name="weight", min_value=0.0
                )
            )
            parsed_edges.append((neighbor, weight))
        normalized[vertex] = parsed_edges

    for edges in list(normalized.values()):
        for neighbor, _ in edges:
            if neighbor not in normalized:
                normalized[neighbor] = []

    if len(normalized) > MAX_VERTICES:
        raise ValueError(
            f"Number of vertices exceeds maximum limit of {MAX_VERTICES}."
        )
    return normalized


def _run_dijkstra(
    adj: Dict[Any, List[Tuple[Any, float]]], start: Any
) -> Tuple[Dict[Any, float], Dict[Any, Any]]:
    """Run Dijkstra's algorithm on a pre-validated weighted adjacency map."""
    distances: Dict[Any, float] = {v: POS_INF for v in adj}
    predecessors: Dict[Any, Any] = {v: None for v in adj}
    distances[start] = 0.0

    heap: List[Tuple[float, int, Any]] = [(0.0, 0, start)]
    counter = 1

    while heap:
        dist, _, current = heapq.heappop(heap)
        if dist > distances[current]:
            continue
        for neighbor, weight in adj[current]:
            candidate = dist + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                predecessors[neighbor] = current
                heapq.heappush(heap, (candidate, counter, neighbor))
                counter += 1
    return distances, predecessors


def dijkstra_shortest_paths(
    graph: Mapping[Any, Sequence[Tuple[Any, Number]]], start: Any
) -> Tuple[Dict[Any, float], Dict[Any, Any]]:
    """
    Compute shortest path distances and predecessors from start.

    Parameters:
    graph (Mapping): Weighted adjacency dict vertex -> [(nbr, weight), ...].
    start (Any): Source vertex in the graph.

    Returns:
    Tuple[Dict[Any, float], Dict[Any, Any]]: (distances, predecessors).

    Examples:
    >>> d, _ = dijkstra_shortest_paths({"A": [("B", 2)], "B": []}, "A")
    >>> d["B"]
    2.0
    """
    adj = _validate_weighted_graph(graph)
    if start not in adj:
        raise ValueError("start vertex must exist in graph.")
    return _run_dijkstra(adj, start)


def dijkstra_path(
    graph: Mapping[Any, Sequence[Tuple[Any, Number]]],
    start: Any,
    target: Any,
) -> Tuple[float, List[Any]]:
    """
    Compute the shortest distance and vertex path from start to target.

    Parameters:
    graph (Mapping): Weighted adjacency dict vertex -> [(nbr, weight), ...].
    start (Any): Source vertex.
    target (Any): Destination vertex.

    Returns:
    Tuple[float, List[Any]]: (distance, path), or (POS_INF, []) if unreachable.

    Examples:
    >>> dijkstra_path({"A": [("B", 3)], "B": [("C", 4)], "C": []}, "A", "C")
    (7.0, ['A', 'B', 'C'])
    """
    adj = _validate_weighted_graph(graph)
    if start not in adj or target not in adj:
        raise ValueError("Both start and target vertices must exist in graph.")
    if start == target:
        return 0.0, [start]

    distances, predecessors = _run_dijkstra(adj, start)
    if distances[target] == POS_INF:
        return POS_INF, []

    path = [target]
    curr = target
    while curr != start:
        curr = predecessors[curr]
        path.append(curr)
    path.reverse()
    return distances[target], path
