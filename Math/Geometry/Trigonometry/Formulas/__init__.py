"""Trigonometric formulas: cosine rule, sum-to-product, and half-angle."""
# pylint: disable=invalid-name
from Math.Geometry.Trigonometry.Formulas.cosine_rule import (
    cosine_rule_for_angle,
    cosine_rule_for_side,
)
from Math.Geometry.Trigonometry.Formulas.half_angle_formulas import (
    cos_half_angle,
    sin_half_angle,
    tan_half_angle,
)
from Math.Geometry.Trigonometry.Formulas.sum_to_product_formulas import (
    cos_minus_cos,
    cos_plus_cos,
    sin_minus_sin,
    sin_plus_sin,
)

__all__ = [
    "cos_half_angle",
    "cos_minus_cos",
    "cos_plus_cos",
    "cosine_rule_for_angle",
    "cosine_rule_for_side",
    "sin_half_angle",
    "sin_minus_sin",
    "sin_plus_sin",
    "tan_half_angle",
]
