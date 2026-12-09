# Kruskal's Minimum Spanning Tree algorithm with Disjoint-Set Union
"""Kruskal's MST algorithm and Union-Find (DisjointSet) data structure."""
from typing import List, Sequence, Tuple, Union

from Math.Discrete_Math.Graph_Theory.adjacency_matrix import (
    validate_edge_sequence,
    validate_vertex_count,
)
from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]


class DisjointSet:
    """Disjoint-Set Union (Union-Find) with path halving and union by rank."""

    def __init__(self, size: int) -> None:
        """
        Initialize a DisjointSet with elements 0 through size - 1.

        Parameters:
        size (int): Number of elements (1 <= size <= 1000).
        """
        validated_size = validate_vertex_count(size)
        self.parent = list(range(validated_size))
        self.rank = [0] * validated_size

    def find(self, node: int) -> int:
        """
        Find the representative root of node using iterative path halving.

        Parameters:
        node (int): Element index in [0, size - 1].

        Returns:
        int: Root representative of node's component.
        """
        idx = validate_integer(
            node, name="node", min_value=0, max_value=len(self.parent) - 1
        )
        while self.parent[idx] != idx:
            self.parent[idx] = self.parent[self.parent[idx]]
            idx = self.parent[idx]
        return idx

    def union(self, first: int, second: int) -> bool:
        """
        Merge the sets containing first and second.

        Parameters:
        first (int): First element index.
        second (int): Second element index.

        Returns:
        bool: True if two distinct components were merged, False otherwise.
        """
        root_a = self.find(first)
        root_b = self.find(second)
        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1
        return True


def kruskal_mst(
    num_vertices: int,
    edges: Sequence[Tuple[int, int, Number]],
    require_connected: bool = False,
) -> Tuple[float, List[Tuple[int, int, float]]]:
    """
    Compute a Minimum Spanning Tree (or Forest) using Kruskal's algorithm.

    Parameters:
    num_vertices (int): Number of vertices (1 <= num_vertices <= 1000).
    edges (Sequence[Tuple]): Weighted edge tuples (u, v, weight).
    require_connected (bool): If True, raise ValueError when disconnected.

    Returns:
    Tuple[float, List[Tuple[int, int, float]]]: (total_weight, mst_edges).

    Examples:
    >>> kruskal_mst(3, [(0, 1, 1), (1, 2, 2), (0, 2, 5)])
    (3.0, [(0, 1, 1.0), (1, 2, 2.0)])
    """
    n_verts = validate_vertex_count(num_vertices)
    if not isinstance(require_connected, bool):
        raise TypeError("require_connected must be a boolean.")
    validated_edges = validate_edge_sequence(edges)

    parsed_edges: List[Tuple[float, int, int]] = []
    for edge in validated_edges:
        if not isinstance(edge, (list, tuple)) or len(edge) != 3:
            raise ValueError("Each edge must be a 3-tuple (u, v, weight).")
        u_val = validate_integer(
            edge[0], name="u", min_value=0, max_value=n_verts - 1
        )
        v_val = validate_integer(
            edge[1], name="v", min_value=0, max_value=n_verts - 1
        )
        weight = float(validate_real_number(edge[2], name="weight"))
        if u_val != v_val:
            parsed_edges.append((weight, u_val, v_val))

    parsed_edges.sort()
    dsu = DisjointSet(n_verts)
    mst_edges: List[Tuple[int, int, float]] = []
    total_weight = 0.0

    for weight, u_val, v_val in parsed_edges:
        if dsu.union(u_val, v_val):
            mst_edges.append((u_val, v_val, weight))
            total_weight += weight
            if len(mst_edges) == n_verts - 1:
                break

    if require_connected and len(mst_edges) < n_verts - 1:
        raise ValueError(
            "Graph is disconnected; spanning tree does not exist."
        )
    return total_weight, mst_edges
