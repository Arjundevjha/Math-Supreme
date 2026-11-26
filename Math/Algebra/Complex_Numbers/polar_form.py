# Polar form conversion for complex numbers (r, theta)
"""Convert complex numbers between rectangular (a, b) and polar (r, theta)."""
from typing import Tuple, Union

from Math.Algebra.Complex_Numbers.complex_operations import (
    complex_modulus,
    validate_real,
)
from Math.Geometry.Trigonometry.Arc_Functions.arctan import calculate_arctan
from Math.Geometry.Trigonometry.Trig_Functions.cosine import cosine
from Math.Geometry.Trigonometry.Trig_Functions.sine import sine

Number = Union[int, float]
PI = 3.141592653589793


def _atan2(y: float, x: float) -> float:
    """Compute principal argument atan2(y, x) in (-pi, pi] without math."""
    if x == 0.0 and y == 0.0:
        return 0.0
    if x == 0.0:
        return PI / 2.0 if y > 0.0 else -PI / 2.0
    if y == 0.0:
        return 0.0 if x > 0.0 else PI

    abs_x = abs(x)
    abs_y = abs(y)
    # calculate_arctan(u) computes arctan(1 / u) and requires |u| > 1
    if abs_x == abs_y:
        angle = PI / 4.0
    elif abs_x > abs_y:
        angle = float(calculate_arctan(abs_x / abs_y, precision=25))
    else:
        angle = PI / 2.0 - float(calculate_arctan(abs_y / abs_x, precision=25))

    if x > 0.0:
        return angle if y > 0.0 else -angle
    return PI - angle if y > 0.0 else -(PI - angle)


def to_polar(real: Number, imag: Number) -> Tuple[float, float]:
    """
    Convert rectangular complex number (real + imag*i) to polar (r, theta).

    Parameters:
    real (Number): Real part.
    imag (Number): Imaginary part.

    Returns:
    Tuple[float, float]: Polar form (r, theta) with r >= 0 and
        theta in (-pi, pi].

    Examples:
    >>> r, theta = to_polar(0, 1)
    >>> (round(r, 4), round(theta, 4))
    (1.0, 1.5708)
    """
    x = validate_real(real, "real")
    y = validate_real(imag, "imag")
    r = complex_modulus((x, y))
    theta = _atan2(y, x)
    return (r, theta)


def from_polar(r: Number, theta: Number) -> Tuple[float, float]:
    """
    Convert polar complex number (r, theta) to rectangular (real, imag).

    Parameters:
    r (Number): Non-negative modulus.
    theta (Number): Angle in radians.

    Returns:
    Tuple[float, float]: Rectangular coordinates (r * cos(theta),
        r * sin(theta)).

    Examples:
    >>> a, b = from_polar(1, 0)
    >>> (round(a, 6), round(b, 6))
    (1.0, 0.0)
    """
    radius = validate_real(r, "r")
    if radius < 0.0:
        raise ValueError("Radius r must be non-negative.")
    angle = validate_real(theta, "theta")
    return (radius * cosine(angle), radius * sine(angle))
