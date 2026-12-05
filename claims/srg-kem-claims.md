# SRG-KEM Claims

**EVP: F0** — Claims registry for SRG-KEM. This document registers security claims made in `research-grade/srg-kem/` and maps them to the agent-math-ledger.

---

## Claim 0104: SRG-KEM Trace Recovery Correctness

| Field | Value |
|-------|-------|
| **Claim ID** | 0104 |
| **Title** | SRG-KEM Trace Recovery Correctness |
| **Level** | F (Formal) |
| **Status** | VERIFIED candidate |
| **Artifact** | `research-grade/srg-kem/srg_kem.py` |
| **Description** | The trace recovery formula αᵢ = Tr(PᵢC) / rank(Pᵢ) correctly recovers the secret coefficients from the public key. |
| **Evidence** | 10/10 roundtrip tests passed; 10/10 coefficient recovery tests passed; spectral properties verified (eigenvalues 5,1,-3 with multiplicities 1,10,5). |
| **Refutation Shape** | N/A (F-level claims do not require refutation shape) |
| **Ledger Entry** | `agent-math-ledger` row 0104 |

**Verification Method**: Machine-checked via self-test assertions in `srg_kem.py`. The implementation includes:
- Roundtrip test: keygen → encapsulate → decapsulate produces identical session key
- Coefficient recovery test: `_recover_coefficients(pk)` returns the original secret key
- Spectral property test: eigenvalues and multiplicities match SRG(16,5,0,2) parameters

**Limitations**: This claim only covers correctness of the trace recovery formula for the Clebsch graph construction. It does not cover security against attacks.

---

## Claim 0105: Spectral Reconstruction Hardness

| Field | Value |
|-------|-------|
| **Claim ID** | 0105 |
| **Title** | Spectral Reconstruction Hardness |
| **Level** | H (Heuristic) |
| **Status** | SUSPENDED |
| **Artifact** | `research-grade/srg-kem/README.md` |
| **Description** | Recovering the secret coefficients (α₀, α₁, α₂) from the public key C = α₀E₀ + α₁E₁ + α₂E₂ is computationally hard without knowledge of the graph structure. |
| **Evidence** | None — this is a heuristic assumption. |
| **Refutation Shape** | **Required**: A polynomial-time algorithm that recovers (α₀, α₁, α₂) from C and the graph structure would refute this claim. |
| **Ledger Entry** | `agent-math-ledger` row 0105 |

**Assumption Details**: The security of SRG-KEM relies on the hardness of the Cospectral Graph Isomorphism (CGI) problem. However:
- The Clebsch graph is unique up to isomorphism for SRG(16,5,0,2), so there is no cospectral mate with the same parameters.
- The trace formula Tr(EᵢC) = αᵢ · rank(Eᵢ) allows efficient recovery of coefficients if the graph structure (and thus Eᵢ) is known.
- The security assumption is therefore **not well-founded** for this specific construction.

**Why SUSPENDED**: The claim is suspended because:
1. No formal reduction to a standard hardness assumption exists.
2. The trace formula provides an efficient recovery method when the graph is known.
3. The security model (what the attacker knows) is not clearly defined.

---

## Claim 0106: Post-Quantum Resistance

| Field | Value |
|-------|-------|
| **Claim ID** | 0106 |
| **Title** | Post-Quantum Resistance |
| **Level** | H/C (Heuristic/Certified) |
| **Status** | SUSPENDED |
| **Artifact** | `research-grade/srg-kem/README.md` |
| **Description** | SRG-KEM is resistant to attacks by quantum computers. |
| **Evidence** | None — no quantum cryptanalysis performed. |
| **Refutation Shape** | **Required**: A quantum algorithm that breaks SRG-KEM in polynomial time would refute this claim. |
| **Ledger Entry** | `agent-math-ledger` row 0106 |

**Assumption Details**: The claim of post-quantum resistance is based on the assumption that graph isomorphism problems are hard for quantum computers. However:
- Graph isomorphism is in NP ∩ coAM, and it is not known to be NP-hard.
- Quantum algorithms for graph isomorphism (e.g., quantum walk-based) exist but do not provide exponential speedup for all graph families.
- The specific structure of SRG-KEM (spectral decomposition of a known graph) may be vulnerable to quantum attacks.

**Why SUSPENDED**: The claim is suspended because:
1. No quantum cryptanalysis has been performed.
2. The relationship between SRG-KEM and standard post-quantum assumptions (e.g., lattice problems) is unclear.
3. The small parameter size (16 vertices) makes the scheme vulnerable to brute-force attacks even on classical computers.

---

## Summary Table

| Claim ID | Title | Level | Status | Refutation Shape |
|----------|-------|-------|--------|------------------|
| 0104 | Trace Recovery Correctness | F | VERIFIED candidate | N/A |
| 0105 | Spectral Reconstruction Hardness | H | SUSPENDED | Required |
| 0106 | Post-Quantum Resistance | H/C | SUSPENDED | Required |

---

## Notes

- **PDF anchors**: Not yet available. Claims are registered with repo anchors only. PDF anchor positions are left blank and registered as pending.
- **Ledger registration**: Claims 0104-0106 are registered in `agent-math-ledger` with `lane=external` (once supported).
- **No F-level laundering**: H/C-level claims (0105, 0106) are not laundered into F-level. They remain H/C with explicit refutation shapes.

---

## References

- `research-grade/srg-kem/README.md` — SRG-KEM specification and security assumptions
- `research-grade/srg-kem/srg_kem.py` — Reference implementation with self-tests
- `research-grade/srg-kem/test_vectors.json` — Test vectors for correctness verification
- `research-grade/srg-kem/canaries/canary_tests.py` — Adversarial test cases
