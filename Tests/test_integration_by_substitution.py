# Tests for Calculus integration by u-substitution module
"""Unit tests for Math.Calculus.Integration.integration_by_substitution."""

import pytest

from Math.Calculus.Integration.integration_by_substitution import (
    linear_substitution_integral,
    power_substitution_integral,
    substitute_definite_integral,
    verify_substitution,
)


def test_substitute_definite_integral() -> None:
    """Verify u-substitution on polynomial compositions."""
    # int_0^1 (x^2 + 1)^2 * 2x dx = [u^3/3]_1^2 = 7/3
    result = substitute_definite_integral(
        lambda u: u * u, lambda x: x * x + 1, (0, 1), n=100
    )
    assert result == pytest.approx(7.0 / 3.0, rel=1e-9)

    # Reversed bounds negate the integral
    reversed_res = substitute_definite_integral(
        lambda u: u * u, lambda x: x * x + 1, (1, 0), n=100
    )
    assert reversed_res == pytest.approx(-7.0 / 3.0, rel=1e-9)

    # Equal u(a) == u(b) yields 0
    symmetric = substitute_definite_integral(
        lambda u: u * u, lambda x: x * x, (-2, 2), n=100
    )
    assert symmetric == pytest.approx(0.0)


def test_linear_substitution_integral() -> None:
    """Verify linear u = mx + c substitution for positive and negative slope."""
    # int_0^1 (2x + 1)^2 dx = [(2x+1)^3 / 6]_0^1 = 26/6 = 13/3
    assert linear_substitution_integral(
        lambda u: u * u, (2, 1), (0, 1), n=100
    ) == pytest.approx(13.0 / 3.0, rel=1e-9)

    # Negative slope: int_0^2 (3 - x)^2 dx = [-(3-x)^3 / 3]_0^2 = 26/3
    assert linear_substitution_integral(
        lambda u: u * u, (-1, 3), (0, 2), n=100
    ) == pytest.approx(26.0 / 3.0, rel=1e-9)

    with pytest.raises(ValueError):
        linear_substitution_integral(lambda u: u, (0, 1), (0, 1))
    with pytest.raises(ValueError):
        linear_substitution_integral(
            lambda u: u, (2, 1), (0,)  # type: ignore[arg-type]
        )
    with pytest.raises(ValueError):
        linear_substitution_integral(
            lambda u: u, (2,), (0, 1)  # type: ignore[arg-type]
        )


def test_power_substitution_integral() -> None:
    """Verify closed-form power rule and k = -1 logarithmic case."""
    assert power_substitution_integral(
        lambda x: x * x + 1, 2, 0, 1
    ) == pytest.approx(7.0 / 3.0, rel=1e-12)

    # k = -1: int_0^1 2x / (x^2 + 1) dx = ln(2)
    assert power_substitution_integral(
        lambda x: x * x + 1, -1, 0, 1
    ) == pytest.approx(0.6931471805599453, rel=1e-12)

    # Negative u(x) with same sign for k = -1: ln(|-4|/|-2|) = ln(2)
    assert power_substitution_integral(
        lambda x: -(x + 2), -1, 0, 2
    ) == pytest.approx(0.6931471805599453, rel=1e-12)

    # Fractional power: int_0^3 sqrt(x + 1) dx = [2/3 u^(3/2)]_1^4 = 14/3
    assert power_substitution_integral(
        lambda x: x + 1, 0.5, 0, 3
    ) == pytest.approx(14.0 / 3.0, rel=1e-12)

    # Equal u values give 0
    assert power_substitution_integral(lambda x: x * x, 3, -1, 1) == 0.0


def test_power_substitution_singularities() -> None:
    """Verify singularity and domain guards for power_substitution_integral."""
    with pytest.raises(ValueError):
        power_substitution_integral(lambda x: x, -1, -1, 1)
    with pytest.raises(ValueError):
        power_substitution_integral(lambda x: x, -2, 0, 2)
    with pytest.raises(ValueError):
        power_substitution_integral(lambda x: x, 0.5, -1, 1)


def test_verify_substitution() -> None:
    """Verify agreement check between direct and substituted integrals."""
    ok, direct_val, sub_val = verify_substitution(
        lambda u: u**3,
        lambda x: 2 * x + 1,
        lambda _: 2.0,
        (0, 1),
    )
    assert ok is True
    assert direct_val == pytest.approx(20.0, rel=1e-9)
    assert sub_val == pytest.approx(20.0, rel=1e-9)

    bad_ok, _, _ = verify_substitution(
        lambda u: u * u,
        lambda x: x * x + 1,
        lambda x: x,
        (0, 1),
    )
    assert bad_ok is False


def test_substitution_validation() -> None:
    """Verify type and bound validation across substitution helpers."""
    with pytest.raises(TypeError):
        substitute_definite_integral(
            "bad", lambda x: x, (0, 1)  # type: ignore[arg-type]
        )
    with pytest.raises(TypeError):
        substitute_definite_integral(
            lambda u: u, "bad", (0, 1)  # type: ignore[arg-type]
        )
    with pytest.raises(TypeError):
        substitute_definite_integral(lambda u: u, lambda x: x, (True, 1))
    with pytest.raises(ValueError):
        substitute_definite_integral(
            lambda u: u, lambda x: x, (0, float("inf"))
        )
    with pytest.raises(ValueError):
        substitute_definite_integral(
            lambda u: u, lambda x: x, (0,)  # type: ignore[arg-type]
        )
    with pytest.raises(ValueError):
        verify_substitution(
            lambda u: u, lambda x: x, lambda _: 1, (0, 1), tol=-1e-3
        )
