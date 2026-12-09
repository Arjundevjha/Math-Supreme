"""Unit tests for Numerical Optimisation and Linear Programming modules."""
import pytest

from Math.Numerical_Methods.Optimisation import (
    find_local_extrema,
    golden_section_search,
    gradient_descent,
    gradient_descent_backtracking,
    numerical_gradient,
)
from Math.Optimization_and_Operations_Research.Linear_Programming import (
    least_cost_method,
    northwest_corner_method,
    simplex_maximize,
    simplex_minimize,
    solve_transportation,
)
from Math.utils.math_utils import POS_INF


def test_gradient_descent_and_backtracking():
    """Verify numerical gradient, fixed-step GD, and Armijo backtracking."""
    def quad(pt):
        return (pt[0] - 2.0) ** 2 + 2.0 * (pt[1] + 3.0) ** 2

    def quad_grad(pt):
        return [2.0 * (pt[0] - 2.0), 4.0 * (pt[1] + 3.0)]

    grad = numerical_gradient(quad, [4.0, -1.0])
    assert grad == pytest.approx([4.0, 8.0], abs=1e-6)

    res_gd = gradient_descent(
        quad, [0.0, 0.0], learning_rate=0.2, max_iter=500
    )
    assert res_gd["converged"] is True
    assert res_gd["point"] == pytest.approx([2.0, -3.0], abs=1e-6)
    assert res_gd["value"] == pytest.approx(0.0, abs=1e-10)

    # Rosenbrock valley via Armijo backtracking with analytical gradient
    def rosen(pt):
        return (1.0 - pt[0]) ** 2 + 100.0 * (pt[1] - pt[0] ** 2) ** 2

    def rosen_grad(pt):
        dx = -2.0 * (1.0 - pt[0]) - 400.0 * pt[0] * (pt[1] - pt[0] ** 2)
        dy = 200.0 * (pt[1] - pt[0] ** 2)
        return [dx, dy]

    res_bt = gradient_descent_backtracking(
        rosen, [-1.2, 1.0], grad_func=rosen_grad, max_iter=30000, tol=1e-5
    )
    assert res_bt["converged"] is True
    assert res_bt["point"] == pytest.approx([1.0, 1.0], abs=1e-4)
    assert res_bt["value"] == pytest.approx(0.0, abs=1e-8)

    # Analytical grad matches numerical
    assert quad_grad([2.0, -3.0]) == [0.0, 0.0]


def test_golden_section_and_local_extrema():
    """Verify 1D golden-section search and multi-extremum classification."""
    x_min, f_min = golden_section_search(lambda x: (x - 3.0) ** 2 + 1.0, 0, 5)
    assert x_min == pytest.approx(3.0, abs=1e-7)
    assert f_min == pytest.approx(1.0, abs=1e-10)

    x_max, f_max = golden_section_search(
        lambda x: -(x + 1.5) ** 2 + 7.0, -5, 5, find_max=True
    )
    assert x_max == pytest.approx(-1.5, abs=1e-7)
    assert f_max == pytest.approx(7.0, abs=1e-10)

    # Cubic f(x) = x^3 - 3x has local max at x = -1 and local min at x = 1
    ext = find_local_extrema(lambda x: x ** 3 - 3.0 * x, -3.0, 3.0)
    assert len(ext) == 2
    assert ext[0]["x"] == pytest.approx(-1.0, abs=1e-4)
    assert ext[0]["type"] == "maximum"
    assert ext[1]["x"] == pytest.approx(1.0, abs=1e-4)
    assert ext[1]["type"] == "minimum"


def test_simplex_maximize_and_minimize():
    """Verify 2D/3D Simplex maximization, minimization, and unbounded check."""
    res_2d = simplex_maximize(
        [3, 2], [[2, 1], [1, 1], [1, 0]], [100, 80, 40]
    )
    assert res_2d["status"] == "optimal"
    assert res_2d["optimal_value"] == pytest.approx(180.0)
    assert res_2d["solution"] == pytest.approx([20.0, 60.0])

    # 3D LP: max 5x + 4y + 3z s.t. 2x+3y+z<=5, 4x+y+2z<=11, 3x+4y+2z<=8
    res_3d = simplex_maximize(
        [5, 4, 3],
        [[2, 3, 1], [4, 1, 2], [3, 4, 2]],
        [5, 11, 8],
    )
    assert res_3d["optimal_value"] == pytest.approx(13.0)
    assert res_3d["solution"] == pytest.approx([2.0, 0.0, 1.0])

    res_min = simplex_minimize(
        [-3, -2], [[2, 1], [1, 1], [1, 0]], [100, 80, 40]
    )
    assert res_min["optimal_value"] == pytest.approx(-180.0)
    assert res_min["solution"] == pytest.approx([20.0, 60.0])

    with pytest.raises(ValueError):
        simplex_maximize([1, 1], [[-1, 1]], [2])


def test_transportation_problem_solvers():
    """Verify NW Corner, Least-Cost, and MODI optimal transportation."""
    supply = [20, 30, 25]
    demand = [10, 15, 25, 25]
    costs = [
        [8, 6, 10, 9],
        [9, 12, 13, 7],
        [14, 9, 16, 5],
    ]
    nw_alloc = northwest_corner_method(supply, demand)
    nw_cost = sum(
        nw_alloc[r][c] * costs[r][c]
        for r in range(3)
        for c in range(4)
    )
    lc_res = least_cost_method(supply, demand, costs)
    opt_res = solve_transportation(supply, demand, costs)

    assert opt_res["balanced"] is True
    assert opt_res["total_cost"] <= lc_res["total_cost"] <= nw_cost
    assert opt_res["total_cost"] == pytest.approx(615.0)

    # Also test a case where MODI strictly improves over Least-Cost
    strict_res = solve_transportation(
        [10, 10], [10, 10], [[1, 2], [2, 10]]
    )
    strict_lc = least_cost_method([10, 10], [10, 10], [[1, 2], [2, 10]])
    assert strict_res["total_cost"] < strict_lc["total_cost"]
    assert strict_res["total_cost"] == pytest.approx(40.0)
    for r_idx, row in enumerate(opt_res["allocation"]):
        assert sum(row) == pytest.approx(supply[r_idx])
    for c_idx in range(4):
        assert sum(
            opt_res["allocation"][r][c_idx] for r in range(3)
        ) == pytest.approx(demand[c_idx])

    # Unbalanced problem (excess supply -> dummy demand column added)
    unbal = solve_transportation([30, 30], [20, 20], [[4, 1], [3, 2]])
    assert unbal["balanced"] is False
    assert unbal["total_cost"] == pytest.approx(80.0)


def test_optimization_and_lp_validation():
    """Verify strict typing, domain bounds, and divergence guards."""
    with pytest.raises(ValueError):
        gradient_descent(
            lambda pt: -(pt[0] * pt[0]),
            [1e200],
            grad_func=lambda pt: [-2.0 * pt[0]],
            learning_rate=1e110,
            max_iter=5,
        )
    with pytest.raises(ValueError):
        golden_section_search(lambda x: x * x, 5.0, 2.0)
    with pytest.raises(TypeError):
        golden_section_search(lambda x: x * x, 0.0, 1.0, find_max="yes")
    with pytest.raises(ValueError):
        find_local_extrema(lambda x: x * x, 0.0, 2.0, samples=5)

    with pytest.raises(ValueError):
        simplex_maximize([1, 2], [[1, 1]], [-5])
    with pytest.raises(ValueError):
        simplex_maximize([1, 2], [[1]], [5])
    with pytest.raises(TypeError):
        simplex_minimize([True, 1], [[1, 1]], [5])

    with pytest.raises(ValueError):
        northwest_corner_method([10, 10], [5, 5])
    with pytest.raises(ValueError):
        solve_transportation([10], [10], [[POS_INF]])
