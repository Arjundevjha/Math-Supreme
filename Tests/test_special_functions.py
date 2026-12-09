"""Unit tests for Gamma, Beta, Erf, and Lambert W special functions."""
import pytest

from Math.Numerical_Methods.Special_Functions import (
    beta_function,
    erf,
    erfc,
    erfinv,
    gamma_function,
    lambert_w,
    lambert_w0,
    lambert_wm1,
    log_beta,
    log_gamma,
    regularized_incomplete_beta,
    regularized_lower_gamma,
    regularized_upper_gamma,
)
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import PI, POS_INF


def test_gamma_and_log_gamma():
    """Verify Gamma factorials, half-integers, reflection, and incomplete."""
    assert gamma_function(1) == 1.0
    assert gamma_function(5) == 24.0
    assert gamma_function(0.5) == pytest.approx(PI ** 0.5, rel=1e-12)
    assert gamma_function(-0.5) == pytest.approx(
        -2.0 * (PI ** 0.5), rel=1e-12
    )
    assert log_gamma(1) == 0.0
    assert log_gamma(2) == 0.0
    assert exp_real(log_gamma(6.5)) == pytest.approx(
        gamma_function(6.5), rel=1e-12
    )

    assert regularized_lower_gamma(2.5, 0.0) == 0.0
    assert regularized_upper_gamma(2.5, 0.0) == 1.0
    for a_val, x_val in ((0.5, 1.0), (2.5, 1.2), (3.0, 10.0), (12.0, 25.0)):
        low = regularized_lower_gamma(a_val, x_val)
        upp = regularized_upper_gamma(a_val, x_val)
        assert low + upp == pytest.approx(1.0, abs=1e-12)


def test_beta_and_incomplete_beta():
    """Verify Euler Beta symmetry, log_beta, and regularized I_x(a, b)."""
    assert beta_function(2, 3) == pytest.approx(1.0 / 12.0, rel=1e-12)
    assert beta_function(3, 2) == pytest.approx(beta_function(2, 3))
    assert exp_real(log_beta(4, 5)) == pytest.approx(
        beta_function(4, 5), rel=1e-12
    )

    assert regularized_incomplete_beta(0.0, 2.0, 3.0) == 0.0
    assert regularized_incomplete_beta(1.0, 2.0, 3.0) == 1.0
    assert regularized_incomplete_beta(0.5, 3.5, 3.5) == pytest.approx(
        0.5, abs=1e-12
    )
    # Exact identity I_x(1, b) = 1 - (1 - x)^b
    for x_val in (0.2, 0.75):
        assert regularized_incomplete_beta(x_val, 1.0, 4.0) == pytest.approx(
            1.0 - (1.0 - x_val) ** 4.0, rel=1e-12
        )


def test_erf_erfc_and_erfinv():
    """Verify erf/erfc complementarity and erfinv round-trip."""
    assert erf(0.0) == 0.0
    assert erfc(0.0) == 1.0
    assert erfinv(0.0) == 0.0

    for x_val in (-2.5, -0.75, 0.35, 1.5, 3.0):
        assert erf(x_val) + erfc(x_val) == pytest.approx(1.0, abs=1e-12)
        assert erfinv(erf(x_val)) == pytest.approx(x_val, rel=1e-10)

    assert erf(1.0) == pytest.approx(0.8427007929497149, rel=1e-11)


def test_lambert_w_branches():
    """Verify W_0 and W_{-1} identities w * e^w == x."""
    e_val = exp_real(1.0)
    neg_inv_e = -exp_real(-1.0)

    assert lambert_w0(0.0) == 0.0
    assert lambert_w0(e_val) == pytest.approx(1.0, rel=1e-12)
    assert lambert_w0(neg_inv_e) == pytest.approx(-1.0, rel=1e-12)
    assert lambert_wm1(neg_inv_e) == pytest.approx(-1.0, rel=1e-12)

    for x_val in (-0.3, -0.1, 0.5, 5.0, 100.0):
        w0 = lambert_w(x_val, branch=0)
        assert w0 >= -1.0
        assert w0 * exp_real(w0) == pytest.approx(x_val, rel=1e-11)

    for x_val in (-0.35, -0.2, -0.01):
        wm1 = lambert_w(x_val, branch=-1)
        assert wm1 <= -1.0
        assert wm1 * exp_real(wm1) == pytest.approx(x_val, rel=1e-11)


def test_special_functions_validation():
    """Verify domain, pole, type, and finiteness guards."""
    with pytest.raises(ValueError):
        gamma_function(0)
    with pytest.raises(ValueError):
        gamma_function(-3)
    with pytest.raises(ValueError):
        gamma_function(172.0)
    with pytest.raises(ValueError):
        log_gamma(0.0)
    with pytest.raises(TypeError):
        gamma_function(True)
    with pytest.raises(ValueError):
        gamma_function(POS_INF)

    with pytest.raises(ValueError):
        beta_function(0.0, 2.0)
    with pytest.raises(ValueError):
        regularized_incomplete_beta(1.5, 2.0, 2.0)

    with pytest.raises(ValueError):
        erfinv(1.0)
    with pytest.raises(ValueError):
        erfinv(-1.0)

    with pytest.raises(ValueError):
        lambert_w0(-0.5)
    with pytest.raises(ValueError):
        lambert_wm1(0.0)
    with pytest.raises(ValueError):
        lambert_w(1.0, branch=1)
