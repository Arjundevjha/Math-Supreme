"""Tests for fourier_transform_signal and control_systems_poles_zeros."""
import pytest

from Math.Applied_Math.Engineering import (
    bode_response,
    dc_gain,
    dft,
    dominant_frequency,
    evaluate_transfer_function,
    find_polynomial_roots,
    frequency_bins,
    idft,
    is_bibo_stable,
    low_pass_filter,
    magnitude_and_phase_spectrum,
    power_spectral_density,
    transfer_function_poles_zeros,
)
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import NEG_INF, PI


def test_dft_idft_roundtrip_power_and_non_power_of_two():
    # Power-of-2 length (delegates to fft/ifft)
    sig_pow2 = [1.0, 2.0, -1.0, 0.5, 3.0, -2.0, 0.0, 1.5]
    rec_pow2 = idft(dft(sig_pow2))
    for orig, rec in zip(sig_pow2, rec_pow2):
        assert rec.real == pytest.approx(orig, abs=1e-7)
        assert rec.imag == pytest.approx(0.0, abs=1e-7)

    # Non-power-of-2 length (direct DFT/IDFT)
    sig_prime = [1.0, -0.5, 2.0, 0.0, -1.5]
    rec_prime = idft(dft(sig_prime))
    for orig, rec in zip(sig_prime, rec_prime):
        assert rec.real == pytest.approx(orig, abs=1e-7)
        assert rec.imag == pytest.approx(0.0, abs=1e-7)


def test_frequency_bins_spectrum_and_dominant_frequency():
    fs = 64.0
    n = 64
    target_hz = 8.0
    sig = [sine(2.0 * PI * target_hz * k / fs) for k in range(n)]

    bins = frequency_bins(n, fs)
    assert len(bins) == n
    assert bins[0] == 0.0
    assert bins[8] == pytest.approx(8.0)
    assert bins[-1] == pytest.approx(-1.0)

    assert dominant_frequency(sig, fs) == pytest.approx(target_hz)
    assert dominant_frequency([3.0, 3.0, 3.0, 3.0], fs) == 0.0

    mags, phases = magnitude_and_phase_spectrum(sig)
    psd = power_spectral_density(sig)
    assert len(mags) == n
    assert len(phases) == n
    assert psd[8] == pytest.approx((mags[8] ** 2) / n, rel=1e-9)


def test_low_pass_filter_removes_high_frequency_tone():
    fs = 32.0
    n = 32
    low_sig = [sine(2.0 * PI * 2.0 * k / fs) for k in range(n)]
    high_sig = [0.5 * sine(2.0 * PI * 10.0 * k / fs) for k in range(n)]
    combined = [a + b for a, b in zip(low_sig, high_sig)]

    filtered = low_pass_filter(combined, fs, cutoff_hz=4.0)
    for expected, actual in zip(low_sig, filtered):
        assert actual == pytest.approx(expected, abs=1e-6)


def test_signal_validation_errors():
    with pytest.raises(ValueError):
        dft([])
    with pytest.raises(ValueError):
        frequency_bins(0, 10.0)
    with pytest.raises(ValueError):
        low_pass_filter([1.0, 2.0], 10.0, -1.0)
    with pytest.raises(TypeError):
        idft([True, 1.0])  # type: ignore[list-item]


def test_find_polynomial_roots_real_complex_and_higher_degree():
    assert find_polynomial_roots([5.0]) == []
    assert find_polynomial_roots([2.0, -6.0]) == [complex(3.0, 0.0)]

    # Complex conjugate roots: s^2 + 2s + 5 = 0 => -1 +- 2j
    roots_c = find_polynomial_roots([1.0, 2.0, 5.0])
    roots_c_sorted = sorted(roots_c, key=lambda z: z.imag, reverse=True)
    assert roots_c_sorted[0].real == pytest.approx(-1.0)
    assert roots_c_sorted[0].imag == pytest.approx(2.0)
    assert roots_c_sorted[1].real == pytest.approx(-1.0)
    assert roots_c_sorted[1].imag == pytest.approx(-2.0)

    # Cubic: (s - 1)(s + 2)(s + 3) = s^3 + 4s^2 + s - 6
    roots_3 = sorted(
        find_polynomial_roots([0.0, 1.0, 4.0, 1.0, -6.0]),
        key=lambda z: z.real,
    )
    assert [round(r.real, 6) for r in roots_3] == [-3.0, -2.0, 1.0]
    assert all(abs(r.imag) < 1e-8 for r in roots_3)

    with pytest.raises(ValueError):
        find_polynomial_roots([0.0, 0.0])


def test_poles_zeros_stability_dc_gain_and_bode():
    # First-order low-pass filter: H(s) = 1 / (s + 1)
    pz = transfer_function_poles_zeros([1.0], [1.0, 1.0])
    assert pz["zeros"] == []
    assert pz["poles"] == [complex(-1.0, 0.0)]
    assert is_bibo_stable([1.0, 1.0]) is True
    assert is_bibo_stable([1.0, 0.0, 1.0]) is False  # +/- j marginal
    assert is_bibo_stable([1.0, -1.0]) is False
    assert dc_gain([2.0], [1.0, 4.0]) == pytest.approx(0.5)

    # At corner frequency w = 1 rad/s: |H(j)| = 1/sqrt(2) ~= -3.0103 dB, -45 deg
    bode = bode_response([1.0], [1.0, 1.0], [1.0])
    assert bode["magnitude"][0] == pytest.approx(1.0 / (2.0 ** 0.5), rel=1e-6)
    assert bode["magnitude_db"][0] == pytest.approx(-3.0102999566, rel=1e-5)
    assert bode["phase_deg"][0] == pytest.approx(-45.0, abs=1e-5)

    # Zero at s=j gives NEG_INF dB
    bode_notch = bode_response([1.0, 0.0, 1.0], [1.0, 2.0, 2.0], [1.0])
    assert bode_notch["magnitude_db"][0] == NEG_INF

    with pytest.raises(ValueError):
        dc_gain([1.0], [1.0, 0.0])
    with pytest.raises(ValueError):
        evaluate_transfer_function([1.0], [1.0, 1.0], -1.0)
    with pytest.raises(ValueError):
        bode_response([1.0], [1.0, 1.0], [0.0])
