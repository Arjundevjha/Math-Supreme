"""Set Theory package: core set operations, products, power set, Jaccard."""
# pylint: disable=invalid-name

from .union_intersection import (
    cartesian_product,
    is_subset,
    jaccard_similarity,
    power_set,
    set_complement,
    set_difference,
    set_intersection,
    set_union,
    symmetric_difference,
)

__all__ = [
    "cartesian_product",
    "is_subset",
    "jaccard_similarity",
    "power_set",
    "set_complement",
    "set_difference",
    "set_intersection",
    "set_union",
    "symmetric_difference",
]
