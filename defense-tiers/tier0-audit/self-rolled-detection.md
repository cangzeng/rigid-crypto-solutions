# Self-Rolled Cryptography Detection Guide

**EVP: F0** — Meta-framework. No implementation claims.

How to identify self-rolled (custom, non-standard) cryptographic algorithms in your codebase and infrastructure.

---

## 1. What Is "Self-Rolled" Cryptography?

Self-rolled cryptography refers to any cryptographic algorithm, protocol, or construction that:

- Is not a NIST, IETF, or ISO standard
- Has not undergone public cryptanalysis by the global cryptographic community
- Is developed in-house or by a vendor without published security proofs or audit records
- Uses non-standard parameters, modes, or combinations of standard primitives

**Key principle**: If you cannot point to a published standard (FIPS, RFC, ISO) and a public audit record, it is self-rolled.

---

## 2. Detection Signals

### 2.1 Code-Level Signals

| Signal | Description | Severity |
|--------|-------------|----------|
| Custom S-box or P-box | Hardcoded substitution or permutation tables not from a standard | CRITICAL |
| Non-standard block cipher mode | Custom CBC, CTR, or GCM variants | HIGH |
| Proprietary key schedule | Custom key expansion algorithm | CRITICAL |
| Non-standard padding | Custom padding schemes (e.g., not PKCS#7, OAEP, PSS) | HIGH |
| Custom hash construction | Non-standard Merkle-Damgård, sponge, or compression function | CRITICAL |
| Hardcoded constants | Magic numbers without citation to a standard | MEDIUM |
| "Optimized" crypto | Custom implementations of standard algorithms (risk of side-channel bugs) | HIGH |

### 2.2 Configuration-Level Signals

| Signal | Description | Severity |
|--------|-------------|----------|
| Unknown cipher suites | Cipher suite names not in IANA registry | HIGH |
| Custom protocol versions | Protocol version numbers not assigned by IETF | HIGH |
| Non-standard key lengths | Key sizes not recommended by NIST (e.g., RSA-1536, AES-192) | MEDIUM |
| Proprietary extensions | TLS extensions, SSH algorithms, or IPsec transforms not in standards | HIGH |

### 2.3 Documentation-Level Signals

| Signal | Description | Severity |
|--------|-------------|----------|
| "Proprietary encryption" | Marketing materials claim "military-grade" or "proprietary" encryption | CRITICAL |
| No audit record | No published third-party security audit or cryptanalysis | CRITICAL |
| No standard reference | Documentation does not cite FIPS, RFC, or ISO standards | HIGH |
| "Patent-pending" crypto | Cryptographic algorithms with patent claims (prevents public review) | HIGH |

---

## 3. Detection Methods

### 3.1 Automated Scanning

| Tool | Purpose | What It Detects |
|------|---------|---------------|
| `grep` / `ripgrep` | Source code search | Hardcoded S-boxes, magic numbers, non-standard constants |
| Semgrep / CodeQL | Static analysis | Custom crypto patterns, non-standard API usage |
| `binwalk` / `strings` | Binary analysis | Embedded cryptographic constants, unknown algorithms |
| `testssl.sh` / `sslyze` | TLS configuration scan | Non-standard cipher suites, protocol versions |
| `nmap --script ssl-enum-ciphers` | Network service scan | Supported algorithms and protocols |

### 3.2 Manual Review

1. **Cryptographic inventory**: List every cryptographic operation in your system (encryption, signing, hashing, key exchange, random generation).
2. **Standard mapping**: For each operation, identify the standard algorithm and parameters used.
3. **Gap analysis**: Any operation that cannot be mapped to a standard is a self-rolled candidate.
4. **Dependency audit**: Review all cryptographic libraries and their versions. Custom or forked libraries are high-risk.

### 3.3 Third-Party Audit

Engage a qualified cryptographic auditor to:
- Review all custom cryptographic code
- Perform side-channel analysis
- Verify constant-time implementation
- Check for known vulnerability patterns

---

## 4. Remediation

| Finding | Remediation | Priority |
|---------|-------------|----------|
| Self-rolled block cipher | Replace with AES-256-GCM or ChaCha20-Poly1305 | Immediate |
| Self-rolled hash function | Replace with SHA-256 or SHA-3 | Immediate |
| Self-rolled key exchange | Replace with ML-KEM (FIPS 203) or ECDH (P-256+) | Immediate |
| Self-rolled signature scheme | Replace with ML-DSA (FIPS 204) or ECDSA (P-256+) | Immediate |
| Self-rolled KDF | Replace with HKDF, PBKDF2, or Argon2 | High |
| Self-rolled MAC | Replace with HMAC-SHA-256 or Poly1305 | High |
| Custom padding | Replace with standard padding (OAEP, PSS, PKCS#7) | High |
| Non-standard parameters | Migrate to NIST-recommended parameters | Medium |

---

## 5. Prevention

1. **Policy**: Prohibit self-rolled cryptography in production systems. Require explicit security team approval for any non-standard cryptographic component.
2. **Training**: Educate developers on the risks of self-rolled cryptography and the availability of standard alternatives.
3. **Code review**: Include cryptographic review in all code review checklists.
4. **Dependency management**: Use only well-maintained, audited cryptographic libraries (e.g., OpenSSL, BoringSSL, libsodium, CIRCL).
5. **Inventory**: Maintain a cryptographic inventory and review it quarterly.

---

## 6. Case Study: Why Self-Rolled Fails

**Example 1**: A custom stream cipher used in a financial application was found to have a 16-bit effective key length due to a flawed key schedule. The "proprietary" algorithm was broken in under an hour by a graduate student.

**Example 2**: A custom hash function used for password storage was found to be vulnerable to length-extension attacks, allowing attackers to forge valid password hashes without knowing the original password.

**Example 3**: A custom elliptic curve implementation used non-constant-time scalar multiplication, leaking the private key through timing side-channels.

**Common pattern**: Self-rolled cryptography fails not because the designer is incompetent, but because cryptographic design requires years of specialized training and public scrutiny that no individual or small team can replicate.

---

## 7. Checklist for Self-Rolled Detection

- [ ] All cryptographic operations mapped to standard algorithms
- [ ] No custom S-boxes, P-boxes, or key schedules in source code
- [ ] No non-standard cipher suites or protocol versions in configuration
- [ ] No "proprietary" or "patent-pending" cryptographic claims in documentation
- [ ] All cryptographic libraries from trusted, audited sources
- [ ] Third-party cryptographic audit completed within last 12 months
- [ ] Cryptographic inventory maintained and reviewed quarterly
- [ ] Developer training on self-rolled cryptography risks completed
