# Signal Fourier analysis and frequency-domain filtering
"""Signal Fourier transform, spectral analysis, and frequency filtering."""
from typing import List, Sequence, Tuple, Union

from Math.Algebra.Complex_Numbers.polar_form import to_polar
from Math.Applied_Math.Computer_Science.fast_fourier_transform_fft import (
    fft,
    ifft,
)
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import (
    PI,
    is_finite_number,
    validate_integer,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
SignalElement = Union[int, float, complex]
MAX_DFT_SAMPLES = 4096


def _is_power_of_two(n: int) -> bool:
    """Return True if n is a positive power of two."""
    return n > 0 and (n & (n - 1)) == 0


def _validate_complex_spectrum(
    spectrum: Sequence[SignalElement],
) -> List[complex]:
    """Validate a non-empty sequence of finite real or complex values."""
    if not isinstance(spectrum, (list, tuple)):
        raise TypeError("spectrum must be a list or tuple.")
    if not spectrum:
        raise ValueError("spectrum must contain at least 1 item.")
    if len(spectrum) > MAX_DFT_SAMPLES:
        raise ValueError(
            f"spectrum length exceeds maximum limit of {MAX_DFT_SAMPLES}."
        )
    result: List[complex] = []
    for idx, val in enumerate(spectrum):
        if isinstance(val, bool) or not isinstance(val, (int, float, complex)):
            raise TypeError(
                f"spectrum[{idx}] must be int, float, or complex."
            )
        c_val = complex(val)
        if not (
            is_finite_number(c_val.real) and is_finite_number(c_val.imag)
        ):
            raise ValueError(f"spectrum[{idx}] must be finite.")
        result.append(c_val)
    return result


def dft(signal: Sequence[Number]) -> List[complex]:
    """
    Compute the Discrete Fourier Transform (DFT) of a real-valued signal.

    Delegates to Radix-2 FFT when length is a power of two.

    Parameters:
    signal (Sequence[Number]): Non-empty sequence of finite real samples.

    Returns:
    List[complex]: Complex frequency-domain DFT coefficients.
    """
    data = validate_numeric_sequence(
        signal, "signal", min_length=1, max_length=MAX_DFT_SAMPLES
    )
    n = len(data)
    if _is_power_of_two(n):
        return fft(data)

    spectrum: List[complex] = []
    base_angle = -2.0 * PI / n
    for k in range(n):
        acc = 0j
        for idx, sample in enumerate(data):
            angle = base_angle * k * idx
            acc += sample * complex(cosine(angle), sine(angle))
        spectrum.append(acc)
    return spectrum


def idft(spectrum: Sequence[SignalElement]) -> List[complex]:
    """
    Compute the Inverse Discrete Fourier Transform (IDFT) of a spectrum.

    Delegates to Radix-2 IFFT when length is a power of two.

    Parameters:
    spectrum (Sequence[SignalElement]): Non-empty complex/real spectrum.

    Returns:
    List[complex]: Reconstructed complex time-domain signal.
    """
    data = _validate_complex_spectrum(spectrum)
    n = len(data)
    if _is_power_of_two(n):
        return ifft(data)

    reconstructed: List[complex] = []
    base_angle = 2.0 * PI / n
    for idx in range(n):
        acc = 0j
        for k, coeff in enumerate(data):
            angle = base_angle * k * idx
            acc += coeff * complex(cosine(angle), sine(angle))
        reconstructed.append(acc / n)
    return reconstructed


def frequency_bins(num_samples: int, sample_rate: Number) -> List[float]:
    """
    Compute DFT bin frequencies in hertz (matching standard FFT bin order).

    Parameters:
    num_samples (int): Number of signal samples (1 to 65536).
    sample_rate (Number): Sampling rate in hertz (> 0).

    Returns:
    List[float]: Frequency in Hz for each DFT bin.
    """
    n = validate_integer(
        num_samples, "num_samples", min_value=1, max_value=65536
    )
    fs = float(
        validate_real_number(
            sample_rate, "sample_rate", min_value=0.0, allow_zero=False
        )
    )
    half = (n + 1) // 2
    return [
        (k * fs / n) if k < half else ((k - n) * fs / n) for k in range(n)
    ]


def magnitude_and_phase_spectrum(
    signal: Sequence[Number],
) -> Tuple[List[float], List[float]]:
    """
    Compute magnitude and phase (in radians) spectra of a real signal.

    Parameters:
    signal (Sequence[Number]): Non-empty sequence of finite real samples.

    Returns:
    Tuple[List[float], List[float]]: ``(magnitudes, phases_rad)`` lists.
    """
    spectrum = dft(signal)
    magnitudes: List[float] = []
    phases: List[float] = []
    for coeff in spectrum:
        mag, phase = to_polar(coeff.real, coeff.imag)
        magnitudes.append(mag)
        phases.append(phase)
    return magnitudes, phases


def power_spectral_density(signal: Sequence[Number]) -> List[float]:
    """
    Compute power spectral density |X[k]|^2 / N for each frequency bin.

    Parameters:
    signal (Sequence[Number]): Non-empty sequence of finite real samples.

    Returns:
    List[float]: Power spectral density values per bin.
    """
    spectrum = dft(signal)
    n = len(spectrum)
    return [
        (c.real * c.real + c.imag * c.imag) / n for c in spectrum
    ]


def dominant_frequency(
    signal: Sequence[Number],
    sample_rate: Number,
) -> float:
    """
    Identify the dominant positive AC frequency (in Hz) in a real signal.

    Parameters:
    signal (Sequence[Number]): Non-empty sequence of finite real samples.
    sample_rate (Number): Sampling rate in hertz (> 0).

    Returns:
    float: Dominant AC frequency in Hz (0.0 if DC-only or constant).
    """
    spectrum = dft(signal)
    n = len(spectrum)
    bins = frequency_bins(n, sample_rate)
    if n == 1:
        return 0.0

    best_freq = 0.0
    best_mag = 1e-12
    for idx in range(1, (n // 2) + 1):
        mag, _ = to_polar(spectrum[idx].real, spectrum[idx].imag)
        if mag > best_mag:
            best_mag = mag
            best_freq = abs(bins[idx])
    return best_freq


def low_pass_filter(
    signal: Sequence[Number],
    sample_rate: Number,
    cutoff_hz: Number,
) -> List[float]:
    """
    Apply an ideal frequency-domain low-pass filter to a real signal.

    Parameters:
    signal (Sequence[Number]): Non-empty sequence of finite real samples.
    sample_rate (Number): Sampling rate in hertz (> 0).
    cutoff_hz (Number): Cutoff frequency in hertz (>= 0).

    Returns:
    List[float]: Filtered real-valued time-domain signal.
    """
    cutoff = float(validate_real_number(cutoff_hz, "cutoff_hz", min_value=0.0))
    spectrum = dft(signal)
    bins = frequency_bins(len(spectrum), sample_rate)
    filtered = [
        coeff if abs(freq) <= cutoff else 0j
        for coeff, freq in zip(spectrum, bins)
    ]
    return [val.real for val in idft(filtered)]
