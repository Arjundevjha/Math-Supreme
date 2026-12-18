# Tests for analytic geometry transformations (translate, reflect, rotate)
"""Unit and security tests for Analytic_Geometry/transformations."""

import pytest

from Math.Geometry.Analytic_Geometry.transformations import (
    reflect_across_line,
    reflect_across_origin,
    reflect_across_x_axis,
    reflect_across_y_axis,
    reflect_points_across_line,
    rotate_point_2d,
    rotate_points_2d,
    rotation_matrix_2d,
    translate_point_2d,
    translate_point_3d,
    translate_points_2d,
)
from Math.utils.math_utils import PI


class TestTranslations:
    """Tests for 2D and 3D point translations."""

    def test_translate_point_2d(self):
        """Test 2D single-point translation."""
        assert translate_point_2d(1, 2, 3, -1) == (4.0, 1.0)
        assert translate_point_2d(-2.5, 0.5, 2.5, -0.5) == (0.0, 0.0)

    def test_translate_point_3d(self):
        """Test 3D single-point translation."""
        assert translate_point_3d(1, 2, 3, -1, 4, 2) == (0.0, 6.0, 5.0)
        assert translate_point_3d(0, 0, 0, 1.5, -2.5, 3.0) == (1.5, -2.5, 3.0)

    def test_translate_points_2d(self):
        """Test batch 2D point translation."""
        assert translate_points_2d([(0, 0), (2, 3)], 1, -2) == [
            (1.0, -2.0),
            (3.0, 1.0),
        ]
        assert translate_points_2d([], 5, 5) == []


class TestReflections:
    """Tests for 2D reflections across axes, origin, and lines."""

    def test_axis_and_origin_reflections(self):
        """Test x-axis, y-axis, and origin reflections including zero."""
        assert reflect_across_x_axis(3, 4) == (3.0, -4.0)
        assert reflect_across_x_axis(3, 0) == (3.0, 0.0)
        assert reflect_across_y_axis(3, 4) == (-3.0, 4.0)
        assert reflect_across_y_axis(0, 4) == (0.0, 4.0)
        assert reflect_across_origin(3, -4) == (-3.0, 4.0)
        assert reflect_across_origin(0, 0) == (0.0, 0.0)

    def test_reflect_across_line(self):
        """Test reflection across y = x, vertical, horizontal, and general."""
        # Reflect (2, 0) across y = x (x - y = 0) -> (0, 2)
        rx, ry = reflect_across_line(2, 0, 1, -1, 0)
        assert rx == pytest.approx(0.0, abs=1e-12)
        assert ry == pytest.approx(2.0, abs=1e-12)

        # Reflect (1, 1) across x = 3 (1*x + 0*y - 3 = 0) -> (5, 1)
        rx, ry = reflect_across_line(1, 1, 1, 0, -3)
        assert rx == pytest.approx(5.0, abs=1e-12)
        assert ry == pytest.approx(1.0, abs=1e-12)

        # Involution property: reflecting twice returns original point
        x1, y1 = reflect_across_line(2.5, -1.5, 3, 4, -5)
        x2, y2 = reflect_across_line(x1, y1, 3, 4, -5)
        assert x2 == pytest.approx(2.5, abs=1e-12)
        assert y2 == pytest.approx(-1.5, abs=1e-12)

        with pytest.raises(ValueError, match="cannot both be zero"):
            reflect_across_line(1, 2, 0, 0, 1)

    def test_reflect_points_across_line(self):
        """Test batch reflection across a line."""
        reflected = reflect_points_across_line([(2, 0), (0, 3)], 1, -1, 0)
        assert reflected[0][0] == pytest.approx(0.0, abs=1e-12)
        assert reflected[0][1] == pytest.approx(2.0, abs=1e-12)
        assert reflected[1][0] == pytest.approx(3.0, abs=1e-12)
        assert reflected[1][1] == pytest.approx(0.0, abs=1e-12)

        with pytest.raises(ValueError, match="cannot both be zero"):
            reflect_points_across_line([(1, 1)], 0, 0, 0)


class TestRotations:
    """Tests for 2D rotations and rotation matrices."""

    def test_rotation_matrix_2d(self):
        """Test 2x2 rotation matrix for 90 degrees and pi radians."""
        mat90 = rotation_matrix_2d(90, degrees=True)
        assert mat90[0][0] == pytest.approx(0.0, abs=1e-12)
        assert mat90[0][1] == pytest.approx(-1.0, abs=1e-12)
        assert mat90[1][0] == pytest.approx(1.0, abs=1e-12)
        assert mat90[1][1] == pytest.approx(0.0, abs=1e-12)

        mat_pi = rotation_matrix_2d(PI)
        assert mat_pi[0][0] == pytest.approx(-1.0, abs=1e-12)
        assert mat_pi[1][1] == pytest.approx(-1.0, abs=1e-12)

    def test_rotate_point_2d(self):
        """Test single-point rotation about origin and custom pivot."""
        rx, ry = rotate_point_2d(1, 0, PI / 2)
        assert rx == pytest.approx(0.0, abs=1e-12)
        assert ry == pytest.approx(1.0, abs=1e-12)

        # Rotate (2, 1) by 90 degrees about (1, 1) -> (1, 2)
        rx, ry = rotate_point_2d(2, 1, 90, origin=(1, 1), degrees=True)
        assert rx == pytest.approx(1.0, abs=1e-12)
        assert ry == pytest.approx(2.0, abs=1e-12)

    def test_rotate_points_2d(self):
        """Test batch point rotation preserving distances and orientation."""
        pts = rotate_points_2d([(1, 0), (0, 1), (-1, 0)], 90, degrees=True)
        expected = [(0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)]
        for (ax, ay), (ex, ey) in zip(pts, expected):
            assert ax == pytest.approx(ex, abs=1e-12)
            assert ay == pytest.approx(ey, abs=1e-12)


class TestTransformationsSecurity:
    """Security, type validation, and DoS bound tests."""

    @pytest.mark.parametrize("bad_bool", [True, False])
    def test_rejects_booleans(self, bad_bool):
        """Booleans must be rejected for coordinate and angle parameters."""
        with pytest.raises(TypeError):
            translate_point_2d(bad_bool, 1, 0, 0)
        with pytest.raises(TypeError):
            reflect_across_x_axis(bad_bool, 1)
        with pytest.raises(TypeError):
            rotate_point_2d(1, 0, bad_bool)

    @pytest.mark.parametrize(
        "non_finite", [float("inf"), float("-inf"), float("nan")]
    )
    def test_rejects_non_finite(self, non_finite):
        """Infinity and NaN must raise ValueError."""
        with pytest.raises(ValueError, match="finite"):
            translate_point_2d(non_finite, 0, 1, 1)
        with pytest.raises(ValueError, match="finite"):
            reflect_across_line(1, 2, non_finite, 1, 0)
        with pytest.raises(ValueError, match="finite"):
            rotate_point_2d(1, 2, non_finite)

    def test_rejects_invalid_containers_and_overflow(self):
        """Malformed batches, bad origins, and overflow coords must raise."""
        with pytest.raises(TypeError, match="list or tuple"):
            translate_points_2d("not-a-list", 1, 1)  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="2-element"):
            translate_points_2d([(1, 2, 3)], 1, 1)  # type: ignore[list-item]
        with pytest.raises(ValueError, match="2-element"):
            rotate_point_2d(1, 2, 0.5, origin=(1,))  # type: ignore[arg-type]
        with pytest.raises(TypeError, match="boolean"):
            rotate_point_2d(1, 2, 90, degrees="yes")  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="<= 1e\\+150"):
            reflect_across_y_axis(1e151, 0)
