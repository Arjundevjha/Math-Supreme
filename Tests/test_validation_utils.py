"""Tests for shared validation helpers and constants in Math.utils.math_utils."""
import pytest

from Math.utils.math_utils import (
    NEG_INF,
    POS_INF,
    evaluate_real_callable,
    is_finite_number,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)


def test_infinity_constants():
    """POS_INF and NEG_INF represent positive and negative infinity."""
    assert POS_INF > 1e308
    assert NEG_INF < -1e308
    assert POS_INF == float("inf")
    assert NEG_INF == float("-inf")


@pytest.mark.parametrize(
    "value,expected",
    [
        (0, True),
        (-42, True),
        (3.14, True),
        (True, False),
        (False, False),
        ("1", False),
        (None, False),
        (POS_INF, False),
        (NEG_INF, False),
        (float("nan"), False),
    ],
)
def test_is_finite_number(value, expected):
    """is_finite_number accepts finite int/float and rejects bool/non-finite."""
    assert is_finite_number(value) is expected


def test_validate_real_number_valid_and_bounds():
    """validate_real_number validates types, finiteness, zero, and bounds."""
    assert validate_real_number(5) == 5
    assert validate_real_number(-2.5, min_value=-3, max_value=0) == -2.5

    with pytest.raises(TypeError):
        validate_real_number(True, name="x")
    with pytest.raises(TypeError):
        validate_real_number("abc", name="x")
    with pytest.raises(ValueError):
        validate_real_number(POS_INF, name="x")
    with pytest.raises(ValueError):
        validate_real_number(float("nan"), name="x")
    with pytest.raises(ValueError):
        validate_real_number(0, name="x", allow_zero=False)
    with pytest.raises(ValueError):
        validate_real_number(-1, name="x", min_value=0)
    with pytest.raises(ValueError):
        validate_real_number(11, name="x", max_value=10)


def test_validate_integer_valid_and_bounds():
    """validate_integer accepts ints, rejects bool/float, and checks bounds."""
    assert validate_integer(0) == 0
    assert validate_integer(7, min_value=1, max_value=10) == 7

    with pytest.raises(TypeError):
        validate_integer(False, name="n")
    with pytest.raises(TypeError):
        validate_integer(3.0, name="n")
    with pytest.raises(ValueError):
        validate_integer(-1, name="n", min_value=0)
    with pytest.raises(ValueError):
        validate_integer(101, name="n", max_value=100)


def test_validate_numeric_sequence():
    """validate_numeric_sequence validates container, lengths, and elements."""
    assert validate_numeric_sequence((1, 2.5, -3)) == [1, 2.5, -3]

    with pytest.raises(TypeError):
        validate_numeric_sequence({1, 2}, name="seq")
    with pytest.raises(ValueError):
        validate_numeric_sequence([], name="seq", min_length=1)
    with pytest.raises(ValueError):
        validate_numeric_sequence([1, 2, 3], name="seq", max_length=2)
    with pytest.raises(TypeError):
        validate_numeric_sequence([1, True], name="seq")
    with pytest.raises(ValueError):
        validate_numeric_sequence([1, POS_INF], name="seq")


def test_evaluate_real_callable():
    """evaluate_real_callable validates finite returns and catches overflow."""
    assert evaluate_real_callable(lambda x: x * 2, 3) == 6.0
    with pytest.raises(ValueError):
        evaluate_real_callable(lambda x: x, POS_INF)
    with pytest.raises(ValueError):
        evaluate_real_callable(lambda x: x ** 2, 1e200)
