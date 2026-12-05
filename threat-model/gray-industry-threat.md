# Gray-Industry Threat Model

**EVP: F0** — Meta-framework. No implementation claims.

## 1. Attacker Capability Profile

Gray-industry actors in this threat model are characterized by:

- **AI-assisted algorithm analysis**: Use of machine learning models to identify patterns, weaknesses, and structural properties in cryptographic algorithms. This includes automated differential analysis, side-channel pattern recognition, and protocol state-machine exploration.
- - **Batch trial computation**: Access to cloud-scale compute resources for exhaustive search over weak key spaces, parameter brute-forcing, and parallelized cryptanalysis.
  - - **Mathematical sophistication**: Ability to understand and exploit algebraic structure, number-theoretic properties, and combinatorial weaknesses in custom cryptographic constructions.
    - - **Operational patience**: Long-term, low-and-slow campaigns targeting specific high-value assets over months or years.
     
      - **Critical boundary**: This profile describes capabilities, not methods. No operational attack techniques are documented here.
     
      - ## 2. Attack Chain (Stage-Level Only)
     
      - The attack chain is modeled at the stage level. Each stage represents a phase of the campaign, not a specific technique.
     
      - | Stage | Name | Description | Defender Visibility |
      - |-------|------|-------------|---------------------|
      - | 1 | **Reconnaissance** | Identification of target systems, cryptographic inventory, and vulnerability surface mapping. | Network logs, asset discovery |
      - | 2 | **Algorithm Analysis** | Deep analysis of cryptographic primitives, protocols, and implementations to identify structural weaknesses. | None (offline) |
      - | 3 | **Key Recovery** | Exploitation of identified weaknesses to recover cryptographic keys or forge signatures. | None (offline) |
      - | 4 | **Silent Exfiltration** | Unauthorized transfer of assets or data using recovered keys, designed to evade detection. | Transaction logs, anomaly detection |
     
      - **Defender implication**: Stages 2–3 are invisible to the victim. Defense must focus on making Stage 2 computationally infeasible (via standard, audited algorithms) and Stage 4 detectable (via monitoring and anomaly response).
     
      - ## 3. Victim Profile
     
      - The primary victims of gray-industry cryptographic attacks are organizations and systems with:
     
      - - **Self-rolled cryptographic algorithms**: Custom encryption schemes, proprietary hash functions, or non-standard key exchange protocols developed in-house without public cryptanalysis.
        - - **Legacy cryptographic systems**: Continued use of deprecated algorithms (DES, 3DES, MD5, SHA-1, RSA-1024) or protocols (SSLv3, TLS 1.0/1.1) due to inertia, compatibility requirements, or lack of upgrade resources.
          - - **Absent or under-resourced security teams**: No dedicated cryptographic review, no penetration testing, no incident response capability, and no threat intelligence feeds.
            - - **High-value digital assets**: Cryptocurrency holdings, financial transaction systems, identity databases, or intellectual property that can be monetized or leveraged.
             
              - **Key insight**: These victims are not targeted because they are important; they are targeted because they are **accessible**. The attack cost is low (AI-assisted analysis scales), and the probability of detection is near zero.
             
              - ## 4. Defense Implications
             
              - ### 4.1 Why "Migrate to Standard PQC" Precedes Everything Else
             
              - The single most effective defense against this threat model is **migration to standardized, publicly audited post-quantum cryptographic algorithms** (ML-KEM, ML-DSA, SLH-DSA). This is not because these algorithms are provably secure against all future attacks — no algorithm is — but because:
             
              - 1. **Public cryptanalysis**: Standard algorithms have undergone years of global expert review. Self-rolled algorithms have not.
                2. 2. **Implementation maturity**: Standard algorithms have multiple independent, constant-time, side-channel-resistant implementations. Self-rolled implementations almost never do.
                   3. 3. **Quantum resistance**: Standard PQC algorithms are designed to resist both classical and quantum attacks. Legacy algorithms (RSA, ECC) are broken by Shor's algorithm; self-rolled algorithms are often broken by much simpler means.
                      4. 4. **Ecosystem support**: Standard algorithms are integrated into TLS, SSH, VPNs, HSMs, and cloud KMS. Self-rolled algorithms require custom integration, which introduces implementation bugs.
                        
                         5. **Corollary**: Any defense strategy that begins with "improve our custom algorithm" rather than "migrate to a standard algorithm" is misallocated effort.
                        
                         6. ### 4.2 Defense-in-Depth Layers
                        
                         7. | Layer | Mechanism | EVP | Priority |
                         8. |-------|-----------|-----|----------|
                         9. | **L0: Algorithm hygiene** | Use only NIST-standardized algorithms; eliminate self-rolled crypto | F0 | **Immediate** |
                         10. | **L1: Key management** | Hardware-backed key storage, rotation policies, entropy validation | F1 | **Immediate** |
                         11. | **L2: Implementation assurance** | Constant-time code, side-channel testing, fuzzing | F2 | **Short-term** |
                         12. | **L3: Protocol hardening** | Downgrade protection, replay protection, forward secrecy | F2 | **Short-term** |
                         13. | **L4: Monitoring & response** | Anomaly detection, key compromise detection, incident response playbooks | F2 | **Medium-term** |
                         14. | **L5: Research resilience** | Post-quantum migration, crypto-agility, algorithm diversity | F1–F3 | **Long-term** |
                        
                         15. ### 4.3 What This Repository Does NOT Provide
                        
                         16. - **Attack techniques**: No exploit code, no cryptanalysis methods, no vulnerability PoCs.
                             - - **Security guarantees**: No artifact in this repository is claimed to be "secure." All artifacts are labeled with their verification level and limitations.
                               - - **Production-ready research code**: All `research-grade/` implementations are explicitly NOT-FOR-PRODUCTION.
                                
                                 - ## 5. Compliance Check
                                
                                 - This document contains:
                                 - - [x] No operational attack details
                                   - [ ] - [x] No exploit code or PoC
                                   - [ ] - [x] No vulnerability disclosure
                                   - [ ] - [x] Stage-level attack chain only (no method-level detail)
                                   - [ ] - [x] Defense-oriented throughout
                                  
                                   - [ ] **Reviewed by**: Author self-check + automated keyword scan (no attack method keywords present).
                                   - [ ] 
