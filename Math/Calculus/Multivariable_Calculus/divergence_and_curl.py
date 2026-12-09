# Divergence of an n-D vector field and 3D curl of a 3-D vector field
"""Vector calculus divergence (n-D) and curl (3-D) operators."""
from typing import Callable, List, Sequence, Union

from Math.Calculus.Multivariable_Calculus.partial_derivatives import (
    _validate_multivar,
    _validate_step,
)
from Math.Linear_Algebra.Vectors.magnitude import validate_vector

Number = Union[int, float]


def _eval_field(
    vector_field: Callable[[Sequence[float]], Sequence[Number]],
    point: List[float],
    expected_dim: int,
) -> List[float]:
    """Evaluate vector field and validate finite output dimension."""
    vec = validate_vector("vector_field(point)", vector_field(point))
    if len(vec) != expected_dim:
        raise ValueError(
            f"vector_field must return a {expected_dim}-element vector."
        )
    return vec


def divergence(
    vector_field: Callable[[Sequence[float]], Sequence[Number]],
    point: Sequence[Number],
    step: Number = 1e-6,
) -> float:
    """
    Compute the divergence div(F) = sum_i dF_i / dx_i at point.

    Parameters:
    vector_field (Callable): Mapping R^n -> R^n.
    point (Sequence[Number]): Evaluation point of length n.
    step (Number): Positive step size (default: 1e-6).

    Returns:
    float: Scalar divergence at point.

    Examples:
    >>> round(divergence(lambda p: [p[0], 2*p[1], 3*p[2]], [1, 1, 1]), 4)
    6.0
    """
    base = _validate_multivar(vector_field, point)
    h_val = _validate_step(step)
    dim = len(base)
    total = 0.0
    for idx in range(dim):
        plus, minus = list(base), list(base)
        plus[idx] += h_val
        minus[idx] -= h_val
        f_plus = _eval_field(vector_field, plus, dim)[idx]
        f_minus = _eval_field(vector_field, minus, dim)[idx]
        total += (f_plus - f_minus) / (2.0 * h_val)
    return total


def _partial_component(
    vector_field: Callable[[Sequence[float]], Sequence[Number]],
    base: List[float],
    var_idx: int,
    h_val: float,
) -> List[float]:
    """Compute central derivative vector dF / dx_{var_idx} at base."""
    plus, minus = list(base), list(base)
    plus[var_idx] += h_val
    minus[var_idx] -= h_val
    f_plus = _eval_field(vector_field, plus, len(base))
    f_minus = _eval_field(vector_field, minus, len(base))
    return [
        (p_val - m_val) / (2.0 * h_val)
        for p_val, m_val in zip(f_plus, f_minus)
    ]


def curl_3d(
    vector_field: Callable[[Sequence[float]], Sequence[Number]],
    point: Sequence[Number],
    step: Number = 1e-6,
) -> List[float]:
    """
    Compute the 3D curl nabla x F at a 3D point.

    Parameters:
    vector_field (Callable): Mapping R^3 -> R^3.
    point (Sequence[Number]): 3D coordinate vector [x, y, z].
    step (Number): Positive step size (default: 1e-6).

    Returns:
    List[float]: 3D curl [dFz/dy - dFy/dz, dFx/dz - dFz/dx, dFy/dx - dFx/dy].

    Examples:
    >>> c = curl_3d(lambda p: [-p[1], p[0], 0], [1, 2, 3])
    >>> [round(v, 4) for v in c]
    [0.0, 0.0, 2.0]
    """
    base = _validate_multivar(vector_field, point)
    if len(base) != 3:
        raise ValueError("curl_3d requires a 3-dimensional point.")
    h_val = _validate_step(step)

    df_dx = _partial_component(vector_field, base, 0, h_val)
    df_dy = _partial_component(vector_field, base, 1, h_val)
    df_dz = _partial_component(vector_field, base, 2, h_val)
    return [
        df_dy[2] - df_dz[1],
        df_dz[0] - df_dx[2],
        df_dx[1] - df_dy[0],
    ]
