"""Tests for linear, quadratic, and absolute-value inequality solvers."""
import pytest

from Math.Discrete_Math.Number_Theory.Inequalities import (
    Interval,
    format_solution_set,
    intersect_intervals,
    solve_absolute_value_inequality,
    solve_compound_linear_inequality,
    solve_linear_inequality,
    solve_quadratic_inequality,
)
from Math.utils.math_utils import NEG_INF, POS_INF


def _eval_op(lhs: float, operator: str, rhs: float) -> bool:
    if operator == "<":
        return lhs < rhs
    if operator == "<=":
        return lhs <= rhs
    if operator == ">":
        return lhs > rhs
    return lhs >= rhs


class TestIntervalAlgebra:
    """Tests for Interval methods and solution formatting."""

    def test_contains_notation_and_intersection(self) -> None:
        iv1 = Interval(1.0, 5.0, True, False)
        assert iv1.contains(1.0) is True
        assert iv1.contains(3.0) is True
        assert iv1.contains(5.0) is False
        assert iv1.to_notation() == "[1, 5)"

        iv2 = Interval(3.0, 7.0, False, True)
        inter = intersect_intervals(iv1, iv2)
        assert inter == Interval(3.0, 5.0, False, False)
        assert inter is not None
        assert format_solution_set([inter]) == "(3, 5)"

        # Boundary touch: open/closed vs closed/closed
        assert (
            intersect_intervals(
                Interval(1.0, 3.0, True, False),
                Interval(3.0, 5.0, True, True),
            )
            is None
        )
        point = intersect_intervals(
            Interval(1.0, 3.0, True, True),
            Interval(3.0, 5.0, True, True),
        )
        assert point == Interval(3.0, 3.0, True, True)
        assert format_solution_set([]) == "empty"
        assert (
            format_solution_set(
                [
                    Interval(NEG_INF, -1.0, False, False),
                    Interval(2.0, POS_INF, True, False),
                ]
            )
            == "(-inf, -1) U [2, inf)"
        )


class TestLinearInequalities:
    """Tests for linear and compound linear inequality solvers."""

    def test_linear_positive_negative_and_degenerate(self) -> None:
        # 2x - 4 < 0 => x < 2
        sol1 = solve_linear_inequality(2, -4, "<")
        assert sol1 == [Interval(NEG_INF, 2.0, False, False)]

        # -3x + 6 >= 0 => x <= 2
        sol2 = solve_linear_inequality(-3, 6, ">=")
        assert sol2 == [Interval(NEG_INF, 2.0, False, True)]

        # 2x + 1 > 5 => x > 2
        sol3 = solve_linear_inequality(2, 1, ">", rhs=5)
        assert sol3 == [Interval(2.0, POS_INF, False, False)]

        # Degenerate a == 0: 0*x + 5 > 2 (always true), 0*x + 1 >= 5 (empty)
        assert solve_linear_inequality(0, 5, ">", rhs=2) == [
            Interval(NEG_INF, POS_INF, False, False)
        ]
        assert solve_linear_inequality(0, 1, ">=", rhs=5) == []

    def test_compound_linear_inequalities(self) -> None:
        # 2x - 2 >= 0 (x >= 1) and -x + 5 > 0 (x < 5) => [1, 5)
        sol = solve_compound_linear_inequality(
            [(2, -2, ">=", 0), (-1, 5, ">", 0)]
        )
        assert sol == [Interval(1.0, 5.0, True, False)]

        # Single point: x >= 2 and x <= 2
        pt = solve_compound_linear_inequality(
            [(1, 0, ">=", 2), (1, 0, "<=", 2)]
        )
        assert pt == [Interval(2.0, 2.0, True, True)]

        # Infeasible: x > 3 and x < 1
        assert (
            solve_compound_linear_inequality([(1, 0, ">", 3), (1, 0, "<", 1)])
            == []
        )


class TestQuadraticInequalities:
    """Tests for quadratic inequality solver across all regimes."""

    @pytest.mark.parametrize(
        "a,b,c,rhs",
        [
            (1, -3, 2, 0),    # a > 0, disc > 0 (roots 1, 2)
            (-1, 3, -2, 0),   # a < 0, disc > 0 (roots 1, 2)
            (1, -4, 4, 0),    # a > 0, disc == 0 (root 2)
            (-2, 8, -8, 0),   # a < 0, disc == 0 (root 2)
            (1, 0, 1, 0),     # a > 0, disc < 0 (always > 0)
            (-1, 0, -1, 0),   # a < 0, disc < 0 (always < 0)
            (2, -6, 5, 1),    # non-zero rhs -> 2x^2 - 6x + 4 -> roots 1, 2
        ],
    )
    @pytest.mark.parametrize("op", ["<", "<=", ">", ">="])
    def test_quadratic_point_sampling(
        self, a: float, b: float, c: float, rhs: float, op: str
    ) -> None:
        sol = solve_quadratic_inequality(a, b, c, op, rhs=rhs)
        for x in (-5.0, 0.0, 1.0, 1.5, 2.0, 3.0, 5.0):
            expected = _eval_op(a * x * x + b * x + c, op, rhs)
            actual = any(iv.contains(x) for iv in sol)
            assert actual is expected, f"Failed at x={x} for ({a},{b},{c}) {op} {rhs}"

    def test_quadratic_degenerate_linear(self) -> None:
        assert solve_quadratic_inequality(0, -2, 4, "<=") == [
            Interval(2.0, POS_INF, True, False)
        ]


class TestAbsoluteValueInequalities:
    """Tests for |ax + b| <op> rhs across positive, zero, and negative rhs."""

    @pytest.mark.parametrize(
        "a,b,rhs",
        [
            (2, -4, 6),    # a > 0, rhs > 0 -> points -1, 5
            (-2, 4, 6),    # a < 0, rhs > 0 -> points -1, 5
            (1, -3, 0),    # rhs == 0 -> point 3
            (1, -3, -2),   # rhs < 0
            (0, -5, 3),    # a == 0
            (0, -5, 7),    # a == 0
        ],
    )
    @pytest.mark.parametrize("op", ["<", "<=", ">", ">="])
    def test_abs_point_sampling(
        self, a: float, b: float, rhs: float, op: str
    ) -> None:
        sol = solve_absolute_value_inequality(a, b, op, rhs)
        # Ensure intervals are sorted left-to-right when multiple rays exist
        for prev, nxt in zip(sol, sol[1:]):
            assert prev.upper <= nxt.lower
        for x in (-10.0, -2.0, -1.0, 0.0, 2.0, 3.0, 5.0, 10.0):
            expected = _eval_op(abs(a * x + b), op, rhs)
            actual = any(iv.contains(x) for iv in sol)
            assert actual is expected, f"Failed at x={x} for |{a}x+{b}| {op} {rhs}"


class TestInequalityValidation:
    """Validation tests across all inequality solvers."""

    def test_invalid_inputs_raise(self) -> None:
        for bad_op in ("==", "!=", "=", 5):
            with pytest.raises((TypeError, ValueError)):
                solve_linear_inequality(1, 0, bad_op)  # type: ignore[arg-type]

        with pytest.raises(TypeError):
            solve_linear_inequality(True, 0, "<")  # type: ignore[arg-type]
        with pytest.raises(ValueError):
            solve_quadratic_inequality(float("nan"), 1, 1, "<")
        with pytest.raises(ValueError):
            solve_absolute_value_inequality(1, 1, "<=", POS_INF)
        with pytest.raises(ValueError):
            solve_linear_inequality(10**101, 1, ">")
        with pytest.raises(ValueError):
            solve_compound_linear_inequality([])
