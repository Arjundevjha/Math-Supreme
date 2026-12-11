"""Tests for cot, arccos, sum-to-product, half-angle, and sine/cosine rule."""
import pytest

from Math.Geometry.Trigonometry import (
    arccos,
    cos_half_angle,
    cos_minus_cos,
    cos_plus_cos,
    cosine_rule_for_angle,
    cosine_rule_for_side,
    cotangent,
    law_of_sines_angle,
    law_of_sines_side,
    sin_half_angle,
    sin_minus_sin,
    sin_plus_sin,
    tan_half_angle,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import PI


def test_cotangent_and_poles():
    """cotangent matches cos/sin and raises at multiples of pi."""
    assert cotangent(PI / 4.0) == pytest.approx(1.0, abs=1e-10)
    assert cotangent(PI / 2.0) == pytest.approx(0.0, abs=1e-10)
    assert cotangent(-PI / 4.0) == pytest.approx(-1.0, abs=1e-10)
    with pytest.raises(ValueError):
        cotangent(0.0)
    with pytest.raises(ValueError):
        cotangent(PI)
    with pytest.raises(TypeError):
        cotangent(True)


def test_arccos_values_and_domain():
    """arccos returns principal values in [0, pi] and validates [-1, 1]."""
    assert arccos(1) == 0.0
    assert arccos(0) == pytest.approx(PI / 2.0, abs=1e-12)
    assert arccos(-1) == pytest.approx(PI, abs=1e-12)
    assert arccos(0.5) == pytest.approx(PI / 3.0, abs=1e-10)
    assert arccos(-0.5) == pytest.approx(2.0 * PI / 3.0, abs=1e-10)
    with pytest.raises(ValueError):
        arccos(1.01)
    with pytest.raises(ValueError):
        arccos(-1.01)
    with pytest.raises(TypeError):
        arccos(False)


def test_sum_to_product_identities():
    """Sum-to-product functions match direct trig sums and differences."""
    for alpha, beta in ((0.4, 1.1), (-0.7, 2.3), (1.8, 0.2)):
        assert sin_plus_sin(alpha, beta) == pytest.approx(
            sine(alpha) + sine(beta), abs=1e-10
        )
        assert sin_minus_sin(alpha, beta) == pytest.approx(
            sine(alpha) - sine(beta), abs=1e-10
        )
        assert cos_plus_cos(alpha, beta) == pytest.approx(
            cosine(alpha) + cosine(beta), abs=1e-10
        )
        assert cos_minus_cos(alpha, beta) == pytest.approx(
            cosine(alpha) - cosine(beta), abs=1e-10
        )


def test_half_angle_identities_across_quadrants():
    """Half-angle functions match direct sin/cos/tan(x/2) in all quadrants."""
    for angle in (0.6, 2.2, 3.8, 5.2, -1.2):
        assert sin_half_angle(angle) == pytest.approx(
            sine(angle / 2.0), abs=1e-10
        )
        assert cos_half_angle(angle) == pytest.approx(
            cosine(angle / 2.0), abs=1e-10
        )
        assert tan_half_angle(angle) == pytest.approx(
            sine(angle / 2.0) / cosine(angle / 2.0), abs=1e-10
        )
    with pytest.raises(ValueError):
        tan_half_angle(PI)


def test_sine_and_cosine_rule():
    """Law of sines and re-exported cosine rule solve triangles accurately."""
    # Equilateral triangle with side 5 and angles pi/3
    assert law_of_sines_side(5.0, PI / 3.0, PI / 3.0) == pytest.approx(
        5.0, abs=1e-10
    )
    # 30-60-90 triangle: opposite 30 deg is 3, opposite 90 deg is 6
    assert law_of_sines_angle(6.0, 3.0, PI / 2.0) == pytest.approx(
        PI / 6.0, abs=1e-10
    )
    # Cosine rule re-exports
    assert cosine_rule_for_side(3.0, 4.0, PI / 2.0) == pytest.approx(
        5.0, abs=1e-6
    )
    assert cosine_rule_for_angle(3.0, 4.0, 5.0) == pytest.approx(
        PI / 2.0, abs=1e-6
    )

    with pytest.raises(ValueError):
        law_of_sines_side(-1.0, PI / 3.0, PI / 3.0)
    with pytest.raises(ValueError):
        law_of_sines_side(5.0, 2.0, 2.0)
    with pytest.raises(ValueError):
        law_of_sines_angle(1.0, 5.0, PI / 2.0)
