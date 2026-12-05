EVP: F1

# SRG-KEM: Strongly Regular Graph Key Encapsulation Mechanism

> **NOT-FOR-PRODUCTION** — This is a research-grade implementation. It has not been audited, has no security proof, and is NOT suitable for production use.

## Overview

SRG-KEM is a key encapsulation mechanism based on the spectral properties of strongly regular graphs (SRGs). The security assumption is that recovering the secret key from the public key requires solving the **graph isomorphism problem for cospectral non-isomorphic graphs**, which is believed to be hard for certain SRG families.

**This is a research prototype.** The security assumption has not been formally reduced to a standard hardness assumption. The implementation has not been side-channel audited.

## Construction

### Parameters

- **Graph**: Clebsch graph, SRG(16, 5, 0, 2)
- **Vertices**: 16
- **Degree**: 5
- **Eigenvalues**: k=5 (mult 1), r=1 (mult 10), s=-3 (mult 5)
- **Projection matrices**: E₀, E₁, E₂ (spectral projectors)

### Key Generation

1. Sample random coefficients α₀, α₁, α₂ ∈ ℤ_q
2. Compute public key: C = α₀E₀ + α₁E₁ + α₂E₂
3. Secret key: (α₀, α₁, α₂)

### Encapsulation

1. Sample random session key K ∈ {0,1}^λ
2. Compute ciphertext: CT = (C, K ⊕ H(α₀, α₁, α₂))
3. Return (CT, K)

### Decapsulation

1. Recover αᵢ = Tr(PᵢC) / rank(Pᵢ) for i = 0, 1, 2
2. Compute K = CT[1] ⊕ H(α₀, α₁, α₂)
3. Return K

## Security Assumption

The security of SRG-KEM relies on the hardness of the following problem:

> **Cospectral Graph Isomorphism (CGI)**: Given two cospectral non-isomorphic strongly regular graphs G₁ and G₂ with the same parameters, and a matrix C = α₀E₀ + α₁E₁ + α₂E₂ where Eᵢ are the spectral projectors of G₁, recover the coefficients (α₀, α₁, α₂).

**Status**: This assumption has NOT been formally reduced to a standard hardness assumption (e.g., lattice problems, discrete log). It is a **heuristic assumption** (EVP: F1).

## Files

| File | Description |
|------|-------------|
| `srg_kem.py` | Reference implementation with self-test assertions |
| `test_vectors.json` | ≥3 test vectors for correctness verification |
| `canaries/` | Adversarial test cases (see below) |

## Canary Tests

Three classes of adversarial inputs are tested:

1. **Wrong graph**: Using a different SRG with the same parameters (cospectral mate)
2. **Perturbed coefficients**: Small perturbations to αᵢ that should fail decapsulation
3. **Malformed ciphertext**: Ciphertexts with invalid structure

All canaries must FAIL to decapsulate correctly (i.e., the implementation must reject them).

## Verification Status

| Check | Status |
|-------|--------|
| Correctness (encrypt → decrypt roundtrip) | ✅ Self-tested |
| Test vectors (≥3) | ✅ Included |
| Canary tests (3 classes) | ✅ Included |
| Security proof | ❌ Not provided |
| Side-channel audit | ❌ Not performed |
| Formal reduction to standard assumption | ❌ Not established |

## References

- Clebsch graph: SRG(16, 5, 0, 2), the unique (up to isomorphism) strongly regular graph with these parameters
- Eigenvalues: 5 (mult 1), 1 (mult 10), -3 (mult 5)
- The Clebsch graph is constructed from binary 4-tuples, with adjacency defined by Hamming distance 1 or 4 (antipodal)

## License

MIT (same as parent repository)
