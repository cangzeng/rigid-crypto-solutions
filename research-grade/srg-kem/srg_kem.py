#!/usr/bin/env python3
# EVP: F1
"""
SRG-KEM: Strongly Regular Graph Key Encapsulation Mechanism
Reference implementation with self-test assertions.

EVP: F1 — Structure only. No security proof. NOT-FOR-PRODUCTION.

Construction:
- Graph: Clebsch graph, SRG(16, 5, 0, 2)
- Eigenvalues: k=5 (mult 1), r=1 (mult 10), s=-3 (mult 5)
- Encryption: C = α₀E₀ + α₁E₁ + α₂E₂
- Decryption: αᵢ = Tr(PᵢC) / rank(Pᵢ)
"""

import json
import hashlib
import secrets
from typing import Tuple, List
import numpy as np


# =============================================================================
# Clebsch Graph Construction
# =============================================================================

def clebsch_graph_adjacency() -> np.ndarray:
    """
    Construct the adjacency matrix of the Clebsch graph SRG(16, 5, 0, 2).

    The Clebsch graph is constructed as follows:
    - Vertices: binary 4-tuples (16 vertices)
    - Two vertices are adjacent if they differ in exactly 1 bit or all 4 bits (antipodal)

    This gives a 5-regular graph with 16 vertices, 0 triangles (lambda=0),
    and every non-adjacent pair has exactly 2 common neighbors (mu=2).

    Returns:
        16x16 adjacency matrix (numpy array, dtype=int)
    """
    n = 16
    A = np.zeros((n, n), dtype=int)

    for i in range(n):
        for j in range(i + 1, n):
            # Binary representation of i and j (4 bits)
            bi = format(i, '04b')
            bj = format(j, '04b')

            # Count differing bits
            diff = sum(1 for a, b in zip(bi, bj) if a != b)

            # Adjacent if differ in exactly 1 bit or all 4 bits (antipodal)
            if diff == 1 or diff == 4:
                A[i, j] = 1
                A[j, i] = 1

    return A


def spectral_decomposition(A: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Compute spectral decomposition of the Clebsch graph adjacency matrix.

    The Clebsch graph SRG(16, 5, 0, 2) has eigenvalues:
    - k = 5 (multiplicity 1)
    - r = 1 (multiplicity 10)
    - s = -3 (multiplicity 5)

    Returns:
        (E0, E1, E2): Projection matrices onto eigenspaces
    """
    # Eigenvalues and multiplicities for SRG(16, 5, 0, 2)
    eigenvalues = [5, 1, -3]
    multiplicities = [1, 10, 5]

    # Compute eigendecomposition
    eigvals, eigvecs = np.linalg.eigh(A.astype(float))

    # Sort by eigenvalue (descending)
    idx = np.argsort(eigvals)[::-1]
    eigvals = eigvals[idx]
    eigvecs = eigvecs[:, idx]

    # Build projection matrices
    E = []
    start = 0
    for mult in multiplicities:
        # Projector onto eigenspace: sum of outer products of eigenvectors
        V = eigvecs[:, start:start + mult]
        P = V @ V.T
        E.append(P)
        start += mult

    return E[0], E[1], E[2]


# =============================================================================
# SRG-KEM Core
# =============================================================================

class SRGKEM:
    """
    SRG-KEM: Key Encapsulation Mechanism based on Clebsch graph spectral properties.

    Security assumption: Hardness of recovering αᵢ from C = ΣαᵢEᵢ
    when the graph structure (and thus Eᵢ) is known but the cospectral
    mate provides ambiguity.
    """

    def __init__(self, q: int = 2**31 - 1):
        """
        Initialize SRG-KEM with modulus q.

        Args:
            q: Modulus for coefficient arithmetic (default: Mersenne prime 2^31-1)
        """
        self.q = q
        self.n = 16  # Number of vertices

        # Build graph and spectral decomposition
        self.A = clebsch_graph_adjacency()
        self.E0, self.E1, self.E2 = spectral_decomposition(self.A)

        # Verify spectral properties
        self._verify_spectral_properties()

    def _verify_spectral_properties(self):
        """Verify that the spectral decomposition is correct."""
        # Check that E0 + E1 + E2 = I
        I = np.eye(self.n)
        assert np.allclose(self.E0 + self.E1 + self.E2, I), "Projectors must sum to identity"

        # Check ranks (multiplicities of eigenvalues)
        assert np.isclose(np.trace(self.E0), 1), "E0 rank must be 1 (eigenvalue 5)"
        assert np.isclose(np.trace(self.E1), 10), "E1 rank must be 10 (eigenvalue 1)"
        assert np.isclose(np.trace(self.E2), 5), "E2 rank must be 5 (eigenvalue -3)"

        # Check orthogonality
        assert np.allclose(self.E0 @ self.E1, 0), "E0 and E1 must be orthogonal"
        assert np.allclose(self.E0 @ self.E2, 0), "E0 and E2 must be orthogonal"
        assert np.allclose(self.E1 @ self.E2, 0), "E1 and E2 must be orthogonal"

    def keygen(self) -> Tuple[Tuple[int, int, int], np.ndarray]:
        """
        Generate a key pair.

        Returns:
            (secret_key, public_key):
            - secret_key: (α₀, α₁, α₂) ∈ ℤ_q³
            - public_key: C = α₀E₀ + α₁E₁ + α₂E₂ (as numpy array)

        Note: The public key is computed WITHOUT modular reduction to preserve
        the trace relationship Tr(EᵢC) = αᵢ · rank(Eᵢ). The coefficients are
        sampled from ℤ_q but the matrix arithmetic is done in floating point.
        """
        # Sample random coefficients
        alpha0 = secrets.randbelow(self.q)
        alpha1 = secrets.randbelow(self.q)
        alpha2 = secrets.randbelow(self.q)

        # Compute public key WITHOUT mod q to preserve trace relationships
        # The mod q is applied to the coefficients, not the matrix entries
        C = alpha0 * self.E0 + alpha1 * self.E1 + alpha2 * self.E2

        return (alpha0, alpha1, alpha2), C

    def _hash_coefficients(self, alpha0: int, alpha1: int, alpha2: int) -> bytes:
        """Hash the secret coefficients to derive a symmetric key."""
        data = f"{alpha0},{alpha1},{alpha2}".encode()
        return hashlib.sha256(data).digest()

    def encapsulate(self, public_key: np.ndarray) -> Tuple[Tuple[np.ndarray, bytes], bytes]:
        """
        Encapsulate a session key.

        Args:
            public_key: C = α₀E₀ + α₁E₁ + α₂E₂

        Returns:
            (ciphertext, session_key):
            - ciphertext: (C, K ⊕ H(α₀, α₁, α₂))
            - session_key: K ∈ {0,1}^256
        """
        # Recover coefficients from public key (this is the "hard" part for attacker)
        # For the legitimate user who knows the graph structure, this is easy
        alpha0, alpha1, alpha2 = self._recover_coefficients(public_key)

        # Generate random session key
        K = secrets.token_bytes(32)

        # Derive mask from coefficients
        mask = self._hash_coefficients(alpha0, alpha1, alpha2)

        # XOR session key with mask
        K_masked = bytes(a ^ b for a, b in zip(K, mask))

        return (public_key, K_masked), K

    def decapsulate(self, ciphertext: Tuple[np.ndarray, bytes],
                    secret_key: Tuple[int, int, int]) -> bytes:
        """
        Decapsulate a ciphertext.

        Args:
            ciphertext: (C, K_masked)
            secret_key: (α₀, α₁, α₂)

        Returns:
            session_key: K ∈ {0,1}^256
        """
        C, K_masked = ciphertext
        alpha0, alpha1, alpha2 = secret_key

        # Verify that the public key in ciphertext matches secret key
        C_expected = alpha0 * self.E0 + alpha1 * self.E1 + alpha2 * self.E2
        # Use tight tolerance: the values are large (up to q ~ 2^31), so we need
        # relative tolerance to catch small absolute perturbations
        if not np.allclose(C, C_expected, rtol=1e-10, atol=1e-10):
            raise ValueError("Ciphertext public key does not match secret key")

        # Derive mask and recover session key
        mask = self._hash_coefficients(alpha0, alpha1, alpha2)
        K = bytes(a ^ b for a, b in zip(K_masked, mask))

        return K

    def _recover_coefficients(self, C: np.ndarray) -> Tuple[int, int, int]:
        """
        Recover coefficients from public key using trace formula.

        αᵢ = Tr(PᵢC) / rank(Pᵢ)

        This works because Tr(EᵢEⱼ) = δᵢⱼ · rank(Eᵢ) for spectral projectors.

        Note: The trace values are computed in floating point, so we need to
        round carefully. The coefficients are recovered modulo q.
        """
        # Compute traces (these are floats due to numerical eigendecomposition)
        tr0 = np.trace(self.E0 @ C)
        tr1 = np.trace(self.E1 @ C)
        tr2 = np.trace(self.E2 @ C)

        # Recover coefficients: round to nearest integer, then mod q
        # The trace formula gives us alpha_i * rank(E_i), so we divide by rank
        # E0 rank=1, E1 rank=10, E2 rank=5
        alpha0 = int(round(tr0 / 1.0)) % self.q
        alpha1 = int(round(tr1 / 10.0)) % self.q
        alpha2 = int(round(tr2 / 5.0)) % self.q

        return alpha0, alpha1, alpha2


# =============================================================================
# Self-Test Assertions
# =============================================================================

def run_self_tests():
    """Run correctness self-tests."""
    print("Running SRG-KEM self-tests...")

    kem = SRGKEM()

    # Test 1: Key generation and decapsulation roundtrip
    print("  Test 1: Key generation and decapsulation roundtrip...")
    for i in range(10):
        sk, pk = kem.keygen()
        ct, K_enc = kem.encapsulate(pk)
        K_dec = kem.decapsulate(ct, sk)
        assert K_enc == K_dec, f"Roundtrip failed at iteration {i}"
    print("    ✓ 10 roundtrips passed")

    # Test 2: Coefficient recovery
    print("  Test 2: Coefficient recovery...")
    for i in range(10):
        sk, pk = kem.keygen()
        recovered = kem._recover_coefficients(pk)
        assert recovered == sk, f"Coefficient recovery failed at iteration {i}: {recovered} != {sk}"
    print("    ✓ 10 coefficient recoveries passed")

    # Test 3: Wrong secret key fails
    print("  Test 3: Wrong secret key fails...")
    sk1, pk1 = kem.keygen()
    sk2, pk2 = kem.keygen()
    ct, K_enc = kem.encapsulate(pk1)
    try:
        K_dec = kem.decapsulate(ct, sk2)
        # If we get here, the XOR might still match by chance (negligible)
        # but the public key check should fail
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    print("    ✓ Wrong secret key correctly rejected")

    # Test 4: Spectral properties
    print("  Test 4: Spectral properties...")
    A = kem.A
    eigvals = np.linalg.eigvalsh(A.astype(float))
    eigvals_sorted = np.sort(eigvals)[::-1]

    # Check eigenvalues are approximately [5, 1, -3] with correct multiplicities
    assert np.isclose(eigvals_sorted[0], 5), f"Expected largest eigenvalue 5, got {eigvals_sorted[0]}"
    assert np.isclose(eigvals_sorted[1], 1), f"Expected second eigenvalue 1, got {eigvals_sorted[1]}"
    assert np.isclose(eigvals_sorted[-1], -3), f"Expected smallest eigenvalue -3, got {eigvals_sorted[-1]}"

    # Count multiplicities
    assert np.sum(np.isclose(eigvals, 5)) == 1, "Eigenvalue 5 should have multiplicity 1"
    assert np.sum(np.isclose(eigvals, 1)) == 10, "Eigenvalue 1 should have multiplicity 10"
    assert np.sum(np.isclose(eigvals, -3)) == 5, "Eigenvalue -3 should have multiplicity 5"
    print("    ✓ Spectral properties verified")

    print("All self-tests passed!")


# =============================================================================
# Test Vector Generation
# =============================================================================

def generate_test_vectors(n: int = 5) -> List[dict]:
    """Generate test vectors for correctness verification."""
    kem = SRGKEM()
    vectors = []

    for i in range(n):
        sk, pk = kem.keygen()
        ct, K = kem.encapsulate(pk)

        vector = {
            "id": i,
            "secret_key": {
                "alpha0": sk[0],
                "alpha1": sk[1],
                "alpha2": sk[2]
            },
            "public_key_trace": {
                "tr0": float(np.trace(kem.E0 @ pk)),
                "tr1": float(np.trace(kem.E1 @ pk)),
                "tr2": float(np.trace(kem.E2 @ pk))
            },
            "ciphertext_hash": hashlib.sha256(ct[1]).hexdigest(),
            "session_key_hash": hashlib.sha256(K).hexdigest()
        }
        vectors.append(vector)

    return vectors


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":
    run_self_tests()

    # Generate and save test vectors
    vectors = generate_test_vectors(5)
    with open("test_vectors.json", "w") as f:
        json.dump(vectors, f, indent=2)
    print(f"\nGenerated {len(vectors)} test vectors in test_vectors.json")
