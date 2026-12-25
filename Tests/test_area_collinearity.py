# Tests for Analytic Geometry area and collinearity module
"""Unit tests for Math.Geometry.Analytic_Geometry.area_collinearity."""

import pytest

from Math.Geometry.Analytic_Geometry.area_collinearity import (
    are_points_collinear_2d,
    are_points_collinear_3d,
    polygon_area_2d,
    triangle_area_2d,
    triangle_area_3d,
)


def test_triangle_area_2d() -> None:
    """Verify 2D triangle area for right, shifted, and degenerate cases."""
    assert triangle_area_2d((0, 0), (4, 0), (0, 3)) == pytest.approx(6.0)
    assert triangle_area_2d((1, 2), (5, 2), (1, 5)) == pytest.approx(6.0)
    assert triangle_area_2d((0, 0), (2, 2), (4, 4)) == pytest.approx(0.0)


def test_polygon_area_2d() -> None:
    """Verify shoelace area for rectangles, pentagons, and orientation."""
    rect = [(0, 0), (4, 0), (4, 3), (0, 3)]
    assert polygon_area_2d(rect) == pytest.approx(12.0)
    assert polygon_area_2d(list(reversed(rect))) == pytest.approx(12.0)
    # Unit square with a triangular roof (height 1) -> 1 + 0.5 = 1.5
    house = [(0, 0), (1, 0), (1, 1), (0.5, 2), (0, 1)]
    assert polygon_area_2d(house) == pytest.approx(1.5)


def test_are_points_collinear_2d() -> None:
    """Verify 2D collinearity with duplicates, vertical lines, and non-collinear."""
    assert are_points_collinear_2d([(0, 0), (1, 2), (2, 4), (-1, -2)]) is True
    assert are_points_collinear_2d([(3, 0), (3, 5), (3, -2)]) is True
    assert are_points_collinear_2d([(1, 1), (1, 1), (2, 2)]) is True
    assert are_points_collinear_2d([(1, 1), (1, 1), (1, 1)]) is True
    assert are_points_collinear_2d([(0, 0), (1, 0), (0, 1)]) is False
    # Duplicate first two points should still detect non-collinear later points
    assert are_points_collinear_2d([(0, 0), (0, 0), (1, 0), (0, 1)]) is False


def test_triangle_area_3d() -> None:
    """Verify 3D triangle area in coordinate planes and tilted planes."""
    assert triangle_area_3d((0, 0, 0), (3, 0, 0), (0, 4, 0)) == pytest.approx(
        6.0
    )
    assert triangle_area_3d((1, 0, 0), (0, 1, 0), (0, 0, 1)) == pytest.approx(
        (3**0.5) / 2.0
    )
    assert triangle_area_3d((0, 0, 0), (1, 1, 1), (2, 2, 2)) == pytest.approx(
        0.0
    )


def test_are_points_collinear_3d() -> None:
    """Verify 3D collinearity including coincident and non-collinear points."""
    assert are_points_collinear_3d([(0, 0, 0), (1, 2, 3), (2, 4, 6)]) is True
    assert are_points_collinear_3d([(1, 1, 1), (1, 1, 1), (1, 1, 1)]) is True
    assert (
        are_points_collinear_3d([(0, 0, 0), (0, 0, 0), (1, 0, 0), (0, 0, 1)])
        is False
    )
    assert are_points_collinear_3d([(0, 0, 0), (1, 0, 0), (0, 1, 0)]) is False


def test_area_collinearity_validation() -> None:
    """Verify strict validation of point shapes, types, bounds, and counts."""
    with pytest.raises(ValueError):
        triangle_area_2d((0, 0, 0), (1, 0), (0, 1))
    with pytest.raises(TypeError):
        triangle_area_2d((True, 0), (1, 0), (0, 1))
    with pytest.raises(ValueError):
        triangle_area_2d((float("inf"), 0), (1, 0), (0, 1))
    with pytest.raises(ValueError):
        triangle_area_2d((1e101, 0), (1, 0), (0, 1))
    with pytest.raises(ValueError):
        polygon_area_2d([(0, 0), (1, 1)])
    with pytest.raises(TypeError):
        polygon_area_2d("not a sequence")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        are_points_collinear_2d([(0, 0), (1, 1)])
    with pytest.raises(ValueError):
        are_points_collinear_2d([(0, 0), (1, 1), (2, 2)], tol=-1e-9)
    with pytest.raises(ValueError):
        triangle_area_3d((0, 0), (1, 0, 0), (0, 1, 0))
    with pytest.raises(ValueError):
        are_points_collinear_3d([(0, 0, 0), (1, 1, 1)])
