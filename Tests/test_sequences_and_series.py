"""Unit tests for Arithmetic, Geometric, and Fibonacci sequences and series."""
import pytest

from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_sequence import (
    arithmetic_nth_term,
    arithmetic_sequence,
)
from Math.Discrete_Math.Number_Theory.Sequences_and_Series.arithmetic_series import (
    arithmetic_series_sum,
    arithmetic_series_sum_endpoints,
)
from Math.Discrete_Math.Number_Theory.Sequences_and_Series.fibonacci_sequence import (
    fibonacci_nth,
    fibonacci_sequence,
)
from Math.Discrete_Math.Number_Theory.Sequences_and_Series.geometric_sequence import (
    geometric_nth_term,
    geometric_sequence,
)
from Math.Discrete_Math.Number_Theory.Sequences_and_Series.geometric_series import (
    geometric_series_sum,
    infinite_geometric_series_sum,
)


def test_arithmetic_sequence_and_series():
    assert arithmetic_nth_term(3, 5, 4) == pytest.approx(18.0)
    assert arithmetic_sequence(2, 3, 4) == [2.0, 5.0, 8.0, 11.0]
    assert arithmetic_sequence(2, 3, 0) == []
    assert arithmetic_series_sum(1, 1, 10) == pytest.approx(55.0)
    assert arithmetic_series_sum(1, 1, 0) == 0.0
    assert arithmetic_series_sum_endpoints(1, 100, 100) == pytest.approx(
        5050.0
    )

    with pytest.raises(ValueError):
        arithmetic_nth_term(1, 1, 0)
    with pytest.raises(TypeError):
        arithmetic_sequence(True, 1, 5)


def test_geometric_sequence_and_series():
    assert geometric_nth_term(2, 3, 4) == pytest.approx(54.0)
    assert geometric_sequence(2, 3, 4) == [2.0, 6.0, 18.0, 54.0]
    assert geometric_sequence(2, 3, 0) == []
    assert geometric_series_sum(1, 2, 5) == pytest.approx(31.0)
    assert geometric_series_sum(3, 1, 4) == pytest.approx(12.0)
    assert geometric_series_sum(3, 2, 0) == 0.0
    assert infinite_geometric_series_sum(1, 0.5) == pytest.approx(2.0)

    with pytest.raises(ValueError):
        infinite_geometric_series_sum(1, 1.0)
    with pytest.raises(ValueError):
        infinite_geometric_series_sum(1, -1.5)
    with pytest.raises(ValueError):
        geometric_nth_term(2.0, 10.0, 500)


def test_fibonacci_sequence():
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert [fibonacci_nth(i) for i in range(10)] == expected
    assert fibonacci_sequence(10) == expected
    assert fibonacci_sequence(0) == []
    assert fibonacci_sequence(1) == [0]
    assert fibonacci_nth(50) == 12586269025

    with pytest.raises(ValueError):
        fibonacci_nth(-1)
    with pytest.raises(TypeError):
        fibonacci_sequence(True)
