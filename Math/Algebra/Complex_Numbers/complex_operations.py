# Basic arithmetic, conjugate, and modulus for complex numbers (a + bi)
"""Basic arithmetic, conjugate, and modulus for complex numbers."""
from typing import Tuple, Union

from Math.utils.math_utils import NEG_INF, POS_INF

Number = Union[int, float]
ComplexTuple = Tuple[float, float]


def validate_real(value: Number, name: str = "value") -> float:
    """Validate that value is a finite int or float (rejecting bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a numeric value (int or float).")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    return float(value)


def validate_complex(
    z: Tuple[Number, Number], name: str = "z"
) -> ComplexTuple:
    """Validate that z is a 2-tuple or 2-list of finite numbers."""
    if not isinstance(z, (tuple, list)) or len(z) != 2:
        raise TypeError(f"{name} must be a 2-tuple or 2-list (real, imag).")
    return (
        validate_real(z[0], f"{name}[0]"),
        validate_real(z[1], f"{name}[1]"),
    )


def complex_add(
    z1: Tuple[Number, Number], z2: Tuple[Number, Number]
) -> ComplexTuple:
    """
    Add two complex numbers z1 + z2.

    Parameters:
    z1 (Tuple[Number, Number]): First complex number (a, b).
    z2 (Tuple[Number, Number]): Second complex number (c, d).

    Returns:
    ComplexTuple: Sum (a + c, b + d).
    """
    a, b = validate_complex(z1, "z1")
    c, d = validate_complex(z2, "z2")
    return (a + c, b + d)


def complex_subtract(
    z1: Tuple[Number, Number], z2: Tuple[Number, Number]
) -> ComplexTuple:
    """
    Subtract two complex numbers z1 - z2.

    Parameters:
    z1 (Tuple[Number, Number]): First complex number (a, b).
    z2 (Tuple[Number, Number]): Second complex number (c, d).

    Returns:
    ComplexTuple: Difference (a - c, b - d).
    """
    a, b = validate_complex(z1, "z1")
    c, d = validate_complex(z2, "z2")
    return (a - c, b - d)


def complex_multiply(
    z1: Tuple[Number, Number], z2: Tuple[Number, Number]
) -> ComplexTuple:
    """
    Multiply two complex numbers (a + bi)(c + di).

    Parameters:
    z1 (Tuple[Number, Number]): First complex number (a, b).
    z2 (Tuple[Number, Number]): Second complex number (c, d).

    Returns:
    ComplexTuple: Product (ac - bd, ad + bc).
    """
    a, b = validate_complex(z1, "z1")
    c, d = validate_complex(z2, "z2")
    return (a * c - b * d, a * d + b * c)


def complex_divide(
    z1: Tuple[Number, Number], z2: Tuple[Number, Number]
) -> ComplexTuple:
    """
    Divide two complex numbers z1 / z2.

    Parameters:
    z1 (Tuple[Number, Number]): Numerator complex number (a, b).
    z2 (Tuple[Number, Number]): Non-zero denominator complex number (c, d).

    Returns:
    ComplexTuple: Quotient ((ac + bd)/(c^2 + d^2), (bc - ad)/(c^2 + d^2)).
    """
    a, b = validate_complex(z1, "z1")
    c, d = validate_complex(z2, "z2")
    denom = c * c + d * d
    if denom == 0.0:
        raise ValueError("Cannot divide by zero complex number (0, 0).")
    return ((a * c + b * d) / denom, (b * c - a * d) / denom)


def complex_conjugate(z: Tuple[Number, Number]) -> ComplexTuple:
    """
    Compute the complex conjugate of (a, b).

    Parameters:
    z (Tuple[Number, Number]): Complex number (a, b).

    Returns:
    ComplexTuple: Conjugate (a, -b).
    """
    a, b = validate_complex(z, "z")
    return (a, -b)


def complex_modulus(z: Tuple[Number, Number]) -> float:
    """
    Compute the modulus |z| = sqrt(a^2 + b^2).

    Parameters:
    z (Tuple[Number, Number]): Complex number (a, b).

    Returns:
    float: Non-negative modulus |z|.
    """
    a, b = validate_complex(z, "z")
    return (a * a + b * b) ** 0.5
