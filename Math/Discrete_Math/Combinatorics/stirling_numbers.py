# Stirling numbers of the first and second kind
"""Compute unsigned Stirling numbers of the first and second kind."""

MAX_STIRLING_N = 1000


def _validate_stirling_args(n: int, k: int) -> None:
    """Validate integer arguments (n, k) for Stirling numbers."""
    if (
        isinstance(n, bool)
        or isinstance(k, bool)
        or not isinstance(n, int)
        or not isinstance(k, int)
    ):
        raise TypeError("n and k must be integers.")
    if n < 0 or k < 0:
        raise ValueError("n and k must be non-negative.")
    if n > MAX_STIRLING_N:
        raise ValueError(f"n exceeds maximum limit of {MAX_STIRLING_N}.")


def stirling_first_kind(n: int, k: int) -> int:
    """
    Compute the unsigned Stirling number of the first kind c(n, k),
    counting permutations of n elements with k disjoint cycles.

    Parameters:
    n (int): Number of elements (0 <= n <= 1000).
    k (int): Number of cycles (k >= 0).

    Returns:
    int: Unsigned Stirling number of the first kind c(n, k).

    Examples:
    >>> stirling_first_kind(4, 2)
    11
    """
    _validate_stirling_args(n, k)
    if k > n:
        return 0
    if n == 0 and k == 0:
        return 1
    if k == 0:
        return 0

    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        upper = min(i, k)
        for j in range(upper, 0, -1):
            dp[j] = dp[j - 1] + (i - 1) * dp[j]
        dp[0] = 0
    return dp[k]


def stirling_second_kind(n: int, k: int) -> int:
    """
    Compute the Stirling number of the second kind S(n, k), counting ways
    to partition a set of n labelled objects into k non-empty subsets.

    Parameters:
    n (int): Number of elements (0 <= n <= 1000).
    k (int): Number of non-empty subsets (k >= 0).

    Returns:
    int: Stirling number of the second kind S(n, k).

    Examples:
    >>> stirling_second_kind(4, 2)
    7
    """
    _validate_stirling_args(n, k)
    if k > n:
        return 0
    if n == 0 and k == 0:
        return 1
    if k == 0:
        return 0

    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        upper = min(i, k)
        for j in range(upper, 0, -1):
            dp[j] = j * dp[j] + dp[j - 1]
        dp[0] = 0
    return dp[k]
