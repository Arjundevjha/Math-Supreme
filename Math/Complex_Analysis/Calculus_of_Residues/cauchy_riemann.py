# Cauchy-Riemann equations, holomorphicity check, and harmonic test
"""Cauchy-Riemann equations, complex differentiability, and harmonicity."""

from typing import Callable, Tuple, Union

from Math.utils.math_utils import validate_real_number

RealNumber = Union[int, float]
ComplexInput = Union[int, float, complex]
RealField2D = Callable[[float, float], RealNumber]
ComplexFunc = Callable[[complex], ComplexInput]

MAX_COORD = 1e100


def _validate_coord(value: object, name: str) -> float:
    """Validate a finite real coordinate bounded against overflow."""
    return float(
        validate_real_number(
            value, name=name, min_value=-MAX_COORD, max_value=MAX_COORD
        )
    )


def _validate_step(step: RealNumber) -> float:
    """Validate finite-difference step size h in (0, 1]."""
    return float(
        validate_real_number(
            step, name="step", min_value=0, max_value=1.0, allow_zero=False
        )
    )


def _validate_tol(tol: RealNumber) -> float:
    """Validate non-negative tolerance in [0, 1]."""
    return float(
        validate_real_number(tol, name="tol", min_value=0, max_value=1.0)
    )


def _validate_complex_point(z: object, name: str = "z") -> Tuple[float, float]:
    """Validate a finite real or complex number and return (real, imag)."""
    if isinstance(z, bool) or not isinstance(z, (int, float, complex)):
        raise TypeError(f"{name} must be a real or complex number.")
    if isinstance(z, complex):
        return (
            _validate_coord(z.real, f"{name}.real"),
            _validate_coord(z.imag, f"{name}.imag"),
        )
    return (_validate_coord(z, name), 0.0)


def _eval_real_field(func: RealField2D, x: float, y: float, name: str) -> float:
    """Evaluate a 2D real scalar field and verify a finite real output."""
    if not callable(func):
        raise TypeError(f"{name} must be a callable accepting (x, y).")
    try:
        raw = func(x, y)
    except OverflowError as exc:
        raise ValueError(f"{name}(x, y) overflowed float range.") from exc
    return float(validate_real_number(raw, name=f"{name}(x, y)"))


def _eval_complex_func(func: ComplexFunc, z: complex) -> complex:
    """Evaluate a complex callable f(z) and verify finite real/imag parts."""
    if not callable(func):
        raise TypeError("func must be a callable accepting a complex number.")
    try:
        raw = func(z)
    except OverflowError as exc:
        raise ValueError("func(z) overflowed float range.") from exc
    re_part, im_part = _validate_complex_point(raw, name="func(z)")
    return complex(re_part, im_part)


def _partials_uv(
    u: RealField2D, v: RealField2D, x: float, y: float, step: float
) -> Tuple[float, float, float, float]:
    """Compute central-difference partials (u_x, u_y, v_x, v_y) at (x, y)."""
    two_h = 2.0 * step
    ux = (
        _eval_real_field(u, x + step, y, "u")
        - _eval_real_field(u, x - step, y, "u")
    ) / two_h
    uy = (
        _eval_real_field(u, x, y + step, "u")
        - _eval_real_field(u, x, y - step, "u")
    ) / two_h
    vx = (
        _eval_real_field(v, x + step, y, "v")
        - _eval_real_field(v, x - step, y, "v")
    ) / two_h
    vy = (
        _eval_real_field(v, x, y + step, "v")
        - _eval_real_field(v, x, y - step, "v")
    ) / two_h
    return ux, uy, vx, vy


def cauchy_riemann_residuals(
    u: RealField2D,
    v: RealField2D,
    x: RealNumber,
    y: RealNumber,
    *,
    step: RealNumber = 1e-6,
) -> Tuple[float, float]:
    """
    Compute the Cauchy-Riemann residuals (u_x - v_y, u_y + v_x) at (x, y).

    For a complex function f(x + i*y) = u(x, y) + i*v(x, y) to be complex
    differentiable at (x, y), both residuals must vanish:
        u_x = v_y   and   u_y = -v_x.

    Parameters:
    u (Callable[[float, float], Union[int, float]]): Real part u(x, y).
    v (Callable[[float, float], Union[int, float]]): Imaginary part v(x, y).
    x, y (Union[int, float]): Coordinates of the point z = x + i*y.
    step (Union[int, float]): Central-difference step size (default: 1e-6).

    Returns:
    Tuple[float, float]: (u_x - v_y, u_y + v_x).

    Examples:
    >>> r1, r2 = cauchy_riemann_residuals(
    ...     lambda x, y: x * x - y * y, lambda x, y: 2 * x * y, 1.5, -2.0
    ... )
    >>> abs(r1) < 1e-8 and abs(r2) < 1e-8
    True
    """
    vx = _validate_coord(x, "x")
    vy = _validate_coord(y, "y")
    vh = _validate_step(step)
    ux, uy, v_x, v_y = _partials_uv(u, v, vx, vy, vh)
    return (ux - v_y, uy + v_x)


def satisfies_cauchy_riemann(  # pylint: disable=too-many-arguments
    u: RealField2D,
    v: RealField2D,
    x: RealNumber,
    y: RealNumber,
    *,
    step: RealNumber = 1e-6,
    tol: RealNumber = 1e-6,
) -> bool:
    """
    Test whether f(x + i*y) = u(x, y) + i*v(x, y) satisfies Cauchy-Riemann.

    Parameters:
    u, v (Callable[[float, float], Union[int, float]]): Real/imaginary parts.
    x, y (Union[int, float]): Evaluation coordinates.
    step (Union[int, float]): Central-difference step size (default: 1e-6).
    tol (Union[int, float]): Maximum allowed residual magnitude (default: 1e-6).

    Returns:
    bool: True if |u_x - v_y| <= tol and |u_y + v_x| <= tol.

    Examples:
    >>> satisfies_cauchy_riemann(
    ...     lambda x, y: x * x - y * y, lambda x, y: 2 * x * y, 2, 3
    ... )
    True
    >>> satisfies_cauchy_riemann(lambda x, y: x, lambda x, y: -y, 1, 1)
    False
    """
    vtol = _validate_tol(tol)
    res1, res2 = cauchy_riemann_residuals(u, v, x, y, step=step)
    return abs(res1) <= vtol and abs(res2) <= vtol


def _complex_partials(
    func: ComplexFunc, x: float, y: float, step: float
) -> Tuple[complex, complex]:
    """Compute central-difference (df/dx, df/dy) for a complex callable."""
    two_h = 2.0 * step
    df_dx = (
        _eval_complex_func(func, complex(x + step, y))
        - _eval_complex_func(func, complex(x - step, y))
    ) / two_h
    df_dy = (
        _eval_complex_func(func, complex(x, y + step))
        - _eval_complex_func(func, complex(x, y - step))
    ) / two_h
    return df_dx, df_dy


def check_complex_analyticity(
    func: ComplexFunc,
    z: ComplexInput,
    *,
    step: RealNumber = 1e-6,
    tol: RealNumber = 1e-6,
) -> bool:
    """
    Check whether a complex function f(z) satisfies Cauchy-Riemann at z.

    Uses the Wirtinger condition df/dz_bar = 0, equivalent to
    df/dx + i * df/dy = 0 (i.e., u_x = v_y and u_y = -v_x).

    Parameters:
    func (Callable[[complex], ComplexInput]): Complex function f(z).
    z (Union[int, float, complex]): Evaluation point in the complex plane.
    step (Union[int, float]): Central-difference step size (default: 1e-6).
    tol (Union[int, float]): Maximum residual tolerance (default: 1e-6).

    Returns:
    bool: True if f satisfies the Cauchy-Riemann equations at z.

    Examples:
    >>> check_complex_analyticity(lambda z: z * z * z, 1 + 2j)
    True
    >>> check_complex_analyticity(lambda z: z.conjugate(), 1 + 2j)
    False
    """
    vx, vy = _validate_complex_point(z, name="z")
    vh = _validate_step(step)
    vtol = _validate_tol(tol)
    df_dx, df_dy = _complex_partials(func, vx, vy, vh)
    res1 = df_dx.real - df_dy.imag
    res2 = df_dy.real + df_dx.imag
    return abs(res1) <= vtol and abs(res2) <= vtol


def complex_derivative(
    func: ComplexFunc,
    z: ComplexInput,
    *,
    step: RealNumber = 1e-6,
    tol: RealNumber = 1e-6,
) -> complex:
    """
    Compute the complex derivative f'(z) after verifying Cauchy-Riemann at z.

    Parameters:
    func (Callable[[complex], ComplexInput]): Complex function f(z).
    z (Union[int, float, complex]): Evaluation point.
    step (Union[int, float]): Central-difference step size (default: 1e-6).
    tol (Union[int, float]): Cauchy-Riemann residual tolerance (default: 1e-6).

    Returns:
    complex: Approximate complex derivative f'(z) = df/dx.

    Examples:
    >>> d = complex_derivative(lambda z: z * z, 2 + 3j)
    >>> complex(round(d.real, 6), round(d.imag, 6))
    (4+6j)
    """
    vx, vy = _validate_complex_point(z, name="z")
    vh = _validate_step(step)
    vtol = _validate_tol(tol)
    df_dx, df_dy = _complex_partials(func, vx, vy, vh)
    res1 = df_dx.real - df_dy.imag
    res2 = df_dy.real + df_dx.imag
    if abs(res1) > vtol or abs(res2) > vtol:
        raise ValueError(
            "Function does not satisfy the Cauchy-Riemann equations at z."
        )
    return df_dx


def is_harmonic(
    u: RealField2D,
    x: RealNumber,
    y: RealNumber,
    *,
    step: RealNumber = 1e-4,
    tol: RealNumber = 1e-5,
) -> bool:
    """
    Check whether a scalar field u(x, y) is harmonic (u_xx + u_yy = 0) at (x, y).

    Parameters:
    u (Callable[[float, float], Union[int, float]]): Scalar field u(x, y).
    x, y (Union[int, float]): Evaluation coordinates.
    step (Union[int, float]): Finite-difference step size (default: 1e-4).
    tol (Union[int, float]): Maximum |u_xx + u_yy| tolerance (default: 1e-5).

    Returns:
    bool: True if |u_xx + u_yy| <= tol at (x, y).

    Examples:
    >>> is_harmonic(lambda x, y: x * x - y * y, 1.0, 2.0)
    True
    >>> is_harmonic(lambda x, y: x * x + y * y, 1.0, 2.0)
    False
    """
    vx = _validate_coord(x, "x")
    vy = _validate_coord(y, "y")
    vh = _validate_step(step)
    vtol = _validate_tol(tol)

    u0 = _eval_real_field(u, vx, vy, "u")
    laplacian = (
        _eval_real_field(u, vx + vh, vy, "u")
        + _eval_real_field(u, vx - vh, vy, "u")
        + _eval_real_field(u, vx, vy + vh, "u")
        + _eval_real_field(u, vx, vy - vh, "u")
        - 4.0 * u0
    ) / (vh * vh)
    return abs(laplacian) <= vtol
