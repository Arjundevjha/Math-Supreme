"""Tests for Euclid's algorithm, educational RSA, and Diffie-Hellman."""
import pytest

from Math.Discrete_Math.Cryptography_Basics import (
    compute_public_key,
    compute_shared_secret,
    diffie_hellman_exchange,
    generate_keypair,
    generate_keypair_from_primes,
    generate_private_key,
    rsa_decrypt_int,
    rsa_decrypt_text,
    rsa_encrypt_int,
    rsa_encrypt_text,
    validate_dh_parameters,
)
from Math.Discrete_Math.Number_Theory.Modulo_Arithmetic import (
    are_coprime,
    euclids_gcd,
    euclids_steps,
)


class TestEuclidsAlgorithm:
    """Tests for euclids_gcd, euclids_steps, and are_coprime."""

    def test_gcd_basic_and_zero_cases(self) -> None:
        assert euclids_gcd(48, 18) == 6
        assert euclids_gcd(101, 103) == 1
        assert euclids_gcd(-48, 18) == 6
        assert euclids_gcd(-48, -18) == 6
        assert euclids_gcd(0, 15) == 15
        assert euclids_gcd(15, 0) == 15
        assert euclids_gcd(0, 0) == 0

    def test_steps_trace_invariants(self) -> None:
        steps = euclids_steps(252, 105)
        assert steps == [
            (252, 105, 2, 42),
            (105, 42, 2, 21),
            (42, 21, 2, 0),
        ]
        for dividend, divisor, quotient, remainder in steps:
            assert dividend == divisor * quotient + remainder
            assert 0 <= remainder < divisor
        assert steps[-1][3] == 0
        assert steps[-1][1] == euclids_gcd(252, 105)

        assert euclids_steps(-252, -105) == steps
        assert euclids_steps(42, 0) == []

    def test_are_coprime(self) -> None:
        assert are_coprime(14, 15) is True
        assert are_coprime(14, 21) is False
        assert are_coprime(1, 0) is True
        assert are_coprime(-9, 28) is True
        assert are_coprime(0, 0) is False

    def test_validation_errors(self) -> None:
        with pytest.raises(TypeError):
            euclids_gcd(True, 5)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            euclids_steps(10, 2.5)  # type: ignore[arg-type]
        with pytest.raises(ValueError):
            euclids_gcd(10**101, 5)
        with pytest.raises(ValueError):
            are_coprime(5, -(10**101))


class TestRSAEncryption:
    """Tests for pure-Python educational RSA utilities."""

    def test_classic_deterministic_vector(self) -> None:
        pub, priv = generate_keypair_from_primes(61, 53, e=17)
        assert pub == (17, 3233)
        assert priv == (2753, 3233)
        cipher = rsa_encrypt_int(65, pub)
        assert cipher == 2790
        assert rsa_decrypt_int(cipher, priv) == 65

    def test_default_exponent_selection(self) -> None:
        # Small phi <= 65537 selects smallest odd coprime >= 3
        pub_small, priv_small = generate_keypair_from_primes(61, 53)
        assert pub_small[0] == 7
        msg = 42
        assert rsa_decrypt_int(rsa_encrypt_int(msg, pub_small), priv_small) == msg

        # Large phi > 65537 defaults to 65537 when coprime
        pub_large, priv_large = generate_keypair_from_primes(257, 331)
        assert pub_large[0] == 65537
        assert rsa_decrypt_int(
            rsa_encrypt_int(12345, pub_large), priv_large
        ) == 12345

    def test_generate_keypair_and_text_roundtrip(self) -> None:
        pub, priv = generate_keypair(bit_length=32)
        assert pub[1] == priv[1]
        assert pub[1] > 255
        assert rsa_decrypt_int(rsa_encrypt_int(1234, pub), priv) == 1234

        for text in ("", "Hello, Math-Supreme!", "π≈3.14 & ∑"):
            blocks = rsa_encrypt_text(text, pub)
            assert rsa_decrypt_text(blocks, priv) == text

    def test_rsa_validation_errors(self) -> None:
        with pytest.raises(ValueError):
            generate_keypair_from_primes(15, 53)  # non-prime p
        with pytest.raises(ValueError):
            generate_keypair_from_primes(61, 51)  # non-prime q
        with pytest.raises(ValueError):
            generate_keypair_from_primes(61, 61)  # equal primes
        with pytest.raises(ValueError):
            generate_keypair_from_primes(61, 53, e=6)  # not coprime to 3120
        with pytest.raises(TypeError):
            generate_keypair_from_primes(True, 53)  # type: ignore[arg-type]
        with pytest.raises(ValueError):
            generate_keypair(bit_length=12)
        with pytest.raises(ValueError):
            generate_keypair(bit_length=256)

        pub, priv = generate_keypair_from_primes(61, 53, e=17)
        with pytest.raises(ValueError):
            rsa_encrypt_int(-1, pub)
        with pytest.raises(ValueError):
            rsa_encrypt_int(3233, pub)
        with pytest.raises(TypeError):
            rsa_decrypt_int(True, priv)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            rsa_encrypt_text(123, pub)  # type: ignore[arg-type]


class TestDiffieHellman:
    """Tests for pure-Python educational Diffie-Hellman exchange."""

    def test_classic_vector(self) -> None:
        assert validate_dh_parameters(23, 5) == (23, 5)
        alice_pub = compute_public_key(6, 23, 5)
        bob_pub = compute_public_key(15, 23, 5)
        assert alice_pub == 8
        assert bob_pub == 19
        assert compute_shared_secret(bob_pub, 6, 23) == 2
        assert compute_shared_secret(alice_pub, 15, 23) == 2

        summary = diffie_hellman_exchange(
            23, 5, alice_private=6, bob_private=15
        )
        assert summary == {
            "p": 23,
            "g": 5,
            "alice_private": 6,
            "bob_private": 15,
            "alice_public": 8,
            "bob_public": 19,
            "alice_shared": 2,
            "bob_shared": 2,
            "shared_secret": 2,
        }

    def test_random_exchange_agreement(self) -> None:
        priv = generate_private_key(2089)
        assert 2 <= priv <= 2087
        summary = diffie_hellman_exchange(2089, 2)
        assert 2 <= summary["alice_private"] <= 2087
        assert 2 <= summary["bob_private"] <= 2087
        assert summary["alice_shared"] == summary["bob_shared"]
        assert summary["shared_secret"] == summary["alice_shared"]

    def test_non_primitive_root_never_yields_trivial_public_key(self) -> None:
        for p_val, g_val in ((2089, 2), (17, 2)):
            for _ in range(50):
                summary = diffie_hellman_exchange(p_val, g_val)
                assert summary["alice_public"] >= 2
                assert summary["bob_public"] >= 2
                assert summary["alice_shared"] == summary["bob_shared"]

    def test_diffie_hellman_validation_errors(self) -> None:
        with pytest.raises(ValueError):
            validate_dh_parameters(21, 5)  # composite p
        with pytest.raises(ValueError):
            validate_dh_parameters(3, 2)  # p < 5
        with pytest.raises(ValueError):
            validate_dh_parameters(23, 1)  # g < 2
        with pytest.raises(ValueError):
            validate_dh_parameters(23, 23)  # g >= p
        with pytest.raises(TypeError):
            validate_dh_parameters(True, 5)  # type: ignore[arg-type]

        for bad_pub in (0, 1, 23):
            with pytest.raises(ValueError):
                compute_shared_secret(bad_pub, 6, 23)
        with pytest.raises(TypeError):
            compute_shared_secret("8", 6, 23)  # type: ignore[arg-type]
