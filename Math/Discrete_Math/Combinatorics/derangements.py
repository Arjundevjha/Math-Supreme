# Subfactorial / derangements calculation (!n)
"""Calculate the number of derangements (!n) of n items."""

MAX_DERANGEMENT_N = 10000


def derangements(n: int) -> int:
    """
    Calculate the number of derangements (!n) of a set of n elements,
    i.e., permutations with no fixed points.

    Parameters:
    n (int): Non-negative integer count of elements (0 <= n <= 10000).

    Returns:
    int: Number of derangements !n.

    Examples:
    >>> [derangements(i) for i in range(6)]
    [1, 0, 1, 2, 9, 44]
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n > MAX_DERANGEMENT_N:
        raise ValueError(
            f"n exceeds maximum limit of {MAX_DERANGEMENT_N}."
        )

    if n == 0:
        return 1
    if n == 1:
        return 0

    prev2 = 1
    prev1 = 0
    for k in range(2, n + 1):
        curr = (k - 1) * (prev1 + prev2)
        prev2, prev1 = prev1, curr
    return prev1
