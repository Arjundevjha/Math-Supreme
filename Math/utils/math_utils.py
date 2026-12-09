"""Mathematical utilities and shared constants."""
from decimal import Decimal
from typing import Any, Callable, List, Optional, Union

# Mathematical constants
PI = 3.14159265358979323846
POS_INF = float("inf")
NEG_INF = float("-inf")


def is_finite_number(value: object) -> bool:
    """
    Check whether ``value`` is a finite ``int`` or ``float`` (not ``bool``).

    Parameters:
    value (object): Value to inspect.

    Returns:
    bool: True if ``value`` is a finite int/float, False otherwise.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return NEG_INF < value < POS_INF


def validate_real_number(
    value: object,
    name: str = "value",
    *,
    min_value: Optional[Union[int, float]] = None,
    max_value: Optional[Union[int, float]] = None,
    allow_zero: bool = True,
) -> Union[int, float]:
    """
    Validate that ``value`` is a finite real number within optional bounds.

    Parameters:
    value (object): Input to validate.
    name (str): Parameter name for error messages.
    min_value (Optional[Union[int, float]]): Inclusive lower bound.
    max_value (Optional[Union[int, float]]): Inclusive upper bound.
    allow_zero (bool): Whether zero is permitted.

    Returns:
    Union[int, float]: The validated numeric value.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, not bool or non-num.")
    if not NEG_INF < value < POS_INF:
        raise ValueError(f"{name} must be a finite number.")
    if not allow_zero and value == 0:
        raise ValueError(f"{name} cannot be zero.")
    if min_value is not None and value < min_value:
        raise ValueError(f"{name} must be >= {min_value}.")
    if max_value is not None and value > max_value:
        raise ValueError(f"{name} must be <= {max_value}.")
    return value


def validate_integer(
    value: object,
    name: str = "value",
    *,
    min_value: Optional[int] = None,
    max_value: Optional[int] = None,
) -> int:
    """
    Validate that ``value`` is an integer (excluding ``bool``) within bounds.

    Parameters:
    value (object): Input to validate.
    name (str): Parameter name for error messages.
    min_value (Optional[int]): Inclusive lower bound.
    max_value (Optional[int]): Inclusive upper bound.

    Returns:
    int: The validated integer.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    if min_value is not None and value < min_value:
        raise ValueError(f"{name} must be >= {min_value}.")
    if max_value is not None and value > max_value:
        raise ValueError(f"{name} must be <= {max_value}.")
    return value


def validate_numeric_sequence(
    values: object,
    name: str = "values",
    *,
    min_length: int = 1,
    max_length: Optional[int] = None,
) -> List[Union[int, float]]:
    """
    Validate a list/tuple of finite real numbers and return a copy as a list.

    Parameters:
    values (object): Sequence of numeric values to validate.
    name (str): Parameter name for error messages.
    min_length (int): Minimum required sequence length.
    max_length (Optional[int]): Maximum permitted sequence length.

    Returns:
    List[Union[int, float]]: Validated list of finite numbers.
    """
    if not isinstance(values, (list, tuple)):
        raise TypeError(f"{name} must be a list or tuple.")
    if len(values) < min_length:
        raise ValueError(f"{name} must contain at least {min_length} item(s).")
    if max_length is not None and len(values) > max_length:
        raise ValueError(
            f"{name} length exceeds maximum allowed limit of {max_length}."
        )
    validated: List[Union[int, float]] = []
    for idx, item in enumerate(values):
        validated.append(validate_real_number(item, name=f"{name}[{idx}]"))
    return validated


def evaluate_real_callable(
    func: Callable[[Any], object],
    arg: object,
    name: str = "func(x)",
) -> float:
    """
    Evaluate ``func(arg)`` and validate a finite real numeric result.

    Parameters:
    func (Callable[[Any], object]): Callable accepting ``arg``.
    arg (object): Argument passed to ``func``.
    name (str): Label for error messages (default: 'func(x)').

    Returns:
    float: Validated finite floating-point return value.
    """
    try:
        raw = func(arg)
    except OverflowError as exc:
        raise ValueError(f"{name} overflowed float range.") from exc
    return float(validate_real_number(raw, name=name))


def _product_tree(start: int, end: int) -> int:
    """
    Helper function to perform tree multiplication of range [start, end].

    Parameters:
    start (int): Start of range (inclusive).
    end (int): End of range (inclusive).

    Returns:
    int: Product of integers from start to end.
    """
    if start > end:
        return 1
    # Optimization: Base case threshold end - start <= 16 uses an iterative loop
    # to avoid thousands of recursive call stack frames while preserving divide-and-conquer
    # tree multiplication for larger ranges.
    if end - start <= 16:
        product = 1
        for i in range(start, end + 1):
            product *= i
        return product
    mid = (start + end) // 2
    return _product_tree(start, mid) * _product_tree(mid + 1, end)


def factorial(n: int) -> int:
    """
    Calculate the factorial of a number.

    Parameters:
    n (int): The number to calculate factorial for.

    Returns:
    int: The factorial of n (n!).
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n > 100000:
        raise ValueError("Input exceeds maximum allowed limit of 100000.")
    if n in (0, 1):
        return 1

    # Optimization: Use divide-and-conquer (binary split tree multiplication).
    # Multiplying numbers of balanced bit length leverages Python's big-int
    # Karatsuba multiplication, significantly faster than linear iterative loops for large n.
    return _product_tree(2, n)


def factorial_decimal(n: int) -> Decimal:
    """
    Calculate factorial as a Decimal for high precision.

    Parameters:
    n (int): The number to calculate factorial for.

    Returns:
    Decimal: The factorial of n as a Decimal.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input must be an integer.")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n > 100000:
        raise ValueError("Input exceeds maximum allowed limit of 100000.")

    result = Decimal(1)
    for i in range(1, n + 1):
        result *= i
    return result


def format_polynomial(
    coefficients: List[Union[int, float]], powers: List[Union[int, float]]
) -> str:
    """
    Format a polynomial as a string.

    Parameters:
    coefficients (List[Union[int, float]]): List of coefficients.
    powers (List[Union[int, float]]): List of powers.

    Returns:
    str: String representation of the polynomial.
    """
    terms = []
    for coeff, power in zip(coefficients, powers):
        term = f"{coeff}x^{int(power)}"
        terms.append(term)
    return " + ".join(terms)
