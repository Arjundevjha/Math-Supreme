# Security, overflow, and package export tests for Euclidean Volume modules
"""Security and export tests for Math.Geometry.Euclidean_Geometry.Volume."""

import pytest

from Math.Geometry.Euclidean_Geometry.Volume import (
    volume_of_cone,
    volume_of_cuboid,
    volume_of_cylinder,
    volume_of_prism,
    volume_of_sphere,
)


class TestVolumePackageExports:
    """Verify package-level re-exports work cleanly."""

    def test_package_exports_basic(self):
        """All 5 volume functions are importable from Volume package root."""
        assert volume_of_cuboid(2, 3, 4) == 24
        assert volume_of_prism(10, 5) == 50
        assert volume_of_sphere(0) == 0.0
        assert volume_of_cone(0, 5) == 0.0
        assert volume_of_cylinder(0, 5) == 0.0


class TestVolumeSecurity:
    """Boolean, non-numeric, NaN/Inf, and float-overflow validation tests."""

    @pytest.mark.parametrize("bad_bool", [True, False])
    def test_rejects_booleans(self, bad_bool):
        """Booleans must raise TypeError despite being int subclasses."""
        with pytest.raises(TypeError):
            volume_of_cone(bad_bool, 5)
        with pytest.raises(TypeError):
            volume_of_cone(5, bad_bool)
        with pytest.raises(TypeError):
            volume_of_cuboid(bad_bool, 2, 3)
        with pytest.raises(TypeError):
            volume_of_cylinder(bad_bool, 3)
        with pytest.raises(TypeError):
            volume_of_prism(bad_bool, 4)
        with pytest.raises(TypeError):
            volume_of_sphere(bad_bool)

    @pytest.mark.parametrize("bad_type", ["5", None, [1], {}])
    def test_rejects_non_numeric(self, bad_type):
        """Non-numeric inputs must raise TypeError."""
        with pytest.raises(TypeError):
            volume_of_sphere(bad_type)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            volume_of_cone(bad_type, 2)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            volume_of_cuboid(1, bad_type, 3)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            volume_of_cylinder(1, bad_type)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            volume_of_prism(1, bad_type)  # type: ignore[arg-type]

    @pytest.mark.parametrize(
        "non_finite", [float("inf"), float("-inf"), float("nan")]
    )
    def test_rejects_non_finite(self, non_finite):
        """Infinity and NaN must raise ValueError."""
        with pytest.raises(ValueError, match="finite"):
            volume_of_cone(non_finite, 1)
        with pytest.raises(ValueError, match="finite"):
            volume_of_cuboid(1, non_finite, 1)
        with pytest.raises(ValueError, match="finite"):
            volume_of_cylinder(non_finite, 1)
        with pytest.raises(ValueError, match="finite"):
            volume_of_prism(non_finite, 1)
        with pytest.raises(ValueError, match="finite"):
            volume_of_sphere(non_finite)

    def test_rejects_overflow_bounds(self):
        """Oversized dimensions that would overflow IEEE 754 float must raise."""
        with pytest.raises(ValueError, match="<= 1e\\+100"):
            volume_of_sphere(1e101)
        with pytest.raises(ValueError, match="<= 1e\\+100"):
            volume_of_cone(1e101, 2)
        with pytest.raises(ValueError, match="<= 1e\\+100"):
            volume_of_cylinder(1e101, 2)
        with pytest.raises(ValueError, match="<= 1e\\+100"):
            volume_of_cuboid(1e101, 2, 3)
        with pytest.raises(ValueError, match="<= 1e\\+150"):
            volume_of_prism(1e151, 2)
