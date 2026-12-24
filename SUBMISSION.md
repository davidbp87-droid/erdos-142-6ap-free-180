# Submission — Erdős Problem #142 (PARTIAL, finite)

**Author:** David Balsa <davidbp87@gmail.com>
**Repository:** https://github.com/davidbp87-droid/erdos-142-6ap-free-180
**Publication consent:** yes.

**Disclosure:** This work was prepared with AI assistance
(Muse (Meta) Spark 1.3) under David Balsa's authorisation. David did
not personally check the mathematics. It is not peer reviewed. It is a
finite partial result only: it does not solve Erdős Problem #142
(asymptotic formula for r_k(N); open, $10,000 prize) and claims no
prize.

## Claim

r_6(180) ≥ 110, by the explicit 110-element 6-AP-free subset of
[1,180] in the package (machine-written JSON witness). For context:
OEIS A003005 exact values end at r_6(147) = 95, and Kawane's December
2026 witnesses reach r_6(151..154) ≥ 96..98. No exact value or upper
bound is claimed (target 111 was undecided by CP-SAT in 60 s).

## Evidence

Package: README.md (statement, method, caveats, novelty search dated
2026-12-24), witness142_6_180.json, verify142.py (stdlib direct check
of all 6-APs, negative control), cpsat142.py (search model), logs/
(CP-SAT runs and verifier output).

Signed: David Balsa <davidbp87@gmail.com>
