# Tests for Cauchy-Riemann equations, complex derivative, and harmonicity
"""Unit and security tests for Math.Complex_Analysis.Calculus_of_Residues."""

import pytest

from Math.Complex_Analysis import (
    cauchy_riemann_residuals,
    check_complex_analyticity,
    complex_derivative,
    is_harmonic,
    satisfies_cauchy_riemann,
)


class TestCauchyRiemann:
    """Functional tests for Cauchy-Riemann checks and complex derivatives."""

    def test_holomorphic_polynomial_uv(self):
        """f(z) = z^2 = (x^2 - y^2) + i(2xy) satisfies Cauchy-Riemann."""
        u = lambda x, y: x * x - y * y
        v = lambda x, y: 2.0 * x * y
        r1, r2 = cauchy_riemann_residuals(u, v, 2.5, -1.5)
        assert r1 == pytest.approx(0.0, abs=1e-8)
        assert r2 == pytest.approx(0.0, abs=1e-8)
        assert satisfies_cauchy_riemann(u, v, 2.5, -1.5) is True

    def test_non_holomorphic_conjugate_and_modulus_sq(self):
        """f(z) = z_bar and f(z) = |z|^2 (at z != 0) fail Cauchy-Riemann."""
        assert (
            satisfies_cauchy_riemann(
                lambda x, y: x, lambda x, y: -y, 1.0, 2.0
            )
            is False
        )
        assert check_complex_analyticity(lambda z: z.conjugate(), 1 + 2j) is False
        # |z|^2 is complex differentiable ONLY at z = 0
        assert check_complex_analyticity(lambda z: abs(z) ** 2, 1 + 1j) is False
        assert check_complex_analyticity(lambda z: abs(z) ** 2, 0 + 0j) is True

    def test_holomorphic_rational_and_derivative(self):
        """f(z) = 1/z is holomorphic away from 0 with f'(z) = -1/z^2."""
        f = lambda z: 1.0 / z
        z0 = 2.0 + 1.0j
        assert check_complex_analyticity(f, z0) is True
        expected = -1.0 / (z0 * z0)
        deriv = complex_derivative(f, z0)
        assert deriv.real == pytest.approx(expected.real, rel=1e-7)
        assert deriv.imag == pytest.approx(expected.imag, rel=1e-7)

    def test_complex_derivative_rejects_non_holomorphic(self):
        """complex_derivative must raise ValueError for non-holomorphic f."""
        with pytest.raises(ValueError, match="Cauchy-Riemann"):
            complex_derivative(lambda z: z.conjugate(), 1 + 2j)

    def test_is_harmonic(self):
        """Harmonic functions pass; non-harmonic functions fail."""
        assert is_harmonic(lambda x, y: x * x - y * y, 1.5, -2.0) is True
        assert is_harmonic(lambda x, y: x * x * x - 3.0 * x * y * y, 1, 2) is True
        assert is_harmonic(lambda x, y: x * x + y * y, 1.5, -2.0) is False


class TestCauchyRiemannSecurity:
    """Security, type validation, and overflow/NaN tests."""

    def test_rejects_non_callables_and_bad_outputs(self):
        """Non-callable inputs and NaN/Inf outputs must raise."""
        with pytest.raises(TypeError, match="callable"):
            check_complex_analyticity("bad", 1 + 1j)  # type: ignore[arg-type]
        with pytest.raises(TypeError, match="callable"):
            is_harmonic(123, 0, 0)  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="finite"):
            check_complex_analyticity(lambda z: complex(float("nan"), 0), 1j)

    @pytest.mark.parametrize("bad_bool", [True, False])
    def test_rejects_booleans(self, bad_bool):
        """Booleans must raise TypeError for points, step, and tol."""
        with pytest.raises(TypeError):
            check_complex_analyticity(lambda z: z, bad_bool)
        with pytest.raises(TypeError):
            cauchy_riemann_residuals(
                lambda x, y: x, lambda x, y: y, bad_bool, 1
            )
        with pytest.raises(TypeError):
            is_harmonic(lambda x, y: x, 1, 1, step=bad_bool)

    def test_rejects_non_finite_and_invalid_step(self):
        """Non-finite coordinates, oversized coords, and bad step must raise."""
        with pytest.raises(ValueError, match="finite"):
            check_complex_analyticity(lambda z: z, complex(float("inf"), 1))
        with pytest.raises(ValueError, match="<= 1e\\+100"):
            check_complex_analyticity(lambda z: z, complex(1e101, 0))
        with pytest.raises(ValueError):
            complex_derivative(lambda z: z, 1 + 1j, step=0)
        with pytest.raises(ValueError):
            is_harmonic(lambda x, y: x, 1, 1, tol=-0.1)
