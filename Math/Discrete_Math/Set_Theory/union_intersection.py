"""Set theory operations: union, intersection, complement, power set, etc."""
from itertools import combinations
from typing import Any, FrozenSet, Iterable, List, Set, Tuple

MAX_SET_SIZE = 100000
MAX_POWER_SET_SIZE = 16


def _validate_set_input(collection: object, name: str) -> Set[Any]:
    """Validate an explicit set/frozenset/list/tuple and return a set copy."""
    if not isinstance(collection, (set, frozenset, list, tuple)):
        raise TypeError(
            f"{name} must be a set, frozenset, list, or tuple."
        )
    if len(collection) > MAX_SET_SIZE:
        raise ValueError(
            f"{name} exceeds maximum allowed size of {MAX_SET_SIZE}."
        )
    try:
        result = set(collection)
    except TypeError as exc:
        raise TypeError(
            f"All elements in {name} must be hashable."
        ) from exc
    if len(result) > MAX_SET_SIZE:
        raise ValueError(
            f"{name} exceeds maximum allowed size of {MAX_SET_SIZE}."
        )
    return result


def set_union(*sets: Iterable[Any]) -> Set[Any]:
    """
    Compute the union of one or more collections.

    Parameters:
    *sets (Iterable[Any]): One or more sets, frozensets, lists, or tuples.

    Returns:
    Set[Any]: Union of all input collections.

    Examples:
    >>> sorted(set_union({1, 2}, [2, 3], (3, 4)))
    [1, 2, 3, 4]
    """
    if not sets:
        raise ValueError("set_union requires at least one input collection.")
    result: Set[Any] = set()
    for idx, collection in enumerate(sets):
        result |= _validate_set_input(collection, f"sets[{idx}]")
    if len(result) > MAX_SET_SIZE:
        raise ValueError(
            f"Union result exceeds maximum allowed size of {MAX_SET_SIZE}."
        )
    return result


def set_intersection(*sets: Iterable[Any]) -> Set[Any]:
    """
    Compute the intersection of one or more collections.

    Parameters:
    *sets (Iterable[Any]): One or more sets, frozensets, lists, or tuples.

    Returns:
    Set[Any]: Intersection of all input collections.

    Examples:
    >>> sorted(set_intersection({1, 2, 3}, [2, 3, 4]))
    [2, 3]
    """
    if not sets:
        raise ValueError(
            "set_intersection requires at least one input collection."
        )
    result = _validate_set_input(sets[0], "sets[0]")
    for idx, collection in enumerate(sets[1:], start=1):
        result &= _validate_set_input(collection, f"sets[{idx}]")
    return result


def set_difference(
    set_a: Iterable[Any], set_b: Iterable[Any]
) -> Set[Any]:
    """
    Compute the set difference ``A - B`` (elements in A not in B).

    Parameters:
    set_a (Iterable[Any]): Base collection A.
    set_b (Iterable[Any]): Collection B to subtract.

    Returns:
    Set[Any]: Elements present in A and absent from B.

    Examples:
    >>> sorted(set_difference({1, 2, 3}, {2, 4}))
    [1, 3]
    """
    a_set = _validate_set_input(set_a, "set_a")
    b_set = _validate_set_input(set_b, "set_b")
    return a_set - b_set


def symmetric_difference(
    set_a: Iterable[Any], set_b: Iterable[Any]
) -> Set[Any]:
    """
    Compute the symmetric difference ``A ^ B`` (elements in exactly one set).

    Parameters:
    set_a (Iterable[Any]): First collection A.
    set_b (Iterable[Any]): Second collection B.

    Returns:
    Set[Any]: Elements in A or B, but not both.

    Examples:
    >>> sorted(symmetric_difference({1, 2, 3}, {2, 3, 4}))
    [1, 4]
    """
    a_set = _validate_set_input(set_a, "set_a")
    b_set = _validate_set_input(set_b, "set_b")
    return a_set ^ b_set


def set_complement(
    universe: Iterable[Any], subset: Iterable[Any]
) -> Set[Any]:
    """
    Compute the complement of ``subset`` relative to ``universe``.

    Parameters:
    universe (Iterable[Any]): Universal set containing ``subset``.
    subset (Iterable[Any]): Subset whose complement is requested.

    Returns:
    Set[Any]: Elements in ``universe`` that are not in ``subset``.

    Examples:
    >>> sorted(set_complement({1, 2, 3, 4}, {2, 4}))
    [1, 3]
    """
    u_set = _validate_set_input(universe, "universe")
    sub_set = _validate_set_input(subset, "subset")
    if not sub_set.issubset(u_set):
        raise ValueError("subset must be a subset of universe.")
    return u_set - sub_set


def cartesian_product(
    set_a: Iterable[Any], set_b: Iterable[Any]
) -> Set[Tuple[Any, Any]]:
    """
    Compute the Cartesian product ``A x B`` as a set of ordered pairs.

    Parameters:
    set_a (Iterable[Any]): First collection A.
    set_b (Iterable[Any]): Second collection B.

    Returns:
    Set[Tuple[Any, Any]]: Set of ``(a, b)`` tuples for ``a in A, b in B``.

    Examples:
    >>> sorted(cartesian_product({1, 2}, ("a",)))
    [(1, 'a'), (2, 'a')]
    """
    a_set = _validate_set_input(set_a, "set_a")
    b_set = _validate_set_input(set_b, "set_b")
    if len(a_set) * len(b_set) > MAX_SET_SIZE:
        raise ValueError(
            f"Cartesian product exceeds maximum size of {MAX_SET_SIZE}."
        )
    return {(elem_a, elem_b) for elem_a in a_set for elem_b in b_set}


def power_set(elements: Iterable[Any]) -> List[FrozenSet[Any]]:
    """
    Return the power set of ``elements`` ordered by subset cardinality.

    Parameters:
    elements (Iterable[Any]): Input collection (at most 16 unique items).

    Returns:
    List[FrozenSet[Any]]: List of all ``2**n`` subsets as frozensets.

    Examples:
    >>> len(power_set([1, 2, 3]))
    8
    """
    elem_set = _validate_set_input(elements, "elements")
    if len(elem_set) > MAX_POWER_SET_SIZE:
        raise ValueError(
            f"power_set input exceeds limit of {MAX_POWER_SET_SIZE} elements."
        )
    ordered = sorted(
        elem_set, key=lambda item: (type(item).__qualname__, repr(item))
    )
    subsets: List[FrozenSet[Any]] = []
    for size in range(len(ordered) + 1):
        for combo in combinations(ordered, size):
            subsets.append(frozenset(combo))
    return subsets


def is_subset(
    set_a: Iterable[Any], set_b: Iterable[Any], proper: bool = False
) -> bool:
    """
    Check whether ``set_a`` is a subset (or proper subset) of ``set_b``.

    Parameters:
    set_a (Iterable[Any]): Candidate subset A.
    set_b (Iterable[Any]): Superset candidate B.
    proper (bool): Require strict containment ``A < B`` (default: False).

    Returns:
    bool: True if containment holds, False otherwise.

    Examples:
    >>> is_subset({1, 2}, {1, 2, 3}, proper=True)
    True
    """
    if not isinstance(proper, bool):
        raise TypeError("proper must be a bool.")
    a_set = _validate_set_input(set_a, "set_a")
    b_set = _validate_set_input(set_b, "set_b")
    return a_set < b_set if proper else a_set <= b_set


def jaccard_similarity(
    set_a: Iterable[Any], set_b: Iterable[Any]
) -> float:
    """
    Compute the Jaccard similarity index ``|A & B| / |A | B|``.

    Returns ``1.0`` when both sets are empty.

    Parameters:
    set_a (Iterable[Any]): First collection A.
    set_b (Iterable[Any]): Second collection B.

    Returns:
    float: Similarity score in ``[0.0, 1.0]``.

    Examples:
    >>> jaccard_similarity({1, 2, 3}, {2, 3, 4})
    0.5
    """
    a_set = _validate_set_input(set_a, "set_a")
    b_set = _validate_set_input(set_b, "set_b")
    union_count = len(a_set | b_set)
    if union_count == 0:
        return 1.0
    return len(a_set & b_set) / union_count
