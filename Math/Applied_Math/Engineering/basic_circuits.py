# Basic electrical circuit analysis functions
"""Basic DC and AC electrical circuit calculations."""
from typing import Dict, Optional, Sequence, Union

from Math.Algebra.Complex_Numbers.polar_form import to_polar
from Math.Probability_and_Statistics.Distributions.normal_distribution import (
    exp_real,
)
from Math.utils.math_utils import (
    PI,
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]


def ohms_law(
    voltage: Optional[Number] = None,
    current: Optional[Number] = None,
    resistance: Optional[Number] = None,
) -> Dict[str, float]:
    """
    Solve Ohm's law (V = I * R) and power (P = V * I) from any two quantities.

    Parameters:
    voltage (Optional[Number]): Voltage in volts (V).
    current (Optional[Number]): Current in amperes (A).
    resistance (Optional[Number]): Positive resistance in ohms.

    Returns:
    Dict[str, float]: Dictionary with keys ``voltage``, ``current``,
        ``resistance``, and ``power``.
    """
    provided = sum(
        val is not None for val in (voltage, current, resistance)
    )
    if provided != 2:
        raise ValueError(
            "Exactly two of voltage, current, and resistance must be provided."
        )

    if voltage is None:
        i_val = float(validate_real_number(current, "current"))
        r_val = float(
            validate_real_number(
                resistance, "resistance", min_value=0.0, allow_zero=False
            )
        )
        v_val = i_val * r_val
    elif current is None:
        v_val = float(validate_real_number(voltage, "voltage"))
        r_val = float(
            validate_real_number(
                resistance, "resistance", min_value=0.0, allow_zero=False
            )
        )
        i_val = v_val / r_val
    else:
        v_val = float(validate_real_number(voltage, "voltage"))
        i_val = float(
            validate_real_number(current, "current", allow_zero=False)
        )
        r_val = v_val / i_val
        if r_val <= 0.0:
            raise ValueError("Calculated resistance must be positive.")

    return {
        "voltage": v_val,
        "current": i_val,
        "resistance": r_val,
        "power": v_val * i_val,
    }


def series_resistance(resistances: Sequence[Number]) -> float:
    """
    Calculate total equivalent resistance of resistors in series.

    Parameters:
    resistances (Sequence[Number]): Non-empty sequence of non-negative
        resistances in ohms.

    Returns:
    float: Total series resistance in ohms.
    """
    vals = validate_numeric_sequence(resistances, "resistances", min_length=1)
    total = 0.0
    for idx, res in enumerate(vals):
        validate_real_number(res, f"resistances[{idx}]", min_value=0.0)
        total += float(res)
    return total


def parallel_resistance(resistances: Sequence[Number]) -> float:
    """
    Calculate total equivalent resistance of resistors in parallel.

    Parameters:
    resistances (Sequence[Number]): Non-empty sequence of positive
        resistances in ohms.

    Returns:
    float: Total parallel resistance in ohms.
    """
    vals = validate_numeric_sequence(resistances, "resistances", min_length=1)
    inv_sum = 0.0
    for idx, res in enumerate(vals):
        validate_real_number(
            res, f"resistances[{idx}]", min_value=0.0, allow_zero=False
        )
        inv_sum += 1.0 / float(res)
    return 1.0 / inv_sum


def voltage_divider(v_in: Number, r1: Number, r2: Number) -> float:
    """
    Calculate output voltage across r2 in a two-resistor voltage divider.

    Parameters:
    v_in (Number): Input voltage in volts.
    r1 (Number): Top resistor value in ohms (>= 0).
    r2 (Number): Bottom resistor value in ohms (>= 0).

    Returns:
    float: Output voltage across r2 in volts.
    """
    v_val = float(validate_real_number(v_in, "v_in"))
    r1_val = float(validate_real_number(r1, "r1", min_value=0.0))
    r2_val = float(validate_real_number(r2, "r2", min_value=0.0))
    total_r = r1_val + r2_val
    if total_r <= 0.0:
        raise ValueError("r1 + r2 must be positive.")
    return v_val * r2_val / total_r


def rc_charging_voltage(
    v_source: Number,
    resistance: Number,
    capacitance: Number,
    time: Number,
) -> float:
    """
    Compute capacitor voltage during RC charging: V(t) = V_s * (1 - e^(-t/RC)).

    Parameters:
    v_source (Number): Source voltage in volts.
    resistance (Number): Circuit resistance in ohms (> 0).
    capacitance (Number): Capacitance in farads (> 0).
    time (Number): Elapsed time in seconds (>= 0).

    Returns:
    float: Capacitor voltage at time t in volts.
    """
    v_val = float(validate_real_number(v_source, "v_source"))
    r_val = float(
        validate_real_number(
            resistance, "resistance", min_value=0.0, allow_zero=False
        )
    )
    c_val = float(
        validate_real_number(
            capacitance, "capacitance", min_value=0.0, allow_zero=False
        )
    )
    t_val = float(validate_real_number(time, "time", min_value=0.0))

    exponent = t_val / (r_val * c_val)
    if exponent > 700.0:
        return v_val
    return v_val * (1.0 - exp_real(-exponent))


def rlc_series_impedance(
    resistance: Number,
    inductance: Number,
    capacitance: Number,
    frequency_hz: Number,
) -> Dict[str, Union[complex, float]]:
    """
    Compute impedance, reactances, phase, and resonance of a series RLC circuit.

    Parameters:
    resistance (Number): Resistance in ohms (>= 0).
    inductance (Number): Inductance in henries (> 0).
    capacitance (Number): Capacitance in farads (> 0).
    frequency_hz (Number): AC frequency in hertz (> 0).

    Returns:
    Dict[str, Union[complex, float]]: Dictionary with ``impedance``,
        ``magnitude``, ``phase_rad``, ``x_l``, ``x_c``, and
        ``resonant_frequency_hz``.
    """
    r_val = float(validate_real_number(resistance, "resistance", min_value=0.0))
    l_val = float(
        validate_real_number(
            inductance, "inductance", min_value=0.0, allow_zero=False
        )
    )
    c_val = float(
        validate_real_number(
            capacitance, "capacitance", min_value=0.0, allow_zero=False
        )
    )
    f_val = float(
        validate_real_number(
            frequency_hz, "frequency_hz", min_value=0.0, allow_zero=False
        )
    )

    omega = 2.0 * PI * f_val
    x_l = omega * l_val
    x_c = 1.0 / (omega * c_val)
    magnitude, phase_rad = to_polar(r_val, x_l - x_c)

    return {
        "impedance": complex(r_val, x_l - x_c),
        "magnitude": magnitude,
        "phase_rad": phase_rad,
        "x_l": x_l,
        "x_c": x_c,
        "resonant_frequency_hz": 1.0 / (2.0 * PI * ((l_val * c_val) ** 0.5)),
    }
