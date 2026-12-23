# Unit and security tests for analytic geometry conic sections
"""Tests for Math.Geometry.Analytic_Geometry.conic_sections."""

import pytest

from Math.Geometry.Analytic_Geometry.conic_sections import (
    circle_from_center_radius,
    circle_from_general_form,
    circle_from_three_points,
    classify_conic,
    ellipse_point_at_angle,
    ellipse_properties,
    evaluate_parabola,
    hyperbola_properties,
    parabola_from_standard_quadratic,
    parabola_from_vertex_focus,
    parabola_tangent_at_x,
    point_on_hyperbola,
    point_position_relative_to_circle,
    point_position_relative_to_ellipse,
    tangent_line_at_point,
)
from Math.utils.math_utils import NEG_INF, PI, POS_INF


def test_circle_center_radius_and_general_roundtrip():
    """Verify circle properties and round-trip conversion to general form."""
    info = circle_from_center_radius((2, -3), 5)
    assert info["center"] == (2.0, -3.0)
    assert info["radius"] == 5.0
    assert info["diameter"] == 10.0
    assert info["area"] == pytest.approx(25.0 * PI)
    assert info["circumference"] == pytest.approx(10.0 * PI)
    d_coeff, e_coeff, f_coeff = info["general_coefficients"]
    assert (d_coeff, e_coeff, f_coeff) == (-4.0, 6.0, -12.0)

    center, radius = circle_from_general_form(d_coeff, e_coeff, f_coeff)
    assert center == pytest.approx((2.0, -3.0))
    assert radius == pytest.approx(5.0)


def test_circle_general_form_degenerate_raises():
    """General form with non-positive r^2 must raise ValueError."""
    with pytest.raises(ValueError, match="positive radius"):
        circle_from_general_form(0, 0, 0)
    with pytest.raises(ValueError, match="positive radius"):
        circle_from_general_form(0, 0, 4)


def test_circle_three_points_and_collinear():
    """Circumcircle of right triangle and rejection of collinear points."""
    center, radius = circle_from_three_points((0, 0), (4, 0), (0, 3))
    assert center == pytest.approx((2.0, 1.5))
    assert radius == pytest.approx(2.5)

    with pytest.raises(ValueError, match="collinear"):
        circle_from_three_points((0, 0), (1, 1), (2, 2))


def test_circle_point_position_and_tangent():
    """Point classification and tangent line at a point on the circle."""
    assert point_position_relative_to_circle((0, 0), (0, 0), 5) == "inside"
    assert point_position_relative_to_circle((3, 4), (0, 0), 5) == "on"
    assert point_position_relative_to_circle((4, 4), (0, 0), 5) == "outside"

    a_c, b_c, c_c = tangent_line_at_point((3, 4), (0, 0), 5)
    assert (a_c, b_c, c_c) == pytest.approx((3.0, 4.0, -25.0))
    # Verify tangent line passes through (3, 4)
    assert a_c * 3 + b_c * 4 + c_c == pytest.approx(0.0)

    with pytest.raises(ValueError, match="does not lie on the circle"):
        tangent_line_at_point((1, 1), (0, 0), 5)


def test_parabola_vertex_focus_orientations():
    """Vertical and horizontal parabolas from vertex and focus."""
    up = parabola_from_vertex_focus((1, 2), (1, 5))
    assert up["orientation"] == "vertical"
    assert up["opens"] == "up"
    assert up["p"] == 3.0
    assert up["directrix"] == ("y", -1.0)
    assert up["axis_of_symmetry"] == ("x", 1.0)
    assert up["latus_rectum_length"] == 12.0

    down = parabola_from_vertex_focus((1, 2), (1, 0))
    assert down["opens"] == "down"
    assert down["directrix"] == ("y", 4.0)

    right = parabola_from_vertex_focus((0, 1), (2, 1))
    assert right["orientation"] == "horizontal"
    assert right["opens"] == "right"
    assert right["directrix"] == ("x", -2.0)

    left = parabola_from_vertex_focus((0, 1), (-3, 1))
    assert left["opens"] == "left"
    assert left["directrix"] == ("x", 3.0)

    with pytest.raises(ValueError, match="distinct"):
        parabola_from_vertex_focus((1, 1), (1, 1))
    with pytest.raises(ValueError, match="axis-aligned"):
        parabola_from_vertex_focus((0, 0), (1, 1))


def test_parabola_standard_quadratic_eval_and_tangent():
    """Standard quadratic y = ax^2 + bx + c properties, eval, and tangent."""
    info = parabola_from_standard_quadratic(-0.5, 2, 1)
    assert info["vertex"] == pytest.approx((2.0, 3.0))
    assert info["opens"] == "down"
    assert info["p"] == pytest.approx(-0.5)
    assert info["focus"] == pytest.approx((2.0, 2.5))
    assert info["directrix_y"] == pytest.approx(3.5)
    assert info["latus_rectum_length"] == pytest.approx(2.0)

    assert evaluate_parabola(2, -0.5, 2, 1) == pytest.approx(3.0)
    slope, intercept = parabola_tangent_at_x(2, -0.5, 2, 1)
    assert slope == pytest.approx(0.0)
    assert intercept == pytest.approx(3.0)

    slope2, intercept2 = parabola_tangent_at_x(1, 2, -3, 4)
    assert slope2 == pytest.approx(1.0)
    assert intercept2 == pytest.approx(2.0)

    with pytest.raises(ValueError, match="cannot be zero"):
        parabola_from_standard_quadratic(0, 2, 1)
    with pytest.raises(ValueError, match="cannot be zero"):
        evaluate_parabola(1, 0, 2, 1)
    with pytest.raises(ValueError, match="cannot be zero"):
        parabola_tangent_at_x(1, 0, 2, 1)


def test_ellipse_properties_and_orientations():
    """Horizontal, vertical, and circular ellipse properties."""
    horiz = ellipse_properties((1, -2), 5, 3, orientation="horizontal")
    assert horiz["focal_distance"] == pytest.approx(4.0)
    assert horiz["eccentricity"] == pytest.approx(0.8)
    assert horiz["foci"] == ((-3.0, -2.0), (5.0, -2.0))
    assert horiz["vertices"] == ((-4.0, -2.0), (6.0, -2.0))
    assert horiz["co_vertices"] == ((1.0, -5.0), (1.0, 1.0))
    assert horiz["latus_rectum"] == pytest.approx(3.6)
    assert horiz["area"] == pytest.approx(15.0 * PI)

    vert = ellipse_properties((0, 0), 5, 3, orientation="vertical")
    assert vert["foci"] == ((0.0, -4.0), (0.0, 4.0))
    assert vert["vertices"] == ((0.0, -5.0), (0.0, 5.0))

    circle_case = ellipse_properties((0, 0), 4, 4)
    assert circle_case["focal_distance"] == 0.0
    assert circle_case["eccentricity"] == 0.0

    with pytest.raises(ValueError, match="semi_major"):
        ellipse_properties((0, 0), 3, 5)


def test_ellipse_point_position_and_parametric():
    """Point classification and parametric point membership on an ellipse."""
    assert point_position_relative_to_ellipse((0, 0), (0, 0), (5, 3)) == "inside"
    assert point_position_relative_to_ellipse((5, 0), (0, 0), (5, 3)) == "on"
    assert point_position_relative_to_ellipse((6, 0), (0, 0), (5, 3)) == "outside"
    assert (
        point_position_relative_to_ellipse(
            (0, 5), (0, 0), (5, 3), orientation="vertical"
        )
        == "on"
    )

    for angle in (0.0, 0.7, PI / 2.0, 2.3):
        pt = ellipse_point_at_angle((2, -1), 5, 3, angle)
        assert (
            point_position_relative_to_ellipse(pt, (2, -1), (5, 3), tol=1e-6)
            == "on"
        )
        pt_v = ellipse_point_at_angle(
            (2, -1), 5, 3, angle, orientation="vertical"
        )
        assert (
            point_position_relative_to_ellipse(
                pt_v, (2, -1), (5, 3), orientation="vertical", tol=1e-6
            )
            == "on"
        )


def test_hyperbola_properties_membership_and_classifier():
    """Hyperbola properties, point membership, and general conic classifier."""
    horiz = hyperbola_properties((1, 2), 3, 4, orientation="horizontal")
    assert horiz["focal_distance"] == pytest.approx(5.0)
    assert horiz["eccentricity"] == pytest.approx(5.0 / 3.0)
    assert horiz["foci"] == ((-4.0, 2.0), (6.0, 2.0))
    assert horiz["vertices"] == ((-2.0, 2.0), (4.0, 2.0))
    assert horiz["latus_rectum"] == pytest.approx(32.0 / 3.0)
    assert horiz["asymptote_slopes"] == pytest.approx((4.0 / 3.0, -4.0 / 3.0))

    vert = hyperbola_properties((0, 0), 3, 4, orientation="vertical")
    assert vert["foci"] == ((0.0, -5.0), (0.0, 5.0))
    assert vert["vertices"] == ((0.0, -3.0), (0.0, 3.0))
    assert vert["asymptote_slopes"] == pytest.approx((3.0 / 4.0, -3.0 / 4.0))

    assert point_on_hyperbola((4, 2), (1, 2), (3, 4)) is True
    assert point_on_hyperbola((0, 3), (0, 0), (3, 4), orientation="vertical")
    assert point_on_hyperbola((0, 0), (0, 0), (3, 4)) is False

    assert classify_conic(2, 0, 2) == "circle"
    assert classify_conic(2, 0, 5) == "ellipse"
    assert classify_conic(1, 2, 1) == "parabola"
    assert classify_conic(1, 3, 1) == "hyperbola"
    with pytest.raises(ValueError, match="non-zero"):
        classify_conic(0, 0, 0)


def test_conic_sections_security_and_validation():
    """Reject booleans, NaN/inf, overflow bounds, bad shapes, and bad args."""
    nan = float("nan")
    with pytest.raises(TypeError):
        circle_from_center_radius((True, 0), 5)
    with pytest.raises(TypeError):
        circle_from_center_radius((0, 0), False)
    with pytest.raises(ValueError):
        circle_from_center_radius((0, 0), -1)
    with pytest.raises(ValueError):
        circle_from_center_radius((POS_INF, 0), 1)
    with pytest.raises(ValueError):
        circle_from_center_radius((0, NEG_INF), 1)
    with pytest.raises(ValueError):
        circle_from_center_radius((nan, 0), 1)
    with pytest.raises(ValueError):
        circle_from_center_radius((1e200, 0), 1)
    with pytest.raises(ValueError):
        circle_from_center_radius((0,), 1)
    with pytest.raises(ValueError):
        ellipse_properties((0, 0), 5, 3, orientation="diagonal")
    with pytest.raises(ValueError):
        hyperbola_properties((0, 0), 3, 4, orientation="oblique")
    with pytest.raises(ValueError):
        point_position_relative_to_circle((0, 0), (0, 0), 1, tol=-1e-9)
    with pytest.raises(ValueError):
        point_position_relative_to_circle((0, 0), (0, 0), 1, tol=2.0)
