# Topological sorting and Directed Acyclic Graph (DAG) check via Kahn
"""Topological sorting and cycle detection for directed graphs."""
from collections import deque
from typing import Any, Dict, List, Mapping, Sequence

from Math.Discrete_Math.Graph_Theory.bfs_dfs import validate_graph_dict


def _kahn_order(adj: Dict[Any, List[Any]]) -> List[Any]:
    """Execute Kahn's topological sort on a validated adjacency map."""
    in_degree: Dict[Any, int] = {vertex: 0 for vertex in adj}
    for neighbors in adj.values():
        for neighbor in neighbors:
            in_degree[neighbor] += 1

    zero_in_degree = deque(
        vertex for vertex, deg in in_degree.items() if deg == 0
    )
    sorted_vertices: List[Any] = []
    while zero_in_degree:
        node = zero_in_degree.popleft()
        sorted_vertices.append(node)
        for target_node in adj[node]:
            in_degree[target_node] -= 1
            if in_degree[target_node] == 0:
                zero_in_degree.append(target_node)

    if len(sorted_vertices) != len(adj):
        raise ValueError(
            "Graph contains a cycle; topological sort is undefined."
        )
    return sorted_vertices


def topological_sort(graph: Mapping[Any, Sequence[Any]]) -> List[Any]:
    """
    Return a topological ordering of vertices using Kahn's algorithm.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Directed adjacency-list dictionary.

    Returns:
    List[Any]: Vertices in valid topological order.

    Examples:
    >>> topological_sort({"A": ["B"], "B": ["C"], "C": []})
    ['A', 'B', 'C']
    """
    adj = validate_graph_dict(graph)
    return _kahn_order(adj)


def is_dag(graph: Mapping[Any, Sequence[Any]]) -> bool:
    """
    Check whether a directed graph is a Directed Acyclic Graph (DAG).

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Directed adjacency-list dictionary.

    Returns:
    bool: True if graph has no directed cycles, False otherwise.

    Examples:
    >>> is_dag({"A": ["B"], "B": ["A"]})
    False
    """
    adj = validate_graph_dict(graph)
    try:
        _kahn_order(adj)
        return True
    except ValueError:
        return False
