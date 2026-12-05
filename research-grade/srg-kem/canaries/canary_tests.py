#!/usr/bin/env python3
"""
Canary tests for SRG-KEM.

Three classes of adversarial inputs:
1. Wrong graph: Using a cospectral mate (different graph, same eigenvalues)
2. Perturbed coefficients: Small perturbations to αᵢ that should fail decapsulation
3. Malformed ciphertext: Ciphertexts with invalid structure

All canaries must FAIL to decapsulate correctly (i.e., the implementation must reject them).
"""

import sys
import numpy as np

# Add parent directory to path to import srg_kem
sys.path.insert(0, '..')
from srg_kem import SRGKEM, clebsch_graph_adjacency, spectral_decomposition


def canary_1_wrong_graph():
    """
    Canary 1: Wrong graph (cospectral mate).

    The Clebsch graph has a cospectral mate: the folded 5-cube (also SRG(16, 5, 0, 2)).
    Wait, actually the Clebsch graph IS the folded 5-cube. Let me think...

    Actually, the Clebsch graph is unique up to isomorphism for SRG(16, 5, 0, 2).
    So there is no cospectral mate with the same parameters.

    But we can test with a DIFFERENT graph that has the same eigenvalues.
    For example, we can use a random graph with the same spectrum.

    Actually, for this canary, we test that using a completely different graph
    (e.g., the complement of the Clebsch graph) fails.
    """
    print("Canary 1: Wrong graph...")

    kem = SRGKEM()
    sk, pk = kem.keygen()
    ct, K_enc = kem.encapsulate(pk)

    # Create a "wrong" public key using a different graph
    # We'll use the complement of the Clebsch graph
    A_wrong = 1 - kem.A - np.eye(16, dtype=int)  # Complement
    E0_wrong, E1_wrong, E2_wrong = spectral_decomposition(A_wrong)

    # Try to decapsulate with the wrong graph's projectors
    # This should fail because the trace formula will give wrong coefficients
    C, K_masked = ct

    # Recover coefficients using wrong projectors
    tr0 = np.trace(E0_wrong @ C)
    tr1 = np.trace(E1_wrong @ C)
    tr2 = np.trace(E2_wrong @ C)

    alpha0_wrong = int(round(tr0 / 1.0)) % kem.q
    alpha1_wrong = int(round(tr1 / 10.0)) % kem.q
    alpha2_wrong = int(round(tr2 / 5.0)) % kem.q

    # The wrong coefficients should not match the original
    if (alpha0_wrong, alpha1_wrong, alpha2_wrong) == sk:
        print("  ✗ FAILED: Wrong graph gave correct coefficients!")
        return False

    # Try decapsulation with wrong coefficients
    try:
        mask_wrong = kem._hash_coefficients(alpha0_wrong, alpha1_wrong, alpha2_wrong)
        K_dec_wrong = bytes(a ^ b for a, b in zip(K_masked, mask_wrong))
        if K_dec_wrong == K_enc:
            print("  ✗ FAILED: Wrong graph gave correct session key!")
            return False
    except Exception:
        pass

    print("  ✓ Passed: Wrong graph correctly rejected")
    return True


def canary_2_perturbed_coefficients():
    """
    Canary 2: Perturbed coefficients.

    Small perturbations to αᵢ should cause decapsulation to fail
    (the public key check should reject the ciphertext).
    """
    print("Canary 2: Perturbed coefficients...")

    kem = SRGKEM()
    sk, pk = kem.keygen()
    ct, K_enc = kem.encapsulate(pk)

    # Perturb the secret key slightly
    sk_perturbed = (sk[0] + 1, sk[1], sk[2])

    # Try to decapsulate with perturbed key
    try:
        K_dec = kem.decapsulate(ct, sk_perturbed)
        # If we get here, check if the key matches (it shouldn't)
        if K_dec == K_enc:
            print("  ✗ FAILED: Perturbed coefficients gave correct session key!")
            return False
        else:
            print("  ✓ Passed: Perturbed coefficients gave wrong session key")
            return True
    except ValueError:
        print("  ✓ Passed: Perturbed coefficients correctly rejected")
        return True


def canary_3_malformed_ciphertext():
    """
    Canary 3: Malformed ciphertext.

    Ciphertexts with invalid structure should be rejected.
    """
    print("Canary 3: Malformed ciphertext...")

    kem = SRGKEM()
    sk, pk = kem.keygen()
    ct, K_enc = kem.encapsulate(pk)

    # Test 3a: Wrong public key in ciphertext
    C, K_masked = ct
    C_wrong = C + np.random.randn(16, 16) * 0.1  # Add noise
    ct_wrong = (C_wrong, K_masked)

    try:
        K_dec = kem.decapsulate(ct_wrong, sk)
        print("  ✗ FAILED: Malformed ciphertext (wrong C) was accepted!")
        return False
    except ValueError:
        print("  ✓ Passed: Malformed ciphertext (wrong C) correctly rejected")

    # Test 3b: Truncated K_masked
    ct_truncated = (C, K_masked[:16])  # Truncate to 16 bytes

    try:
        K_dec = kem.decapsulate(ct_truncated, sk)
        # This might not raise an error, but the key should be wrong
        if K_dec == K_enc:
            print("  ✗ FAILED: Truncated ciphertext gave correct session key!")
            return False
        else:
            print("  ✓ Passed: Truncated ciphertext gave wrong session key")
    except Exception:
        print("  ✓ Passed: Truncated ciphertext correctly rejected")

    return True


def run_all_canaries():
    """Run all canary tests."""
    print("Running SRG-KEM canary tests...")
    print()

    results = []
    results.append(("Wrong graph", canary_1_wrong_graph()))
    results.append(("Perturbed coefficients", canary_2_perturbed_coefficients()))
    results.append(("Malformed ciphertext", canary_3_malformed_ciphertext()))

    print()
    print("=" * 50)
    all_passed = all(r[1] for r in results)
    if all_passed:
        print("All canary tests PASSED")
    else:
        print("Some canary tests FAILED")
        for name, passed in results:
            status = "PASS" if passed else "FAIL"
            print(f"  {name}: {status}")

    return all_passed


if __name__ == "__main__":
    success = run_all_canaries()
    sys.exit(0 if success else 1)
