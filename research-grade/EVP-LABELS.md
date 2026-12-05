# EVP Labels (Evidence Verification Level)

**EVP: F0** — Meta-framework. This document defines the labeling system itself.

> **NOT-FOR-PRODUCTION** — All artifacts in `research-grade/` are research-grade implementations. They are NOT suitable for production use. No warranty, no audit, no liability.

Every artifact in `research-grade/` must display its EVP label in the first line. Missing EVP label = not admitted.

---

## Label Definitions

| Label | Name | Description | Requirements |
|-------|------|-------------|--------------|
| **F0** | Meta-framework | Definitions, taxonomies, threat models, labeling systems. No implementation claims. | None |
| **F1** | Structure | Formal definitions, protocol specifications, security assumptions stated. No proofs. | Formal syntax; explicit assumptions |
| **F2** | Derivation | Proofs, reductions, or machine-checked arguments. Assumptions explicitly listed. | Proof sketch or full proof; assumption list |
| **F3** | Instance | Concrete parameter sets, test vectors, reference implementations. Fuzz-tested. | Test vectors; fuzz results; canary tests |

---

## Usage Rules

1. **First line rule**: Every file in `research-grade/` must have its EVP label as the first line of the file, in the format `EVP: Fx`.
2. **No label, no admission**: Files without an EVP label are not admitted to `research-grade/`.
3. **Label accuracy**: The label must accurately reflect the strongest verification performed. Do not label F3 if only F1 verification was done.
4. **Label downgrade**: If a flaw is found in an F2 proof, the label must be downgraded to F1 (or F0 if the structure itself is flawed).
5. **Label upgrade**: Labels can be upgraded when additional verification is performed (e.g., F1 → F2 after proof completion).

---

## Verification Checklist

| Label | Checklist |
|-------|-----------|
| F0 | [ ] Definitions are clear and unambiguous<br>[ ] Taxonomy is complete and consistent<br>[ ] No implementation claims made |
| F1 | [ ] Formal syntax is well-defined<br>[ ] Security assumptions are explicitly stated<br>[ ] Protocol specification is complete<br>[ ] No proof claims made |
| F2 | [ ] Proof sketch or full proof is provided<br>[ ] All assumptions are listed<br>[ ] Reduction is to a well-known hard problem<br>[ ] Proof has been reviewed by at least one other person |
| F3 | [ ] Concrete parameter sets are provided<br>[ ] Test vectors are included<br>[ ] Reference implementation is provided<br>[ ] Fuzz testing has been performed<br>[ ] Canary tests (adversarial inputs) pass |

---

## Examples

- `EVP: F0` — Threat model document, taxonomy of attack vectors
- `EVP: F1` — Protocol specification with formal message formats and security assumptions
- `EVP: F2` — Security proof showing reduction to the discrete logarithm problem
- `EVP: F3` — Reference implementation with test vectors and fuzz results

---

## Relationship to agent-math-ledger

EVP labels map to ledger claim levels:

| EVP | Ledger Level | Description |
|-----|--------------|-------------|
| F0 | — | Not registered (meta-framework) |
| F1 | H (Heuristic) | Structure stated, no proof |
| F2 | C (Certified) | Proof provided, assumptions listed |
| F3 | F (Formal) | Machine-checked or exhaustively tested |

**Rule**: H/C-level claims must carry `refutation_shape` in the ledger. No F-level laundering of H/C claims.
