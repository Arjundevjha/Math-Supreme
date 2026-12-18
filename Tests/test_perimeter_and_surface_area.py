# Tests for 2D perimeter and 3D surface area calculations
"""Unit and security tests for Perimeter_and_Surface_Area modules."""

import pytest

from Math.Geometry.Euclidean_Geometry.Perimeter_and_Surface_Area import (
    circumference_of_circle,
    perimeter_of_ellipse_ramanujan,
    perimeter_of_polygon,
    perimeter_of_rectangle,
    perimeter_of_regular_polygon,
    perimeter_of_square,
    perimeter_of_triangle,
    surface_area_of_cone,
    surface_area_of_cube,
    surface_area_of_cuboid,
    surface_area_of_cylinder,
    surface_area_of_prism,
    surface_area_of_sphere,
    surface_area_of_square_pyramid,
)
from Math.utils.math_utils import PI


class TestPerimeter2D:
    """Test cases for 2D perimeter functions."""

    def test_perimeter_of_square(self):
        """Test square perimeter for standard and zero side lengths."""
        assert perimeter_of_square(5) == 20.0
        assert perimeter_of_square(0) == 0.0
        assert perimeter_of_square(2.5) == pytest.approx(10.0)

    def test_perimeter_of_rectangle(self):
        """Test rectangle perimeter for integers and floats."""
        assert perimeter_of_rectangle(4, 6) == 20.0
        assert perimeter_of_rectangle(0, 5) == 10.0
        assert perimeter_of_rectangle(1.5, 2.5) == pytest.approx(8.0)

    def test_perimeter_of_triangle(self):
        """Test valid triangles and triangle inequality violations."""
        assert perimeter_of_triangle(3, 4, 5) == 12.0
        assert perimeter_of_triangle(5.5, 5.5, 5.5) == pytest.approx(16.5)

        with pytest.raises(ValueError, match="triangle inequality"):
            perimeter_of_triangle(1, 2, 3)
        with pytest.raises(ValueError, match="triangle inequality"):
            perimeter_of_triangle(1, 2, 10)
        with pytest.raises(ValueError, match="cannot be zero"):
            perimeter_of_triangle(0, 4, 5)

    def test_circumference_of_circle(self):
        """Test circle circumference for unit, zero, and float radii."""
        assert circumference_of_circle(0) == 0.0
        assert circumference_of_circle(1) == pytest.approx(2.0 * PI)
        assert circumference_of_circle(3.5) == pytest.approx(7.0 * PI)

    def test_perimeter_of_regular_polygon(self):
        """Test regular polygon perimeter and side count bounds."""
        assert perimeter_of_regular_polygon(6, 3.5) == pytest.approx(21.0)
        assert perimeter_of_regular_polygon(3, 0) == 0.0

        with pytest.raises(ValueError, match=">= 3"):
            perimeter_of_regular_polygon(2, 5)
        with pytest.raises(ValueError, match="<= 1000000"):
            perimeter_of_regular_polygon(1_000_001, 1)
        with pytest.raises(TypeError, match="integer"):
            perimeter_of_regular_polygon(4.5, 2)  # type: ignore[arg-type]

    def test_perimeter_of_polygon(self):
        """Test arbitrary polygon perimeter and validation."""
        assert perimeter_of_polygon([2, 3, 4, 5]) == 14.0
        assert perimeter_of_polygon((1.5, 2.5, 3.0)) == pytest.approx(7.0)

        with pytest.raises(ValueError, match="at least 3"):
            perimeter_of_polygon([3, 4])
        with pytest.raises(ValueError, match="must be > 0"):
            perimeter_of_polygon([3, 0, 5])
        with pytest.raises(ValueError, match="must be > 0"):
            perimeter_of_polygon([3, -1, 5])
        with pytest.raises(TypeError, match="list or tuple"):
            perimeter_of_polygon("345")  # type: ignore[arg-type]

    def test_perimeter_of_ellipse_ramanujan(self):
        """Test Ramanujan ellipse perimeter against circle and reference."""
        # Circle case (a == b) is exact: 2 * pi * r
        assert perimeter_of_ellipse_ramanujan(5, 5) == pytest.approx(
            10.0 * PI, rel=1e-12
        )
        # Symmetry: P(a, b) == P(b, a)
        p_ab = perimeter_of_ellipse_ramanujan(5, 3)
        p_ba = perimeter_of_ellipse_ramanujan(3, 5)
        assert p_ab == pytest.approx(p_ba, rel=1e-12)
        # Exact complete elliptic integral 4 * 5 * E(sqrt(1 - 9/25)) ~= 25.52699886
        assert p_ab == pytest.approx(25.52699886, rel=1e-5)

        with pytest.raises(ValueError, match="cannot be zero"):
            perimeter_of_ellipse_ramanujan(0, 5)


class TestSurfaceArea3D:
    """Test cases for 3D surface area functions."""

    def test_surface_area_of_cube(self):
        """Test cube surface area."""
        assert surface_area_of_cube(3) == 54.0
        assert surface_area_of_cube(0) == 0.0
        assert surface_area_of_cube(1.5) == pytest.approx(13.5)

    def test_surface_area_of_cuboid(self):
        """Test cuboid surface area."""
        assert surface_area_of_cuboid(2, 3, 4) == 52.0
        assert surface_area_of_cuboid(0, 0, 0) == 0.0
        assert surface_area_of_cuboid(1.5, 2.0, 4.0) == pytest.approx(34.0)

    def test_surface_area_of_sphere(self):
        """Test sphere surface area."""
        assert surface_area_of_sphere(0) == 0.0
        assert surface_area_of_sphere(1) == pytest.approx(4.0 * PI)
        assert surface_area_of_sphere(2.5) == pytest.approx(25.0 * PI)

    def test_surface_area_of_cylinder(self):
        """Test right circular cylinder total surface area."""
        assert surface_area_of_cylinder(0, 5) == 0.0
        assert surface_area_of_cylinder(2, 5) == pytest.approx(28.0 * PI)

    def test_surface_area_of_cone(self):
        """Test right circular cone total surface area (3-4-5 slant)."""
        assert surface_area_of_cone(0, 4) == 0.0
        # r=3, h=4 -> slant=5 -> pi * 3 * (3 + 5) = 24 * pi
        assert surface_area_of_cone(3, 4) == pytest.approx(24.0 * PI)

    def test_surface_area_of_square_pyramid(self):
        """Test right square pyramid total surface area."""
        # base_side=6 -> half=3, height=4 -> slant=5 -> 36 + 2*6*5 = 96
        assert surface_area_of_square_pyramid(6, 4) == pytest.approx(96.0)
        assert surface_area_of_square_pyramid(0, 4) == 0.0

    def test_surface_area_of_prism(self):
        """Test right prism total surface area."""
        assert surface_area_of_prism(12, 16, 10) == 184.0
        assert surface_area_of_prism(0, 0, 10) == 0.0


class TestPerimeterAndSurfaceAreaSecurity:
    """Security, type validation, and overflow bound tests."""

    @pytest.mark.parametrize("bad_bool", [True, False])
    def test_rejects_booleans(self, bad_bool):
        """Booleans must be rejected despite being int subclasses."""
        with pytest.raises(TypeError):
            perimeter_of_square(bad_bool)
        with pytest.raises(TypeError):
            perimeter_of_regular_polygon(bad_bool, 5)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            surface_area_of_cube(bad_bool)
        with pytest.raises(TypeError):
            surface_area_of_sphere(bad_bool)

    @pytest.mark.parametrize(
        "non_finite", [float("inf"), float("-inf"), float("nan")]
    )
    def test_rejects_non_finite(self, non_finite):
        """Infinity and NaN inputs must raise ValueError."""
        with pytest.raises(ValueError, match="finite"):
            circumference_of_circle(non_finite)
        with pytest.raises(ValueError, match="finite"):
            surface_area_of_cone(non_finite, 1)
        with pytest.raises(ValueError, match="finite"):
            perimeter_of_ellipse_ramanujan(non_finite, 2)

    def test_rejects_negative_and_overflow_dimensions(self):
        """Negative lengths and overflow-prone magnitudes must raise."""
        with pytest.raises(ValueError, match=">= 0"):
            perimeter_of_rectangle(-1, 5)
        with pytest.raises(ValueError, match=">= 0"):
            surface_area_of_cuboid(1, -2, 3)
        with pytest.raises(ValueError, match="<= 1e\\+150"):
            surface_area_of_sphere(1e151)
        with pytest.raises(ValueError, match="<= 1e\\+150"):
            perimeter_of_polygon([1, 2, 1e151])
