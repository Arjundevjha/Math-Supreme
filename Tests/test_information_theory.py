"""Unit tests for Information Theory: Shannon entropy, KL, and Hamming."""
import pytest

from Math.Information_Theory.Entropy_and_Metrics.hamming_distance import (
    hamming_distance,
    hamming_distance_int,
)
from Math.Information_Theory.Entropy_and_Metrics.kl_divergence import (
    kl_divergence,
)
from Math.Information_Theory.Entropy_and_Metrics.shannon_entropy import (
    natural_log,
    shannon_entropy,
)


def test_natural_log_and_shannon_entropy():
    assert natural_log(1.0) == 0.0
    assert natural_log(2.0) == pytest.approx(0.6931471805599453, abs=1e-12)
    assert shannon_entropy([0.5, 0.5]) == pytest.approx(1.0, abs=1e-12)
    assert shannon_entropy([0.25, 0.25, 0.25, 0.25]) == pytest.approx(
        2.0, abs=1e-12
    )
    assert shannon_entropy([1.0, 0.0]) == 0.0
    assert shannon_entropy([0.1, 0.9], base=10.0) == pytest.approx(
        0.14118174150460758, abs=1e-9
    )

    with pytest.raises(ValueError):
        shannon_entropy([0.4, 0.4])
    with pytest.raises(ValueError):
        shannon_entropy([0.5, 0.5], base=1.0)
    with pytest.raises(TypeError):
        natural_log(True)


def test_kl_divergence():
    assert kl_divergence([0.5, 0.5], [0.5, 0.5]) == 0.0
    # P = [0.5, 0.5], Q = [0.25, 0.75] => 0.5*log2(2) + 0.5*log2(2/3)
    expected = 0.5 * 1.0 + 0.5 * (-0.5849625007211562)
    assert kl_divergence([0.5, 0.5], [0.25, 0.75]) == pytest.approx(
        expected, abs=1e-9
    )

    with pytest.raises(ValueError):
        kl_divergence([0.5, 0.5], [1.0, 0.0])
    with pytest.raises(ValueError):
        kl_divergence([0.5, 0.5], [0.5])


def test_hamming_distance():
    assert hamming_distance("karolin", "kathrin") == 3
    assert hamming_distance([1, 0, 1, 1], [1, 1, 1, 0]) == 2
    assert hamming_distance_int(1, 4) == 2
    assert hamming_distance_int(7, 7) == 0

    with pytest.raises(ValueError):
        hamming_distance("abc", "ab")
    with pytest.raises(ValueError):
        hamming_distance_int(-1, 2)
    with pytest.raises(TypeError):
        hamming_distance_int(True, 1)
