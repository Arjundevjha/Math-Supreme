# Tests for numerical and exact polynomial implicit differentiation
"""Unit and security tests for implicit_differentiation.py."""

import pytest

from Math.Calculus.Differentiation.implicit_differentiation import (
    implicit_derivative,
    implicit_second_derivative,
    implicit_tangent_line,
    polynomial_implicit_derivative,
    polynomial_implicit_partials,
)


class TestNumericalImplicitDifferentiation:
    """Tests for numerical implicit_derivative, second derivative, tangent."""

    def test_circle_first_and_second_derivative(self):
        """For x^2 + y^2 = 25 at (3, 4): dy/dx = -3/4, d2y/dx2 = -25/64."""
        circle = lambda x, y: x * x + y * y - 25.0
        assert implicit_derivative(circle, 3, 4) == pytest.approx(
            -0.75, rel=1e-9
        )
        assert implicit_second_derivative(circle, 3, 4) == pytest.approx(
            -25.0 / 64.0, rel=1e-6
        )

    def test_folium_of_descartes(self):
        """For x^3 + y^3 - 6xy = 0 at (3, 3): dy/dx = -1."""
        folium = lambda x, y: x * x * x + y * y * y - 6.0 * x * y
        assert implicit_derivative(folium, 3, 3) == pytest.approx(
            -1.0, rel=1e-8
        )

    def test_hyperbola_xy_equals_constant(self):
        """For xy - 12 = 0 at (3, 4): dy/dx = -4/3, d2y/dx2 = 8/9."""
        hyperbola = lambda x, y: x * y - 12.0
        assert implicit_derivative(hyperbola, 3, 4) == pytest.approx(
            -4.0 / 3.0, rel=1e-9
        )
        assert implicit_second_derivative(hyperbola, 3, 4) == pytest.approx(
            8.0 / 9.0, rel=1e-6
        )

    def test_implicit_tangent_line(self):
        """Tangent to x^2 + y^2 = 25 at (3, 4) is y = -0.75x + 6.25."""
        circle = lambda x, y: x * x + y * y - 25.0
        slope, intercept = implicit_tangent_line(circle, 3, 4)
        assert slope == pytest.approx(-0.75, rel=1e-9)
        assert intercept == pytest.approx(6.25, rel=1e-9)

    def test_vertical_tangent_raises(self):
        """At (5, 0) on x^2 + y^2 = 25, F_y = 0 -> vertical tangent error."""
        circle = lambda x, y: x * x + y * y - 25.0
        with pytest.raises(ValueError, match="vertical tangent"):
            implicit_derivative(circle, 5, 0)
        with pytest.raises(ValueError, match="vertical tangent"):
            implicit_second_derivative(circle, 5, 0)


class TestPolynomialImplicitDifferentiation:
    """Tests for exact bivariate polynomial implicit differentiation."""

    def test_polynomial_implicit_partials(self):
        """Verify symbolic F_x and F_y for x^3 + y^3 - 6xy = 0."""
        folium = {(3, 0): 1, (0, 3): 1, (1, 1): -6, (0, 0): 0}
        fx, fy = polynomial_implicit_partials(folium)
        assert fx == {(2, 0): 3.0, (0, 1): -6.0}
        assert fy == {(0, 2): 3.0, (1, 0): -6.0}

    def test_polynomial_implicit_derivative_exact(self):
        """Exact derivative on circle and Folium of Descartes."""
        circle = {(2, 0): 1, (0, 2): 1, (0, 0): -25}
        assert polynomial_implicit_derivative(circle, 3, 4) == -0.75

        folium = {(3, 0): 1, (0, 3): 1, (1, 1): -6}
        assert polynomial_implicit_derivative(folium, 3, 3) == -1.0

        with pytest.raises(ValueError, match="vertical tangent"):
            polynomial_implicit_derivative(circle, 5, 0)


class TestImplicitDifferentiationSecurity:
    """Security, type validation, and DoS bound tests."""

    def test_rejects_non_callable_and_bad_return(self):
        """Non-callable func and non-finite return values must raise."""
        with pytest.raises(TypeError, match="callable"):
            implicit_derivative("not_a_func", 1, 2)  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="finite"):
            implicit_derivative(lambda x, y: float("nan"), 1, 2)

    @pytest.mark.parametrize("bad_bool", [True, False])
    def test_rejects_booleans(self, bad_bool):
        """Booleans must be rejected for coordinates and step size."""
        f = lambda x, y: x + y
        with pytest.raises(TypeError):
            implicit_derivative(f, bad_bool, 1)
        with pytest.raises(TypeError):
            implicit_derivative(f, 1, 1, step=bad_bool)
        with pytest.raises(TypeError):
            polynomial_implicit_partials({(bad_bool, 1): 1})

    def test_rejects_invalid_step_and_poly_bounds(self):
        """Non-positive step, invalid exponents, and oversized terms raise."""
        f = lambda x, y: x + y
        with pytest.raises(ValueError):
            implicit_derivative(f, 1, 2, step=0)
        with pytest.raises(ValueError):
            implicit_derivative(f, 1, 2, step=-1e-4)
        with pytest.raises(TypeError, match="mapping"):
            polynomial_implicit_partials([(1, 1)])  # type: ignore[arg-type]
        with pytest.raises(ValueError, match=">= 0"):
            polynomial_implicit_partials({(-1, 2): 3})
        with pytest.raises(ValueError, match="<= 1000"):
            polynomial_implicit_partials({(1001, 0): 1})
