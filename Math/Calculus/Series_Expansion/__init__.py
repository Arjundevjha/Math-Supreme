# Series Expansion package
"""Maclaurin series expansions and Fourier series approximation utilities."""
# pylint: disable=invalid-name

from .fourier_series import evaluate_fourier_series, fourier_coefficients
from .maclaurin_series import (
    maclaurin_cos,
    maclaurin_exp,
    maclaurin_ln_one_plus_x,
    maclaurin_polynomial,
    maclaurin_sin,
)

__all__ = [
    "evaluate_fourier_series",
    "fourier_coefficients",
    "maclaurin_cos",
    "maclaurin_exp",
    "maclaurin_ln_one_plus_x",
    "maclaurin_polynomial",
    "maclaurin_sin",
]
