"""Unit tests for all Discrete Math Graph Theory modules."""
import pytest

from Math.Discrete_Math.Graph_Theory import (
    DisjointSet,
    adjacency_matrix_to_list,
    breadth_first_search,
    build_adjacency_matrix,
    can_k_color,
    connected_components,
    depth_first_search,
    dijkstra_path,
    dijkstra_shortest_paths,
    eulerian_status,
    find_eulerian_path,
    find_hamiltonian_path,
    greedy_graph_coloring,
    is_bipartite,
    is_dag,
    kruskal_mst,
    shortest_unweighted_path,
    topological_sort,
    validate_adjacency_matrix,
    vertex_degrees,
)
from Math.utils.math_utils import POS_INF


def test_adjacency_matrix_and_degrees():
    """Verify matrix construction, list conversion, and Handshaking Lemma."""
    mat = build_adjacency_matrix(3, [(0, 1), (1, 2, 2.5)])
    assert mat == [
        [0.0, 1.0, 0.0],
        [1.0, 0.0, 2.5],
        [0.0, 2.5, 0.0],
    ]
    assert adjacency_matrix_to_list(mat) == {
        0: [(1, 1.0)],
        1: [(0, 1.0), (2, 2.5)],
        2: [(1, 2.5)],
    }

    # Include self-loop on vertex 0 and verify Handshaking Lemma (sum = 2|E|)
    loop_mat = [[1, 1, 0], [1, 0, 1], [0, 1, 0]]
    undirected_deg = vertex_degrees(loop_mat, directed=False)
    assert undirected_deg == {0: 3, 1: 2, 2: 1}
    assert sum(undirected_deg.values()) % 2 == 0

    dir_mat = build_adjacency_matrix(3, [(0, 1), (0, 2)], directed=True)
    assert vertex_degrees(dir_mat, directed=True) == {
        0: (0, 2),
        1: (1, 0),
        2: (1, 0),
    }


def test_bfs_dfs_paths_and_components():
    """Verify BFS, iterative DFS, unweighted shortest path, and components."""
    graph = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }
    assert breadth_first_search(graph, "A") == ["A", "B", "C", "D", "E"]
    assert depth_first_search(graph, "A") == ["A", "B", "D", "C", "E"]
    assert shortest_unweighted_path(graph, "A", "E") == ["A", "C", "E"]
    assert shortest_unweighted_path(graph, "A", "A") == ["A"]
    assert shortest_unweighted_path(graph, "D", "E") is None

    disconnected = {1: [2], 2: [1], 3: [4], 4: [3], 5: []}
    assert connected_components(disconnected) == [[1, 2], [3, 4], [5]]


def test_dijkstra_shortest_paths():
    """Verify Dijkstra distances, tie-breaking, and unreachable vertices."""
    graph = {
        "S": [("A", 1), ("B", 4)],
        "A": [("B", 2), ("C", 5)],
        "B": [("C", 1)],
        "C": [],
        "Z": [],
    }
    distances, _ = dijkstra_shortest_paths(graph, "S")
    assert distances == {
        "S": 0.0,
        "A": 1.0,
        "B": 3.0,
        "C": 4.0,
        "Z": POS_INF,
    }
    assert dijkstra_path(graph, "S", "C") == (4.0, ["S", "A", "B", "C"])
    assert dijkstra_path(graph, "S", "S") == (0.0, ["S"])
    assert dijkstra_path(graph, "S", "Z") == (POS_INF, [])

    # Equal-weight tie with non-comparable vertex labels (int vs str)
    mixed = {"start": [(1, 2.0), ("b", 2.0)], 1: [("end", 1.0)], "b": []}
    assert dijkstra_path(mixed, "start", "end") == (3.0, ["start", 1, "end"])


def test_kruskal_mst_and_disjoint_set():
    """Verify DisjointSet operations and Kruskal's MST and forest modes."""
    dsu = DisjointSet(4)
    assert dsu.union(0, 1) is True
    assert dsu.union(1, 0) is False
    assert dsu.find(0) == dsu.find(1)

    edges = [
        (0, 1, 4),
        (0, 2, 1),
        (1, 2, 2),
        (1, 3, 5),
        (2, 3, 3),
        (0, 0, 0),
    ]
    total, mst = kruskal_mst(4, edges, require_connected=True)
    assert total == pytest.approx(6.0)
    assert len(mst) == 3
    assert mst == [(0, 2, 1.0), (1, 2, 2.0), (2, 3, 3.0)]

    forest_weight, forest_edges = kruskal_mst(4, [(0, 1, 2.0)])
    assert forest_weight == pytest.approx(2.0)
    assert forest_edges == [(0, 1, 2.0)]
    with pytest.raises(ValueError):
        kruskal_mst(4, [(0, 1, 2.0)], require_connected=True)


def test_topological_sort_and_is_dag():
    """Verify Kahn topological ordering and cycle detection."""
    dag = {
        "prep": ["cook", "plate"],
        "cook": ["serve"],
        "plate": ["serve"],
        "serve": [],
    }
    order = topological_sort(dag)
    pos = {node: idx for idx, node in enumerate(order)}
    for u_node, neighbors in dag.items():
        for v_node in neighbors:
            assert pos[u_node] < pos[v_node]
    assert is_dag(dag) is True

    cyclic = {0: [1], 1: [2], 2: [0]}
    assert is_dag(cyclic) is False
    with pytest.raises(ValueError):
        topological_sort(cyclic)


def test_graph_coloring_and_bipartite():
    """Verify greedy coloring invariant, bipartiteness, and exact k-color."""
    triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    coloring = greedy_graph_coloring(triangle)
    for u_node, neighbors in triangle.items():
        for v_node in neighbors:
            assert coloring[u_node] != coloring[v_node]

    bipartite, bi_colors = is_bipartite(
        {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    )
    assert bipartite is True
    assert bi_colors[0] != bi_colors[1]
    assert is_bipartite(triangle) == (False, {})
    assert is_bipartite({0: [0]}) == (False, {})

    assert can_k_color(triangle, 2) is None
    tri_3 = can_k_color(triangle, 3)
    assert tri_3 is not None and len(set(tri_3.values())) == 3

    k4 = {
        0: [1, 2, 3],
        1: [0, 2, 3],
        2: [0, 1, 3],
        3: [0, 1, 2],
    }
    assert can_k_color(k4, 3) is None
    assert can_k_color(k4, 4) is not None


def test_eulerian_and_hamiltonian_paths():
    """Verify Eulerian circuits/paths and Hamiltonian paths/cycles."""
    triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    assert eulerian_status(triangle) == "eulerian_circuit"
    circuit = find_eulerian_path(triangle)
    assert circuit is not None
    assert len(circuit) == 4
    assert circuit[0] == circuit[-1]

    # House graph: square 0-1-2-3-0 plus roof 0-4-1 (odd vertices: 0 and 1)
    house = {
        0: [1, 3, 4],
        1: [0, 2, 4],
        2: [1, 3],
        3: [0, 2],
        4: [0, 1],
    }
    assert eulerian_status(house) == "eulerian_path"
    e_path = find_eulerian_path(house)
    assert e_path is not None
    assert len(e_path) == 7
    traversed = {
        tuple(sorted((e_path[i], e_path[i + 1])))
        for i in range(len(e_path) - 1)
    }
    assert len(traversed) == 6

    disconnected_edges = {0: [1], 1: [0], 2: [3], 3: [2]}
    assert eulerian_status(disconnected_edges) == "none"
    assert find_eulerian_path(disconnected_edges) is None

    square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
    h_cycle = find_hamiltonian_path(square, cycle=True)
    assert h_cycle is not None
    assert len(h_cycle) == 5
    assert h_cycle[0] == h_cycle[-1]
    assert set(h_cycle[:-1]) == {0, 1, 2, 3}

    # Star graph on 4 vertices has no Hamiltonian path or cycle
    star = {0: [1, 2, 3], 1: [0], 2: [0], 3: [0]}
    assert find_hamiltonian_path(star, cycle=False) is None
    assert find_hamiltonian_path(star, cycle=True) is None


def test_graph_theory_validation_and_bounds():
    """Verify strict typing, negative weights, self-loops, and DoS limits."""
    with pytest.raises(ValueError):
        validate_adjacency_matrix([])
    with pytest.raises(ValueError):
        validate_adjacency_matrix([[0, 1], [1]])
    with pytest.raises(ValueError):
        build_adjacency_matrix(2, [(0, 5)])
    with pytest.raises(TypeError):
        build_adjacency_matrix(2, [(0, 1)], directed="no")

    with pytest.raises(ValueError):
        breadth_first_search({0: [1]}, 99)
    with pytest.raises(ValueError):
        shortest_unweighted_path({0: [1]}, 0, 99)

    with pytest.raises(ValueError):
        dijkstra_shortest_paths({0: [(1, -1)]}, 0)
    with pytest.raises(TypeError):
        dijkstra_shortest_paths({0: [(1, True)]}, 0)

    with pytest.raises(ValueError):
        kruskal_mst(2, [(0, 1, POS_INF)])
    with pytest.raises(ValueError):
        can_k_color({i: [] for i in range(21)}, 3)
    with pytest.raises(ValueError):
        find_hamiltonian_path({i: [] for i in range(17)})
    with pytest.raises(ValueError):
        find_eulerian_path({0: [0]})
