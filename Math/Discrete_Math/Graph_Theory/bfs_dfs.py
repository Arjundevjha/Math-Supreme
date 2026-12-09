# Breadth-first search, depth-first search, shortest path, and components
"""Graph traversal algorithms: BFS, DFS, unweighted paths, components."""
from collections import deque
from typing import Any, Dict, List, Mapping, Optional, Sequence

from Math.Discrete_Math.Graph_Theory.adjacency_matrix import MAX_VERTICES


def validate_graph_dict(
    graph: Mapping[Any, Sequence[Any]],
) -> Dict[Any, List[Any]]:
    """
    Validate an adjacency-list graph dictionary and normalize vertices.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Dict mapping vertex -> neighbors.

    Returns:
    Dict[Any, List[Any]]: Normalized dict including neighbor-only vertices.

    Examples:
    >>> validate_graph_dict({"A": ["B"], "B": []})
    {'A': ['B'], 'B': []}
    """
    if not isinstance(graph, dict):
        raise TypeError("graph must be a dictionary.")

    normalized: Dict[Any, List[Any]] = {}
    for vertex, neighbors in graph.items():
        if not isinstance(neighbors, (list, tuple)):
            raise TypeError(
                "Each adjacency entry must be a list or tuple."
            )
        normalized[vertex] = list(neighbors)

    for neighbors in list(normalized.values()):
        for nbr in neighbors:
            if nbr not in normalized:
                normalized[nbr] = []

    if len(normalized) > MAX_VERTICES:
        raise ValueError(
            f"Number of vertices exceeds maximum limit of {MAX_VERTICES}."
        )
    return normalized


def breadth_first_search(
    graph: Mapping[Any, Sequence[Any]], start: Any
) -> List[Any]:
    """
    Perform Breadth-First Search (BFS) starting from the given vertex.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.
    start (Any): Starting vertex present in the graph.

    Returns:
    List[Any]: Vertices in BFS visitation order.

    Examples:
    >>> breadth_first_search({"A": ["B", "C"], "B": ["D"], "C": []}, "A")
    ['A', 'B', 'C', 'D']
    """
    adj = validate_graph_dict(graph)
    if start not in adj:
        raise ValueError("start vertex must exist in graph.")

    visited = {start}
    queue = deque([start])
    order: List[Any] = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in adj[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def depth_first_search(
    graph: Mapping[Any, Sequence[Any]], start: Any
) -> List[Any]:
    """
    Perform iterative Depth-First Search (DFS) starting from start.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.
    start (Any): Starting vertex present in the graph.

    Returns:
    List[Any]: Vertices in DFS visitation order.

    Examples:
    >>> depth_first_search({"A": ["B", "C"], "B": ["D"], "C": []}, "A")
    ['A', 'B', 'D', 'C']
    """
    adj = validate_graph_dict(graph)
    if start not in adj:
        raise ValueError("start vertex must exist in graph.")

    visited = set()
    stack: List[Any] = [start]
    order: List[Any] = []

    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        order.append(current)
        for neighbor in reversed(adj[current]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def shortest_unweighted_path(
    graph: Mapping[Any, Sequence[Any]], start: Any, target: Any
) -> Optional[List[Any]]:
    """
    Find a shortest path between start and target in an unweighted graph.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.
    start (Any): Source vertex.
    target (Any): Destination vertex.

    Returns:
    Optional[List[Any]]: Shortest vertex path, or None if unreachable.

    Examples:
    >>> shortest_unweighted_path({"A": ["B"], "B": ["C"], "C": []}, "A", "C")
    ['A', 'B', 'C']
    """
    adj = validate_graph_dict(graph)
    if start not in adj or target not in adj:
        raise ValueError("Both start and target vertices must exist in graph.")
    if start == target:
        return [start]

    visited = {start}
    parent: Dict[Any, Any] = {}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in adj[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                if neighbor == target:
                    path = [target]
                    step = target
                    while step != start:
                        step = parent[step]
                        path.append(step)
                    path.reverse()
                    return path
                queue.append(neighbor)
    return None


def connected_components(
    graph: Mapping[Any, Sequence[Any]],
) -> List[List[Any]]:
    """
    Find connected components of the underlying undirected graph.

    Parameters:
    graph (Mapping[Any, Sequence[Any]]): Adjacency-list dictionary.

    Returns:
    List[List[Any]]: Connected components in discovery order.

    Examples:
    >>> connected_components({1: [2], 2: [1], 3: []})
    [[1, 2], [3]]
    """
    adj = validate_graph_dict(graph)
    undirected: Dict[Any, List[Any]] = {v: [] for v in adj}
    seen_edges = {v: set() for v in adj}
    for vertex, neighbors in adj.items():
        for nbr in neighbors:
            if nbr not in seen_edges[vertex]:
                seen_edges[vertex].add(nbr)
                undirected[vertex].append(nbr)
            if vertex not in seen_edges[nbr]:
                seen_edges[nbr].add(vertex)
                undirected[nbr].append(vertex)

    visited = set()
    components: List[List[Any]] = []
    for vertex in undirected:
        if vertex in visited:
            continue
        comp: List[Any] = []
        queue = deque([vertex])
        visited.add(vertex)
        while queue:
            current = queue.popleft()
            comp.append(current)
            for nbr in undirected[current]:
                if nbr not in visited:
                    visited.add(nbr)
                    queue.append(nbr)
        components.append(comp)
    return components
