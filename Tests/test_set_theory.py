"""Tests for Discrete Math Set Theory operations."""
import pytest

from Math.Discrete_Math.Set_Theory import (
    cartesian_product,
    is_subset,
    jaccard_similarity,
    power_set,
    set_complement,
    set_difference,
    set_intersection,
    set_union,
    symmetric_difference,
)


class TestSetOperations:
    """Unit tests for core set operations and algebraic identities."""

    def test_union_and_intersection_multi_set(self) -> None:
        assert set_union({1, 2}, [2, 3], (3, 4)) == {1, 2, 3, 4}
        assert set_union(set(), set()) == set()
        assert set_union([1, 2]) == {1, 2}

        assert set_intersection({1, 2, 3}, [2, 3, 4], (3, 4, 5)) == {3}
        assert set_intersection({1, 2}, {3, 4}) == set()
        assert set_intersection({1, 2}) == {1, 2}

    def test_difference_symmetric_difference_and_complement(self) -> None:
        assert set_difference({1, 2, 3}, {2, 4}) == {1, 3}
        assert symmetric_difference({1, 2, 3}, {2, 3, 4}) == {1, 4}
        assert set_complement({1, 2, 3, 4}, {2, 4}) == {1, 3}
        assert set_complement({1, 2}, set()) == {1, 2}
        assert set_complement({1, 2}, {1, 2}) == set()

    def test_de_morgan_and_distributive_identities(self) -> None:
        universe = {1, 2, 3, 4, 5, 6}
        set_a = {1, 2, 3}
        set_b = {3, 4, 5}
        set_c = {2, 5, 6}

        # De Morgan's Laws: (A U B)' == A' & B' and (A & B)' == A' U B'
        assert set_complement(universe, set_union(set_a, set_b)) == (
            set_intersection(
                set_complement(universe, set_a),
                set_complement(universe, set_b),
            )
        )
        assert set_complement(universe, set_intersection(set_a, set_b)) == (
            set_union(
                set_complement(universe, set_a),
                set_complement(universe, set_b),
            )
        )

        # Distributivity: A & (B U C) == (A & B) U (A & C)
        assert set_intersection(set_a, set_union(set_b, set_c)) == set_union(
            set_intersection(set_a, set_b),
            set_intersection(set_a, set_c),
        )

    def test_cartesian_product_power_set_subset_and_jaccard(self) -> None:
        assert cartesian_product({1, 2}, ("a", "b")) == {
            (1, "a"),
            (1, "b"),
            (2, "a"),
            (2, "b"),
        }
        assert cartesian_product(set(), {1, 2}) == set()

        ps_empty = power_set(set())
        assert ps_empty == [frozenset()]

        ps_three = power_set([1, 2, 3])
        assert len(ps_three) == 8
        assert frozenset() in ps_three
        assert frozenset({1, 2, 3}) in ps_three
        assert len(set(ps_three)) == 8

        assert is_subset({1, 2}, {1, 2, 3}) is True
        assert is_subset({1, 2}, {1, 2}) is True
        assert is_subset({1, 2}, {1, 2}, proper=True) is False
        assert is_subset({1, 2}, {1, 2, 3}, proper=True) is True
        assert is_subset({1, 4}, {1, 2, 3}) is False

        assert jaccard_similarity(set(), set()) == 1.0
        assert jaccard_similarity({1, 2}, {3, 4}) == 0.0
        assert jaccard_similarity({1, 2, 3}, {2, 3, 4}) == pytest.approx(0.5)

    def test_validation_and_bounds(self) -> None:
        for bad in ("abc", b"abc", {"a": 1}, 42):
            with pytest.raises(TypeError):
                set_union(bad)  # type: ignore[arg-type]
            with pytest.raises(TypeError):
                set_difference(bad, {1})  # type: ignore[arg-type]

        with pytest.raises(TypeError):
            set_union([[1, 2]])  # unhashable element

        with pytest.raises(ValueError):
            set_union()
        with pytest.raises(ValueError):
            set_intersection()
        with pytest.raises(ValueError):
            set_complement({1, 2}, {2, 3})
        with pytest.raises(ValueError):
            power_set(range_list := list(range(17)))
        assert len(range_list) == 17

        with pytest.raises(ValueError):
            cartesian_product(list(range(400)), list(range(400)))
        with pytest.raises(TypeError):
            is_subset({1}, {1, 2}, proper=1)  # type: ignore[arg-type]
