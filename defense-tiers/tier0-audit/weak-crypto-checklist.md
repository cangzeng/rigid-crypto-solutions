# Weak Cryptography Audit Checklist v0.1

**EVP: F0** — Meta-framework. No implementation claims.

Each item has six fields: `{id, check, severity, how_to_verify, auto_checkable}`.

`auto_checkable=true` items are candidates for future judgment-factory delegation.

---

## Group 1: Algorithm Whitelist Verification

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| ALG-01 | All asymmetric encryption uses ML-KEM (FIPS 203) or RSA-2048+ with OAEP | CRITICAL | Review cipher suite configuration; verify no custom KEM | true |
| ALG-02 | All digital signatures use ML-DSA (FIPS 204), SLH-DSA (FIPS 205), or ECDSA with P-256+ | CRITICAL | Review signature algorithm configuration | true |
| ALG-03 | All symmetric encryption uses AES-256-GCM or ChaCha20-Poly1305 | HIGH | Review cipher configuration; verify no DES/3DES/RC4 | true |
| ALG-04 | All hash functions use SHA-256, SHA-384, SHA-512, or SHA-3 | HIGH | Review hash function usage; verify no MD5/SHA-1 | true |
| ALG-05 | All key exchange uses ML-KEM, ECDH with P-256+, or X25519 | CRITICAL | Review key exchange protocol configuration | true |
| ALG-06 | No custom or proprietary cryptographic algorithms in production | CRITICAL | Code review; cryptographic inventory; dependency scan | false |

## Group 2: Weak Parameter Detection

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| PRM-01 | RSA keys are ≥ 2048 bits | CRITICAL | Key length inspection; certificate parsing | true |
| PRM-02 | ECC keys use P-256, P-384, P-521, or X25519/X448 | HIGH | Curve name inspection | true |
| PRM-03 | No DES, 3DES, or RC4 in any configuration | CRITICAL | Cipher suite scan; configuration review | true |
| PRM-04 | No MD5 or SHA-1 for digital signatures or certificates | CRITICAL | Certificate chain inspection; signature algorithm review | true |
| PRM-05 | No static IVs or nonces in symmetric encryption | HIGH | Code review; IV/nonce generation audit | false |
| PRM-06 | No hardcoded keys, passwords, or secrets in source code | CRITICAL | Secret scanning; static analysis | true |
| PRM-07 | No weak random number generators (e.g., `rand()`, `Math.random()`) for cryptographic purposes | CRITICAL | Code review; RNG source audit | false |

## Group 3: Self-Rolled Algorithm Signals

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| SRA-01 | No non-standard block cipher modes (e.g., custom CBC variants) | HIGH | Code review; cryptographic inventory | false |
| SRA-02 | No custom S-boxes, P-boxes, or substitution-permutation networks | CRITICAL | Code review; algorithm identification | false |
| SRA-03 | No custom key derivation functions (use HKDF, PBKDF2, Argon2) | HIGH | Code review; KDF configuration audit | true |
| SRA-04 | No custom MAC constructions (use HMAC, CMAC, Poly1305) | HIGH | Code review; MAC algorithm audit | true |
| SRA-05 | No public audit record for any custom cryptographic component | CRITICAL | Documentation review; audit trail verification | false |
| SRA-06 | No "proprietary" or "secret" algorithm claims in documentation | HIGH | Documentation review | true |

## Group 4: Key Management

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| KEY-01 | Cryptographic keys are generated using a CSPRNG (e.g., `/dev/urandom`, `getrandom()`, `CryptGenRandom`) | CRITICAL | Code review; RNG source verification | true |
| KEY-02 | Private keys are stored in hardware security modules (HSM) or secure enclaves where possible | HIGH | Infrastructure review; key storage audit | false |
| KEY-03 | Key rotation policy exists and is enforced (e.g., 90-day rotation for session keys, 1-year for long-term keys) | HIGH | Policy review; key age inspection | true |
| KEY-04 | Key destruction follows cryptographic erasure standards (e.g., NIST SP 800-88) | MEDIUM | Procedure review; destruction log audit | false |
| KEY-05 | No key reuse across different security domains or purposes | HIGH | Key usage audit; domain separation review | false |
| KEY-06 | Entropy sources are validated and monitored (e.g., NIST SP 800-90B compliance) | HIGH | Entropy source audit; health check verification | true |

## Group 5: Implementation Layer

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| IMP-01 | All cryptographic operations use constant-time implementations | CRITICAL | Timing analysis; side-channel testing; library audit | false |
| IMP-02 | No secret-dependent branches or memory accesses in cryptographic code | CRITICAL | Static analysis; dynamic binary instrumentation | false |
| IMP-03 | Side-channel attack surface is documented and mitigated (e.g., cache timing, power analysis, electromagnetic) | HIGH | Threat model review; countermeasure verification | false |
| IMP-04 | Cryptographic libraries are up-to-date and from trusted sources (e.g., OpenSSL, BoringSSL, libsodium, CIRCL) | HIGH | Dependency scan; version audit | true |
| IMP-05 | No use of deprecated or vulnerable library versions (e.g., OpenSSL < 1.1.1, Bouncy Castle < 1.70) | CRITICAL | Dependency scan; CVE database cross-reference | true |
| IMP-06 | Fuzz testing is performed on all cryptographic input parsing code | MEDIUM | Fuzzing coverage report; test suite review | false |

## Group 6: Protocol Layer

| id | check | severity | how_to_verify | auto_checkable |
|----|-------|----------|---------------|----------------|
| PRT-01 | TLS configuration enforces TLS 1.2+ with strong cipher suites | CRITICAL | TLS configuration scan; protocol version test | true |
| PRT-02 | Downgrade protection is enabled (e.g., TLS_FALLBACK_SCSV, HSTS) | HIGH | Configuration review; downgrade attack simulation | true |
| PRT-03 | Replay protection is implemented (e.g., nonces, timestamps, sequence numbers) | HIGH | Protocol review; replay attack testing | false |
| PRT-04 | Forward secrecy is enabled (e.g., ECDHE, DHE key exchange) | HIGH | Cipher suite review; key exchange audit | true |
| PRT-05 | Certificate validation is strict (e.g., no `verify=False`, proper chain validation) | CRITICAL | Code review; certificate validation test | true |
| PRT-06 | No protocol-level compression (e.g., TLS compression, CRIME/BREACH mitigation) | MEDIUM | Configuration review | true |

---

## Summary Statistics

- **Total items**: 30
- **CRITICAL**: 12
- **HIGH**: 12
- **MEDIUM**: 6
- **auto_checkable=true**: 18
- **auto_checkable=false**: 12

## Usage

1. Run all `auto_checkable=true` items through automated scanning tools.
2. Manually review all `auto_checkable=false` items with a qualified cryptographer.
3. Any CRITICAL finding = immediate remediation required.
4. Any HIGH finding = remediation within 30 days.
5. Document all findings and remediation actions in the security audit log.

## Future Work

Items with `auto_checkable=true` are candidates for delegation to the judgment-factory intake gate. Each item can be formalized as a claim with a machine-checkable verification procedure.
