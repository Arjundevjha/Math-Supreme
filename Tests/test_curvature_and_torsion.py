"""Tests for Differential_Geometry_Intro curvature_and_torsion."""
import pytest

from Math.Geometry.Differential_Geometry_Intro import (
    curvature,
    curve_derivatives,
    frenet_serret_frame,
    radius_of_curvature,
    torsion,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.Linear_Algebra.Vectors.dot_product import dot_product
from Math.Linear_Algebra.Vectors.magnitude import vector_magnitude


def _circle_xy(radius: float):
    """Return a planar circle of given radius in the xy-plane."""
    return lambda t: (radius * cosine(t), radius * sine(t), 0.0)


def _circular_helix(a: float, b: float):
    """Return a circular helix r(t) = (a cos t, a sin t, b t)."""
    return lambda t: (a * cosine(t), a * sine(t), b * t)


def test_circle_curvature_radius_and_zero_torsion():
    curve = _circle_xy(3.0)
    assert curvature(curve, 0.7) == pytest.approx(1.0 / 3.0, rel=1e-5)
    assert radius_of_curvature(curve, 0.7) == pytest.approx(3.0, rel=1e-5)
    assert torsion(curve, 0.7) == pytest.approx(0.0, abs=1e-5)


def test_circular_helix_exact_curvature_and_torsion():
    # For r(t) = (a cos t, a sin t, b t):
    # kappa = a / (a^2 + b^2), tau = b / (a^2 + b^2)
    a_val, b_val = 2.0, 1.5
    helix = _circular_helix(a_val, b_val)
    denom = a_val * a_val + b_val * b_val
    expected_kappa = a_val / denom
    expected_tau = b_val / denom

    assert curvature(helix, 1.0) == pytest.approx(expected_kappa, rel=1e-4)
    assert torsion(helix, 1.0) == pytest.approx(expected_tau, rel=1e-3)
    assert radius_of_curvature(helix, 1.0) == pytest.approx(
        1.0 / expected_kappa, rel=1e-4
    )


def test_frenet_serret_frame_orthonormality():
    helix = _circular_helix(2.0, 1.0)
    frame = frenet_serret_frame(helix, 0.5)
    t_vec = frame["T"]
    n_vec = frame["N"]
    b_vec = frame["B"]

    assert isinstance(t_vec, list)
    assert isinstance(n_vec, list)
    assert isinstance(b_vec, list)
    assert vector_magnitude(t_vec) == pytest.approx(1.0, abs=1e-6)
    assert vector_magnitude(n_vec) == pytest.approx(1.0, abs=1e-6)
    assert vector_magnitude(b_vec) == pytest.approx(1.0, abs=1e-6)
    assert dot_product(t_vec, n_vec) == pytest.approx(0.0, abs=1e-6)
    assert dot_product(t_vec, b_vec) == pytest.approx(0.0, abs=1e-6)
    assert dot_product(n_vec, b_vec) == pytest.approx(0.0, abs=1e-6)
    assert frame["curvature"] == pytest.approx(2.0 / 5.0, rel=1e-4)
    assert frame["torsion"] == pytest.approx(1.0 / 5.0, rel=1e-3)


def test_twisted_cubic_derivatives_and_curvature():
    # r(t) = (t, t^2, t^3) at t=0: r'=(1,0,0), r''=(0,2,0), r'''=(0,0,6)
    # kappa(0) = 2, tau(0) = 3
    twisted = lambda t: (t, t * t, t * t * t)
    d1, d2, d3 = curve_derivatives(twisted, 0.0, h=1e-3)
    assert d1 == pytest.approx([1.0, 0.0, 0.0], abs=1e-5)
    assert d2 == pytest.approx([0.0, 2.0, 0.0], abs=1e-5)
    assert d3 == pytest.approx([0.0, 0.0, 6.0], abs=1e-3)
    assert curvature(twisted, 0.0, h=1e-3) == pytest.approx(2.0, rel=1e-4)
    assert torsion(twisted, 0.0, h=1e-3) == pytest.approx(3.0, rel=1e-3)


def test_straight_line_and_error_cases():
    line = lambda t: (2.0 * t + 1.0, -t, 3.0 * t)
    assert curvature(line, 1.0) == pytest.approx(0.0, abs=1e-9)
    with pytest.raises(ValueError):
        radius_of_curvature(line, 1.0)
    with pytest.raises(ValueError):
        torsion(line, 1.0)
    with pytest.raises(ValueError):
        frenet_serret_frame(line, 1.0)

    # Stationary (non-regular) curve
    stationary = lambda t: (1.0, 2.0, 3.0)
    with pytest.raises(ValueError):
        curvature(stationary, 0.0)

    # Invalid inputs
    with pytest.raises(TypeError):
        curvature("not_callable", 0.0)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        curvature(lambda t: (t, t), 0.0)
    with pytest.raises(ValueError):
        curvature(line, 0.0, h=0.0)
    with pytest.raises(TypeError):
        curvature(line, True)
