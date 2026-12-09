# Graph Theory package
"""Graph representation, traversal, shortest paths, MST, and coloring."""
# pylint: disable=invalid-name

from .adjacency_matrix import (
    adjacency_matrix_to_list,
    build_adjacency_matrix,
    validate_adjacency_matrix,
    validate_edge_sequence,
    validate_vertex_count,
    vertex_degrees,
)
from .bfs_dfs import (
    breadth_first_search,
    connected_components,
    depth_first_search,
    shortest_unweighted_path,
    validate_graph_dict,
)
from .eulerian_hamiltonian_paths import (
    eulerian_status,
    find_eulerian_path,
    find_hamiltonian_path,
)
from .graph_coloring import (
    can_k_color,
    greedy_graph_coloring,
    is_bipartite,
)
from .kruskal_mst import DisjointSet, kruskal_mst
from .shortest_path_dijkstra import dijkstra_path, dijkstra_shortest_paths
from .topological_sort import is_dag, topological_sort

__all__ = [
    "DisjointSet",
    "adjacency_matrix_to_list",
    "breadth_first_search",
    "build_adjacency_matrix",
    "can_k_color",
    "connected_components",
    "depth_first_search",
    "dijkstra_path",
    "dijkstra_shortest_paths",
    "eulerian_status",
    "find_eulerian_path",
    "find_hamiltonian_path",
    "greedy_graph_coloring",
    "is_bipartite",
    "is_dag",
    "kruskal_mst",
    "shortest_unweighted_path",
    "topological_sort",
    "validate_adjacency_matrix",
    "validate_edge_sequence",
    "validate_graph_dict",
    "validate_vertex_count",
    "vertex_degrees",
]
