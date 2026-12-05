# rigid-crypto-solutions

**Layered cryptographic defense artifacts against gray-industry threats.**

> **NOT-FOR-PRODUCTION** — All `research-grade/` implementations are EVP-labeled research artifacts. Do not deploy.
>
> ## Motivation
>
> High-skill gray-industry actors, augmented by AI-assisted algorithm analysis and batch trial computation, are systematically targeting weak cryptographic systems in under-resourced regions. Their attack chain — reconnaissance → algorithm analysis → key recovery → silent exfiltration — operates without phishing, without malware, and without victim awareness. The defense must be layered, honest about its own limitations, and prioritized by immediate deployability.
>
> This repository provides **defense artifacts**, not attack tools. Every artifact is labeled with its **EVP (Evidence Verification Level)** and its production readiness.
>
> ## Four-Tier Structure
>
> | Tier | Path | Purpose | EVP | Production |
> |------|------|---------|-----|------------|
> | **Tier 0** | `defense-tiers/tier0-audit/` | Immediate audit checklists and migration guides | F0 | **YES** |
> | **Tier 1** | `defense-tiers/tier1-hardening/` | Configuration hardening and key management | F1 | **YES** |
> | **Tier 2** | `defense-tiers/tier2-monitoring/` | Anomaly detection and incident response | F2 | **YES** |
> | **Research** | `research-grade/` | Experimental cryptographic constructions | F1–F3 | **NO** |
>
> ## EVP Labels (Evidence Verification Level)
>
> Every artifact in this repository carries an EVP label indicating the strength of its verification:
>
> - **F0** — Meta-framework: definitions, taxonomies, threat models. No implementation claims.
> - - **F1** — Structure: formal definitions, protocol specifications, security assumptions stated. No proofs.
>   - - **F2** — Derivation: proofs, reductions, or machine-checked arguments. Assumptions explicitly listed.
>     - - **F3** — Instance: concrete parameter sets, test vectors, reference implementations. Fuzz-tested.
>      
>       - **Rule**: Every file in `research-grade/` must display its EVP label in the first line. Missing EVP label = not admitted.
>      
>       - ## Claims Pipeline
>      
>       - Security claims made in this repository are registered in `agent-math-ledger` with:
> - `lane=external` (once supported)
> - - `refutation_shape` for H/C-level claims
>   - - No F-level laundering of H/C claims
>    
>     - ## Related Repositories
>    
>     - - [`agent-math-ledger`](https://github.com/cangzeng/agent-math-ledger) — Suspended claims register
>       - - [`judgment-factory`](https://github.com/cangzeng/judgment-factory) — External claim intake gate
>        
>         - ## License
>        
>         - MIT
>         - 
