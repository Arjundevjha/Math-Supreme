"""Engineering mathematics: circuits, PID, signal Fourier, and control."""

from Math.Applied_Math.Engineering.basic_circuits import (
    ohms_law,
    parallel_resistance,
    rc_charging_voltage,
    rlc_series_impedance,
    series_resistance,
    voltage_divider,
)
from Math.Applied_Math.Engineering.control_systems_poles_zeros import (
    bode_response,
    dc_gain,
    evaluate_transfer_function,
    find_polynomial_roots,
    is_bibo_stable,
    transfer_function_poles_zeros,
)
from Math.Applied_Math.Engineering.fourier_transform_signal import (
    dft,
    dominant_frequency,
    frequency_bins,
    idft,
    low_pass_filter,
    magnitude_and_phase_spectrum,
    power_spectral_density,
)
from Math.Applied_Math.Engineering.pid_controller_simulation import (
    PIDController,
    simulate_pid_first_order,
)

__all__ = [
    "PIDController",
    "bode_response",
    "dc_gain",
    "dft",
    "dominant_frequency",
    "evaluate_transfer_function",
    "find_polynomial_roots",
    "frequency_bins",
    "idft",
    "is_bibo_stable",
    "low_pass_filter",
    "magnitude_and_phase_spectrum",
    "ohms_law",
    "parallel_resistance",
    "power_spectral_density",
    "rc_charging_voltage",
    "rlc_series_impedance",
    "series_resistance",
    "simulate_pid_first_order",
    "transfer_function_poles_zeros",
    "voltage_divider",
]
