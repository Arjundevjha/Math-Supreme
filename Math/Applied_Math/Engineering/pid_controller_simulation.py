# Discrete PID controller and first-order plant simulation
"""Discrete PID controller with anti-windup and plant simulation."""
from typing import Dict, List, Optional, Tuple, Union

from Math.utils.math_utils import validate_integer, validate_real_number

Number = Union[int, float]


class PIDController:
    """Discrete-time Proportional-Integral-Derivative (PID) controller."""

    def __init__(
        self,
        kp: Number,
        ki: Number,
        kd: Number,
        output_limits: Optional[Tuple[Number, Number]] = None,
    ) -> None:
        """
        Initialize PID gains and optional actuator output limits.

        Parameters:
        kp (Number): Proportional gain.
        ki (Number): Integral gain.
        kd (Number): Derivative gain.
        output_limits (Optional[Tuple[Number, Number]]): Optional (low, high)
            saturation bounds with low < high.
        """
        self.kp = float(validate_real_number(kp, "kp"))
        self.ki = float(validate_real_number(ki, "ki"))
        self.kd = float(validate_real_number(kd, "kd"))

        if output_limits is not None:
            if (
                not isinstance(output_limits, tuple)
                or len(output_limits) != 2
            ):
                raise TypeError(
                    "output_limits must be a (low, high) tuple."
                )
            low = float(validate_real_number(output_limits[0], "low"))
            high = float(validate_real_number(output_limits[1], "high"))
            if low >= high:
                raise ValueError("output_limits must satisfy low < high.")
            self.output_limits: Optional[Tuple[float, float]] = (low, high)
        else:
            self.output_limits = None

        self.integral = 0.0
        self.prev_error: Optional[float] = None

    def reset(self) -> None:
        """Reset stored integral accumulator and previous error."""
        self.integral = 0.0
        self.prev_error = None

    def compute(
        self,
        setpoint: Number,
        measurement: Number,
        dt: Number,
    ) -> float:
        """
        Compute the next control output for the given setpoint and measurement.

        Parameters:
        setpoint (Number): Desired target value.
        measurement (Number): Current measured process value.
        dt (Number): Positive time step in seconds.

        Returns:
        float: Control signal (clamped to output_limits if configured).
        """
        sp_val = float(validate_real_number(setpoint, "setpoint"))
        meas_val = float(validate_real_number(measurement, "measurement"))
        dt_val = float(
            validate_real_number(dt, "dt", min_value=0.0, allow_zero=False)
        )

        error = sp_val - meas_val
        derivative = (
            0.0
            if self.prev_error is None
            else (error - self.prev_error) / dt_val
        )
        candidate_integral = self.integral + error * dt_val
        raw_output = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )

        output = raw_output
        if self.output_limits is not None:
            low, high = self.output_limits
            if raw_output > high:
                output = high
                if error < 0.0:
                    self.integral = candidate_integral
            elif raw_output < low:
                output = low
                if error > 0.0:
                    self.integral = candidate_integral
            else:
                self.integral = candidate_integral
        else:
            self.integral = candidate_integral

        self.prev_error = error
        return output


def simulate_pid_first_order(
    setpoint: Number,
    controller: PIDController,
    dt: Number,
    steps: int,
    plant: Tuple[Number, Number, Number] = (0.0, 1.0, 1.0),
) -> Dict[str, List[float]]:
    """
    Simulate closed-loop PID control of a first-order plant: tau*y' + y = K*u.

    Parameters:
    setpoint (Number): Target setpoint value.
    controller (PIDController): Configured PIDController instance.
    dt (Number): Positive simulation time step in seconds.
    steps (int): Number of simulation steps (1 to 100000).
    plant (Tuple[Number, Number, Number]): Plant tuple
        ``(initial_value, plant_gain, time_constant)``
        (default: ``(0.0, 1.0, 1.0)``).

    Returns:
    Dict[str, List[float]]: Time series with keys ``time``, ``measurement``,
        ``control``, and ``error``.
    """
    if not isinstance(controller, PIDController):
        raise TypeError("controller must be a PIDController instance.")
    if not isinstance(plant, tuple) or len(plant) != 3:
        raise TypeError(
            "plant must be a (initial_value, plant_gain, time_constant) tuple."
        )

    sp_val = float(validate_real_number(setpoint, "setpoint"))
    dt_val = float(
        validate_real_number(dt, "dt", min_value=0.0, allow_zero=False)
    )
    num_steps = validate_integer(
        steps, "steps", min_value=1, max_value=100000
    )
    y_val = float(validate_real_number(plant[0], "initial_value"))
    k_val = float(validate_real_number(plant[1], "plant_gain"))
    tau_val = float(
        validate_real_number(
            plant[2], "time_constant", min_value=0.0, allow_zero=False
        )
    )

    series: Dict[str, List[float]] = {
        "time": [],
        "measurement": [],
        "control": [],
        "error": [],
    }

    for step in range(num_steps):
        u_val = controller.compute(sp_val, y_val, dt_val)
        series["time"].append(step * dt_val)
        series["measurement"].append(y_val)
        series["control"].append(u_val)
        series["error"].append(sp_val - y_val)
        y_val += ((k_val * u_val - y_val) / tau_val) * dt_val

    return series
