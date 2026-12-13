"""Tests for Engineering basic_circuits and pid_controller_simulation."""
import pytest

from Math.Applied_Math.Engineering.basic_circuits import (
    ohms_law,
    parallel_resistance,
    rc_charging_voltage,
    rlc_series_impedance,
    series_resistance,
    voltage_divider,
)
from Math.Applied_Math.Engineering.pid_controller_simulation import (
    PIDController,
    simulate_pid_first_order,
)


def test_ohms_law_all_solve_paths():
    res_v = ohms_law(current=2.0, resistance=5.0)
    assert res_v == pytest.approx(
        {"voltage": 10.0, "current": 2.0, "resistance": 5.0, "power": 20.0}
    )

    res_i = ohms_law(voltage=12.0, resistance=4.0)
    assert res_i == pytest.approx(
        {"voltage": 12.0, "current": 3.0, "resistance": 4.0, "power": 36.0}
    )

    res_r = ohms_law(voltage=9.0, current=1.5)
    assert res_r == pytest.approx(
        {"voltage": 9.0, "current": 1.5, "resistance": 6.0, "power": 13.5}
    )


def test_ohms_law_validation():
    with pytest.raises(ValueError):
        ohms_law(voltage=10.0)
    with pytest.raises(ValueError):
        ohms_law(voltage=10.0, current=2.0, resistance=5.0)
    with pytest.raises(ValueError):
        ohms_law(voltage=10.0, current=0.0)
    with pytest.raises(ValueError):
        ohms_law(voltage=10.0, current=-2.0)
    with pytest.raises(TypeError):
        ohms_law(voltage=True, resistance=5.0)


def test_series_parallel_and_divider():
    assert series_resistance([10, 20, 30]) == pytest.approx(60.0)
    assert parallel_resistance([100, 100]) == pytest.approx(50.0)
    assert parallel_resistance([4, 12]) == pytest.approx(3.0)
    assert voltage_divider(12.0, 1000.0, 2000.0) == pytest.approx(8.0)

    with pytest.raises(ValueError):
        series_resistance([])
    with pytest.raises(ValueError):
        parallel_resistance([10, 0])
    with pytest.raises(ValueError):
        voltage_divider(5.0, 0.0, 0.0)


def test_rc_charging_voltage():
    assert rc_charging_voltage(5.0, 1000.0, 0.001, 0.0) == pytest.approx(0.0)
    # At t = RC = 1s, V(t) = V_s * (1 - 1/e) ~= 5 * 0.6321205588
    assert rc_charging_voltage(5.0, 1000.0, 0.001, 1.0) == pytest.approx(
        5.0 * 0.6321205588285577, rel=1e-7
    )
    # Large exponent saturation guard
    assert rc_charging_voltage(5.0, 1.0, 1.0, 1000.0) == pytest.approx(5.0)


def test_rlc_series_impedance_resonance():
    # L = 0.01 H, C = 1e-6 F => f0 = 1 / (2*pi*sqrt(1e-8)) = 1591.54943 Hz
    l_val = 0.01
    c_val = 1e-6
    f0 = 1591.5494309189535
    res = rlc_series_impedance(50.0, l_val, c_val, f0)
    assert res["resonant_frequency_hz"] == pytest.approx(f0, rel=1e-6)
    assert res["magnitude"] == pytest.approx(50.0, rel=1e-5)
    assert res["phase_rad"] == pytest.approx(0.0, abs=1e-5)


def test_pid_controller_and_anti_windup():
    pid = PIDController(kp=2.0, ki=1.0, kd=0.5, output_limits=(-5.0, 5.0))
    # Large error saturates at +5.0; anti-windup prevents integral windup
    u1 = pid.compute(setpoint=10.0, measurement=0.0, dt=1.0)
    assert u1 == 5.0
    assert pid.integral == 0.0

    # Reset clears state
    pid.reset()
    assert pid.prev_error is None
    assert pid.integral == 0.0

    with pytest.raises(ValueError):
        PIDController(1.0, 0.0, 0.0, output_limits=(5.0, 5.0))
    with pytest.raises(TypeError):
        pid.compute(True, 0.0, 0.1)


def test_simulate_pid_first_order_converges():
    pid = PIDController(kp=4.0, ki=2.0, kd=0.1, output_limits=(-50.0, 50.0))
    sim = simulate_pid_first_order(
        setpoint=10.0,
        controller=pid,
        dt=0.05,
        steps=400,
        plant=(0.0, 1.0, 1.0),
    )
    assert len(sim["time"]) == 400
    assert len(sim["measurement"]) == 400
    assert len(sim["control"]) == 400
    assert len(sim["error"]) == 400
    assert sim["measurement"][-1] == pytest.approx(10.0, abs=1e-2)
    assert abs(sim["error"][-1]) < 1e-2

    with pytest.raises(TypeError):
        simulate_pid_first_order(10.0, "not_a_pid", 0.1, 10)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        simulate_pid_first_order(10.0, pid, 0.1, 0)
