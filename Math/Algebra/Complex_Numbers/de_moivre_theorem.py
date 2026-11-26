# De Moivre's Theorem for powers and n-th roots of complex numbers
"""De Moivre's theorem for complex powers and n-th roots."""
from typing import List, Tuple, Union

from Math.Algebra.Complex_Numbers.complex_operations import validate_real
from Math.Algebra.Complex_Numbers.polar_form import PI, from_polar

Number = Union[int, float]
MAX_POWER = 10000
MAX_ROOTS = 1000


def de_moivre_power(
    r: Number, theta: Number, n: int
) -> Tuple[float, float]:
    """
    Compute (r * (cos(theta) + i*sin(theta)))^n using De Moivre's theorem.

    Parameters:
    r (Number): Non-negative modulus.
    theta (Number): Angle in radians.
    n (int): Integer exponent (|n| <= 10000).

    Returns:
    Tuple[float, float]: Rectangular complex result (real, imag).

    Examples:
    >>> a, b = de_moivre_power(2, 0, 3)
    >>> (round(a, 6), round(b, 6))
    (8.0, 0.0)
    """
    radius = validate_real(r, "r")
    if radius < 0.0:
        raise ValueError("Radius r must be non-negative.")
    angle = validate_real(theta, "theta")

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Exponent n must be an integer.")
    if abs(n) > MAX_POWER:
        raise ValueError(f"|n| exceeds maximum limit of {MAX_POWER}.")
    if radius == 0.0 and n < 0:
        raise ValueError("Cannot raise zero modulus to a negative power.")
    if n == 0:
        return (1.0, 0.0)
    if radius == 0.0:
        return (0.0, 0.0)

    return from_polar(radius ** n, n * angle)


def de_moivre_roots(
    r: Number, theta: Number, n: int
) -> List[Tuple[float, float]]:
    """
    Compute all n distinct n-th roots of r * (cos(theta) + i*sin(theta)).

    Parameters:
    r (Number): Non-negative modulus.
    theta (Number): Angle in radians.
    n (int): Positive integer root degree (1 <= n <= 1000).

    Returns:
    List[Tuple[float, float]]: List of n rectangular roots (real, imag).

    Examples:
    >>> len(de_moivre_roots(1, 0, 4))
    4
    """
    radius = validate_real(r, "r")
    if radius < 0.0:
        raise ValueError("Radius r must be non-negative.")
    angle = validate_real(theta, "theta")

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Root degree n must be an integer.")
    if not 1 <= n <= MAX_ROOTS:
        raise ValueError(f"n must be between 1 and {MAX_ROOTS}.")
    if radius == 0.0:
        return [(0.0, 0.0)]

    root_r = radius ** (1.0 / n)
    return [
        from_polar(root_r, (angle + 2.0 * PI * k) / n) for k in range(n)
    ]
