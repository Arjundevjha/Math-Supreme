# Curvature, torsion, and Frenet-Serret frame for 3D space curves
"""Curvature, torsion, and Frenet-Serret frame for parametric 3D curves."""
from typing import Callable, Dict, List, Sequence, Tuple, Union

from Math.Linear_Algebra.Vectors.cross_product import cross_product
from Math.Linear_Algebra.Vectors.dot_product import dot_product
from Math.Linear_Algebra.Vectors.magnitude import vector_magnitude
from Math.utils.math_utils import (
    validate_numeric_sequence,
    validate_real_number,
)

Number = Union[int, float]
Curve3D = Callable[[float], Sequence[Number]]
EPSILON = 1e-12


def _eval_curve_point(curve: Curve3D, t_val: float) -> List[float]:
    """Evaluate a 3D parametric curve at t_val and validate a 3-vector."""
    if not callable(curve):
        raise TypeError("curve must be a callable returning a 3D point.")
    raw = curve(t_val)
    point = validate_numeric_sequence(raw, "curve(t)", min_length=3)
    if len(point) != 3:
        raise ValueError("curve(t) must return a 3-element sequence.")
    return [float(coord) for coord in point]


def curve_derivatives(
    curve: Curve3D,
    t: Number,
    h: Number = 1e-4,
) -> Tuple[List[float], List[float], List[float]]:
    """
    Estimate r'(t), r''(t), and r'''(t) via central finite differences.

    Parameters:
    curve (Curve3D): Parametric 3D curve callable returning (x, y, z).
    t (Number): Parameter value at which to differentiate.
    h (Number): Positive finite-difference step size (default: 1e-4).

    Returns:
    Tuple[List[float], List[float], List[float]]: (r'(t), r''(t), r'''(t)).
    """
    t_val = float(validate_real_number(t, "t"))
    step = float(
        validate_real_number(h, "h", min_value=0.0, allow_zero=False)
    )

    p_m2 = _eval_curve_point(curve, t_val - 2.0 * step)
    p_m1 = _eval_curve_point(curve, t_val - step)
    p_0 = _eval_curve_point(curve, t_val)
    p_p1 = _eval_curve_point(curve, t_val + step)
    p_p2 = _eval_curve_point(curve, t_val + 2.0 * step)

    d1 = [(p_p1[i] - p_m1[i]) / (2.0 * step) for i in range(3)]
    d2 = [
        (p_p1[i] - 2.0 * p_0[i] + p_m1[i]) / (step * step) for i in range(3)
    ]
    d3 = [
        (p_p2[i] - 2.0 * p_p1[i] + 2.0 * p_m1[i] - p_m2[i])
        / (2.0 * step * step * step)
        for i in range(3)
    ]
    return d1, d2, d3


def curvature(
    curve: Curve3D,
    t: Number,
    h: Number = 1e-4,
) -> float:
    """
    Compute the curvature kappa(t) = ||r'(t) x r''(t)|| / ||r'(t)||^3.

    Parameters:
    curve (Curve3D): Parametric 3D curve callable returning (x, y, z).
    t (Number): Parameter value.
    h (Number): Positive finite-difference step size (default: 1e-4).

    Returns:
    float: Non-negative scalar curvature kappa(t).
    """
    d1, d2, _ = curve_derivatives(curve, t, h)
    speed = vector_magnitude(d1)
    if speed <= EPSILON:
        raise ValueError("Curve is not regular at t (||r'(t)|| == 0).")
    cross_norm = vector_magnitude(cross_product(d1, d2))
    return cross_norm / (speed * speed * speed)


def radius_of_curvature(
    curve: Curve3D,
    t: Number,
    h: Number = 1e-4,
) -> float:
    """
    Compute the radius of curvature R(t) = 1 / kappa(t).

    Parameters:
    curve (Curve3D): Parametric 3D curve callable returning (x, y, z).
    t (Number): Parameter value.
    h (Number): Positive finite-difference step size (default: 1e-4).

    Returns:
    float: Radius of curvature R(t) > 0.
    """
    kappa = curvature(curve, t, h)
    if kappa <= EPSILON:
        raise ValueError("Radius of curvature is undefined when kappa == 0.")
    return 1.0 / kappa


def torsion(
    curve: Curve3D,
    t: Number,
    h: Number = 1e-4,
) -> float:
    """
    Compute the torsion tau(t) = ((r' x r'') . r''') / ||r' x r''||^2.

    Parameters:
    curve (Curve3D): Parametric 3D curve callable returning (x, y, z).
    t (Number): Parameter value.
    h (Number): Positive finite-difference step size (default: 1e-4).

    Returns:
    float: Signed scalar torsion tau(t).
    """
    d1, d2, d3 = curve_derivatives(curve, t, h)
    cross_vec = cross_product(d1, d2)
    cross_sq = dot_product(cross_vec, cross_vec)
    if cross_sq <= EPSILON * EPSILON:
        raise ValueError(
            "Torsion is undefined where curvature vanishes (||r' x r''|| == 0)."
        )
    return dot_product(cross_vec, d3) / cross_sq


def frenet_serret_frame(
    curve: Curve3D,
    t: Number,
    h: Number = 1e-4,
) -> Dict[str, Union[List[float], float]]:
    """
    Compute the orthonormal Frenet-Serret frame (T, N, B), curvature, torsion.

    Parameters:
    curve (Curve3D): Parametric 3D curve callable returning (x, y, z).
    t (Number): Parameter value.
    h (Number): Positive finite-difference step size (default: 1e-4).

    Returns:
    Dict[str, Union[List[float], float]]: Dictionary with unit vectors
        ``T``, ``N``, ``B`` and scalars ``curvature`` and ``torsion``.
    """
    d1, d2, d3 = curve_derivatives(curve, t, h)
    speed = vector_magnitude(d1)
    if speed <= EPSILON:
        raise ValueError("Curve is not regular at t (||r'(t)|| == 0).")

    cross_vec = cross_product(d1, d2)
    cross_norm = vector_magnitude(cross_vec)
    if cross_norm <= EPSILON:
        raise ValueError(
            "Frenet-Serret frame is undefined where curvature vanishes."
        )

    tangent = [coord / speed for coord in d1]
    binormal = [coord / cross_norm for coord in cross_vec]
    normal = cross_product(binormal, tangent)
    kappa = cross_norm / (speed * speed * speed)
    tau = dot_product(cross_vec, d3) / (cross_norm * cross_norm)

    return {
        "T": tangent,
        "N": normal,
        "B": binormal,
        "curvature": kappa,
        "torsion": tau,
    }
