# Law of Sines and Law of Cosines helpers
"""Law of Sines solvers and Law of Cosines re-exports."""
from typing import Union

from Math.Geometry.Trigonometry.Arc_Functions.arcsin import arcsin_numerical
from Math.Geometry.Trigonometry.Formulas.cosine_rule import (
    cosine_rule_for_angle,
    cosine_rule_for_side,
)
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine
from Math.utils.math_utils import PI, validate_real_number

Number = Union[int, float]
SIN_TOLERANCE = 1e-12


def _validate_triangle_angle(angle_rad: Number, name: str) -> float:
    """Validate that an interior triangle angle lies strictly in (0, pi)."""
    angle = float(validate_real_number(angle_rad, name))
    if angle <= 0.0 or angle >= PI:
        raise ValueError(f"{name} must be strictly between 0 and pi.")
    return angle


def law_of_sines_side(
    side_a: Number,
    angle_a_rad: Number,
    angle_b_rad: Number,
) -> float:
    """
    Solve for side b using the Law of Sines: b = a * sin(B) / sin(A).

    Parameters:
    side_a (Union[int, float]): Known positive side length opposite angle A.
    angle_a_rad (Union[int, float]): Angle A in radians in (0, pi).
    angle_b_rad (Union[int, float]): Angle B in radians in (0, pi).

    Returns:
    float: Length of side b opposite angle B.
    """
    a_val = float(validate_real_number(side_a, "side_a", allow_zero=False))
    if a_val <= 0.0:
        raise ValueError("side_a must be positive.")
    ang_a = _validate_triangle_angle(angle_a_rad, "angle_a_rad")
    ang_b = _validate_triangle_angle(angle_b_rad, "angle_b_rad")
    if ang_a + ang_b >= PI:
        raise ValueError("Sum of angle_a_rad and angle_b_rad must be < pi.")

    sin_a = sine(ang_a)
    if abs(sin_a) < SIN_TOLERANCE:
        raise ValueError("sin(angle_a_rad) is too close to zero.")
    return a_val * sine(ang_b) / sin_a


def law_of_sines_angle(
    side_a: Number,
    side_b: Number,
    angle_a_rad: Number,
) -> float:
    """
    Solve for acute/principal angle B using sin(B) = b * sin(A) / a.

    Parameters:
    side_a (Union[int, float]): Positive side length opposite angle A.
    side_b (Union[int, float]): Positive side length opposite angle B.
    angle_a_rad (Union[int, float]): Angle A in radians in (0, pi).

    Returns:
    float: Principal angle B in radians in (0, pi/2].
    """
    a_val = float(validate_real_number(side_a, "side_a", allow_zero=False))
    b_val = float(validate_real_number(side_b, "side_b", allow_zero=False))
    if a_val <= 0.0 or b_val <= 0.0:
        raise ValueError("Side lengths must be positive.")
    ang_a = _validate_triangle_angle(angle_a_rad, "angle_a_rad")

    sin_b = b_val * sine(ang_a) / a_val
    if sin_b > 1.0 + SIN_TOLERANCE:
        raise ValueError(
            "No valid triangle exists for the given sides and angle."
        )
    sin_b = min(sin_b, 1.0)
    if sin_b == 1.0:
        return PI / 2.0
    return arcsin_numerical(sin_b)


__all__ = [
    "cosine_rule_for_angle",
    "cosine_rule_for_side",
    "law_of_sines_angle",
    "law_of_sines_side",
]
