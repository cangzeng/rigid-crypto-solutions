# NIST PQC Migration Guide

**EVP: F0** — Meta-framework. No implementation claims.

One-page decision guide for migrating to NIST-standardized post-quantum cryptography.

---

## 1. Standard Mapping

| Legacy Algorithm | NIST PQC Standard | FIPS | Status |
|------------------|-------------------|------|--------|
| RSA (encryption) | ML-KEM (Kyber) | FIPS 203 | **Standardized** |
| RSA (signatures) | ML-DSA (Dilithium) | FIPS 204 | **Standardized** |
| ECDSA / EdDSA | ML-DSA (Dilithium) | FIPS 204 | **Standardized** |
| ECDH / X25519 | ML-KEM (Kyber) | FIPS 203 | **Standardized** |
| SHA-256 / SHA-3 | (unchanged) | FIPS 180-4 / FIPS 202 | **Quantum-resistant** |
| AES-256 | (unchanged) | FIPS 197 | **Quantum-resistant** |
| — | SLH-DSA (SPHINCS+) | FIPS 205 | **Standardized** (hash-based signatures) |

**Note**: AES-256 and SHA-256/SHA-3 are considered quantum-resistant (Grover's algorithm provides only quadratic speedup). No migration needed for symmetric primitives.

---

## 2. Migration Decision Tree

```
Is the data at rest or in transit?
│
├─ Data at Rest (stored encrypted)
│  │
│  ├─ Using RSA or ECC for key wrapping?
│  │  └─ YES → Migrate to ML-KEM (FIPS 203)
│  │     └─ Hybrid mode: ML-KEM + RSA/ECC during transition
│  │
│  └─ Using AES for bulk encryption?
│     └─ NO ACTION NEEDED (AES-256 is quantum-resistant)
│
├─ Data in Transit (TLS, VPN, SSH)
│  │
│  ├─ Using RSA or ECDH for key exchange?
│  │  └─ YES → Migrate to ML-KEM (FIPS 203)
│  │     └─ Hybrid mode: ML-KEM + ECDH during transition
│  │
│  └─ Using RSA or ECDSA for authentication?
│     └─ YES → Migrate to ML-DSA (FIPS 204)
│        └─ Hybrid mode: ML-DSA + ECDSA during transition
│
└─ Digital Signatures (code signing, documents, blockchain)
   │
   ├─ Using RSA or ECDSA?
   │  └─ YES → Migrate to ML-DSA (FIPS 204)
   │     └─ For long-term archival: consider SLH-DSA (FIPS 205)
   │
   └─ Using EdDSA?
      └─ YES → Migrate to ML-DSA (FIPS 204)
```

---

## 3. Migration Order

### Phase 1: Signatures (Highest Priority)

**Why first**: Signatures are the most vulnerable to "harvest now, decrypt later" attacks. An adversary can record signed data today and forge signatures once quantum computers are available.

**Actions**:
1. Inventory all signature use cases (code signing, TLS certificates, document signing, blockchain).
2. Deploy ML-DSA (FIPS 204) in hybrid mode alongside existing ECDSA/RSA.
3. For long-term archival signatures (>10 years), evaluate SLH-DSA (FIPS 205).

### Phase 2: Key Exchange

**Why second**: Key exchange protects data in transit. Hybrid mode ensures backward compatibility.

**Actions**:
1. Inventory all TLS, VPN, and SSH endpoints.
2. Deploy ML-KEM (FIPS 203) in hybrid mode alongside existing ECDH/RSA.
3. Update load balancers, reverse proxies, and API gateways.

### Phase 3: Encryption at Rest

**Why third**: Data at rest is less immediately vulnerable (assuming keys are not already compromised).

**Actions**:
1. Inventory all encrypted storage systems.
2. Migrate key wrapping from RSA/ECC to ML-KEM.
3. Re-encrypt data with new keys (or use hybrid key wrapping during transition).

---

## 4. Hybrid Deployment Period

During migration, run **hybrid mode**: combine the legacy algorithm with the PQC algorithm.

| Hybrid Mode | Legacy | PQC | Security |
|-------------|--------|-----|----------|
| Key exchange | ECDH | ML-KEM | Secure if either is unbroken |
| Signatures | ECDSA | ML-DSA | Secure if either is unbroken |
| Encryption | RSA-OAEP | ML-KEM | Secure if either is unbroken |

**Duration**: Minimum 2 years, or until the legacy algorithm is deprecated by your compliance framework.

---

## 5. Rollback Plan

If a PQC implementation is found to be vulnerable:

1. **Immediate**: Disable the affected PQC algorithm; fall back to legacy-only mode.
2. **Short-term**: Patch or replace the vulnerable implementation.
3. **Long-term**: Re-enable hybrid mode with the patched implementation.

**Critical**: Never roll back to a deprecated algorithm (e.g., RSA-1024, SHA-1) as a "temporary" measure.

---

## 6. Compliance Checklist

- [ ] All RSA keys ≥ 2048 bits identified and scheduled for migration
- [ ] All ECC keys (P-256, P-384, P-521, X25519) identified and scheduled for migration
- [ ] All ECDSA/RSA signatures identified and scheduled for migration
- [ ] ML-KEM (FIPS 203) implementation selected and tested
- [ ] ML-DSA (FIPS 204) implementation selected and tested
- [ ] Hybrid mode deployment plan documented
- [ ] Rollback plan documented and tested
- [ ] Staff trained on PQC migration procedures
- [ ] Compliance framework updated (e.g., PCI-DSS, HIPAA, FedRAMP)

---

## 7. Resources

- NIST PQC Standardization: https://csrc.nist.gov/projects/post-quantum-cryptography
- FIPS 203 (ML-KEM): https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf
- FIPS 204 (ML-DSA): https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf
- FIPS 205 (SLH-DSA): https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf
- Open Quantum Safe (OQS): https://openquantumsafe.org/
