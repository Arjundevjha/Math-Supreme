# Hamming distance for sequences and non-negative integers
"""Hamming distance for equal-length sequences and binary integers."""
from typing import Any, Sequence, Union

MAX_SEQ_LEN = 1000000
MAX_INT_BOUND = 10**100


def hamming_distance(
    seq_a: Union[str, Sequence[Any]], seq_b: Union[str, Sequence[Any]]
) -> int:
    """
    Compute the Hamming distance (number of differing positions) between
    two equal-length strings, lists, or tuples.

    Parameters:
    seq_a (Union[str, Sequence[Any]]): First sequence.
    seq_b (Union[str, Sequence[Any]]): Second sequence of equal length.

    Returns:
    int: Number of positions where seq_a and seq_b differ.

    Examples:
    >>> hamming_distance("karolin", "kathrin")
    3
    """
    if not isinstance(seq_a, (str, list, tuple)) or not isinstance(
        seq_b, (str, list, tuple)
    ):
        raise TypeError("Inputs must be strings, lists, or tuples.")
    if len(seq_a) != len(seq_b):
        raise ValueError("Sequences must have equal length.")
    if len(seq_a) > MAX_SEQ_LEN:
        raise ValueError(
            f"Sequence length exceeds maximum limit of {MAX_SEQ_LEN}."
        )

    return sum(1 for a, b in zip(seq_a, seq_b) if a != b)


def hamming_distance_int(a: int, b: int) -> int:
    """
    Compute the binary Hamming distance between two non-negative integers.

    Parameters:
    a (int): First non-negative integer.
    b (int): Second non-negative integer.

    Returns:
    int: Number of differing bits in binary representations of a and b.

    Examples:
    >>> hamming_distance_int(1, 4)
    2
    """
    if (
        isinstance(a, bool)
        or isinstance(b, bool)
        or not isinstance(a, int)
        or not isinstance(b, int)
    ):
        raise TypeError("a and b must be integers.")
    if a < 0 or b < 0:
        raise ValueError("a and b must be non-negative integers.")
    if a > MAX_INT_BOUND or b > MAX_INT_BOUND:
        raise ValueError("Inputs exceed maximum limit of 10^100.")

    xor_val = a ^ b
    count = 0
    while xor_val:
        xor_val &= xor_val - 1
        count += 1
    return count
