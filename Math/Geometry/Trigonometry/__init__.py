"""Trigonometry package: circular, inverse, hyperbolic, and formulas."""
# pylint: disable=invalid-name
from Math.Geometry.Trigonometry.arccos import arccos
from Math.Geometry.Trigonometry.cot import cotangent
from Math.Geometry.Trigonometry.Formulas import (
    cos_half_angle,
    cos_minus_cos,
    cos_plus_cos,
    cosine_rule_for_angle,
    cosine_rule_for_side,
    sin_half_angle,
    sin_minus_sin,
    sin_plus_sin,
    tan_half_angle,
)
from Math.Geometry.Trigonometry.Hyperbolic_Functions import (
    acosh,
    asinh,
    atanh,
    cosh,
    coth,
    csch,
    sech,
    sinh,
    tanh,
)
from Math.Geometry.Trigonometry.sine_cosine_rule import (
    law_of_sines_angle,
    law_of_sines_side,
)

__all__ = [
    "acosh",
    "arccos",
    "asinh",
    "atanh",
    "cos_half_angle",
    "cos_minus_cos",
    "cos_plus_cos",
    "cosh",
    "cosine_rule_for_angle",
    "cosine_rule_for_side",
    "cotangent",
    "coth",
    "csch",
    "law_of_sines_angle",
    "law_of_sines_side",
    "sech",
    "sin_half_angle",
    "sin_minus_sin",
    "sin_plus_sin",
    "sinh",
    "tan_half_angle",
    "tanh",
]
