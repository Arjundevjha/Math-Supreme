# Graph representation using adjacency matrices and degree analysis
"""Adjacency matrix representation, conversion, and degree helpers."""
from typing import Any, Dict, List, Sequence, Tuple, Union

from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]
MAX_VERTICES = 1000
MAX_EDGES = 100000


def validate_vertex_count(num_vertices: int) -> int:
    """
    Validate that num_vertices is an integer in [1, MAX_VERTICES].

    Parameters:
    num_vertices (int): Number of vertices in the graph.

    Returns:
    int: Validated vertex count.
    """
    return validate_integer(
        num_vertices,
        name="num_vertices",
        min_value=1,
        max_value=MAX_VERTICES,
    )


def validate_adjacency_matrix(
    matrix: Sequence[Sequence[Number]],
) -> List[List[float]]:
    """
    Validate a non-empty square adjacency matrix of finite numbers.

    Parameters:
    matrix (Sequence[Sequence[Number]]): Square n x n numeric matrix.

    Returns:
    List[List[float]]: Normalized n x n matrix of floats.

    Examples:
    >>> validate_adjacency_matrix([[0, 1], [1, 0]])
    [[0.0, 1.0], [1.0, 0.0]]
    """
    if not isinstance(matrix, (list, tuple)):
        raise TypeError("matrix must be a list or tuple of rows.")
    size = len(matrix)
    if size < 1 or size > MAX_VERTICES:
        raise ValueError(
            f"matrix dimension must be between 1 and {MAX_VERTICES}."
        )

    normalized: List[List[float]] = []
    for row_idx, row in enumerate(matrix):
        if not isinstance(row, (list, tuple)):
            raise TypeError("Each row in matrix must be a list or tuple.")
        if len(row) != size:
            raise ValueError("matrix must be square (n x n).")
        normalized_row: List[float] = []
        for col_idx, val in enumerate(row):
            num = validate_real_number(
                val, name=f"matrix[{row_idx}][{col_idx}]"
            )
            normalized_row.append(float(num))
        normalized.append(normalized_row)
    return normalized


def validate_edge_sequence(edges: Any) -> Sequence[Any]:
    """
    Validate that edges is a list or tuple within MAX_EDGES.

    Parameters:
    edges (Any): Sequence of edge tuples.

    Returns:
    Sequence[Any]: The validated edge sequence.
    """
    if not isinstance(edges, (list, tuple)):
        raise TypeError("edges must be a list or tuple.")
    if len(edges) > MAX_EDGES:
        raise ValueError(
            f"Number of edges exceeds maximum limit of {MAX_EDGES}."
        )
    return edges


def _parse_edge_entry(
    edge: Any, num_vertices: int
) -> Tuple[int, int, float]:
    """Validate and normalize a (u, v) or (u, v, weight) edge tuple."""
    if not isinstance(edge, (list, tuple)):
        raise TypeError("Each edge must be a tuple or list.")
    if len(edge) not in (2, 3):
        raise ValueError("Each edge must have 2 or 3 elements.")

    u_val = validate_integer(
        edge[0], name="u", min_value=0, max_value=num_vertices - 1
    )
    v_val = validate_integer(
        edge[1], name="v", min_value=0, max_value=num_vertices - 1
    )
    weight = 1.0 if len(edge) == 2 else float(
        validate_real_number(edge[2], name="weight")
    )
    return u_val, v_val, weight


def build_adjacency_matrix(
    num_vertices: int,
    edges: Sequence[Tuple[Any, ...]],
    directed: bool = False,
) -> List[List[float]]:
    """
    Build an n x n adjacency matrix from a sequence of graph edges.

    Parameters:
    num_vertices (int): Number of vertices (1 <= num_vertices <= 1000).
    edges (Sequence[Tuple]): Edge tuples (u, v) or (u, v, weight).
    directed (bool): Whether edges are directed (default: False).

    Returns:
    List[List[float]]: Populated n x n adjacency matrix.

    Examples:
    >>> build_adjacency_matrix(3, [(0, 1), (1, 2)])
    [[0.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 1.0, 0.0]]
    """
    n_verts = validate_vertex_count(num_vertices)
    if not isinstance(directed, bool):
        raise TypeError("directed must be a boolean.")
    validated_edges = validate_edge_sequence(edges)

    matrix = [[0.0] * n_verts for _ in range(n_verts)]
    for edge in validated_edges:
        u_val, v_val, weight = _parse_edge_entry(edge, n_verts)
        matrix[u_val][v_val] = weight
        if not directed:
            matrix[v_val][u_val] = weight
    return matrix


def adjacency_matrix_to_list(
    matrix: Sequence[Sequence[Number]],
) -> Dict[int, List[Tuple[int, float]]]:
    """
    Convert an adjacency matrix into an adjacency list representation.

    Parameters:
    matrix (Sequence[Sequence[Number]]): Square n x n adjacency matrix.

    Returns:
    Dict[int, List[Tuple[int, float]]]: Mapping u -> [(v, weight), ...].

    Examples:
    >>> adjacency_matrix_to_list([[0, 2], [0, 0]])
    {0: [(1, 2.0)], 1: []}
    """
    normalized = validate_adjacency_matrix(matrix)
    adj_list: Dict[int, List[Tuple[int, float]]] = {}
    for row_idx, row in enumerate(normalized):
        adj_list[row_idx] = [
            (col_idx, weight)
            for col_idx, weight in enumerate(row)
            if weight != 0.0
        ]
    return adj_list


def vertex_degrees(
    matrix: Sequence[Sequence[Number]], directed: bool = False
) -> Dict[int, Any]:
    """
    Compute vertex degrees from an adjacency matrix.

    Parameters:
    matrix (Sequence[Sequence[Number]]): Square n x n adjacency matrix.
    directed (bool): If True, return (in_degree, out_degree) per vertex.

    Returns:
    Dict[int, Any]: Undirected {v: degree} (self-loops add 2) or
        directed {v: (in_degree, out_degree)}.

    Examples:
    >>> vertex_degrees([[0, 1], [1, 0]])
    {0: 1, 1: 1}
    """
    if not isinstance(directed, bool):
        raise TypeError("directed must be a boolean.")
    normalized = validate_adjacency_matrix(matrix)
    size = len(normalized)

    if directed:
        degrees: Dict[int, Tuple[int, int]] = {}
        for v_idx in range(size):
            out_deg = sum(1 for val in normalized[v_idx] if val != 0.0)
            in_deg = sum(1 for row in normalized if row[v_idx] != 0.0)
            degrees[v_idx] = (in_deg, out_deg)
        return degrees

    undirected_degrees: Dict[int, int] = {}
    for v_idx, row in enumerate(normalized):
        deg = 0
        for col_idx, val in enumerate(row):
            if val != 0.0:
                deg += 2 if col_idx == v_idx else 1
        undirected_degrees[v_idx] = deg
    return undirected_degrees
