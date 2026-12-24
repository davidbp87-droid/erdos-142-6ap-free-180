# Erdős Problem #142 — a 6-AP-free set of size 110 in [1,180]: r_6(180) ≥ 110

**Outcome class:** finite partial result (lower-bound witness). The
problem remains open.
**Prize:** $10,000 (Erdős Problem a Day record, checked 2026-12-24;
not claimed).

## Statement

Prove an asymptotic formula for r_k(N), the largest subset of
{1,…,N} with no nontrivial k-term arithmetic progression
(erdosproblems.com/142, open). Exact values for k=6 (OEIS A003005,
Cariboni b-file) end at r_6(147) = 95. Kawane (Dec 2026, Zenodo,
reviewed on Erdős Problem a Day 2026-12-07) gave beyond-OEIS
witnesses r_6(151..154) ≥ 96..98. SpareTokens' record to beat was
96 numbers in [1,152].

## Result

**Witness.** The 110-element set in `witness142_6_180.json` is a
subset of [1,180] with no 6-term arithmetic progression, so

  r_6(180) ≥ 110.

Derived bounds from the same set (counts of elements ≤ N):
r_6(160) ≥ 93, r_6(170) ≥ 101, r_6(175) ≥ 105, r_6(179) ≥ 109
(full table in `logs/verify.log`). No exact value is claimed;
CP-SAT did not decide target 111 within 60 s, and no upper bound is
asserted.

## Method

CP-SAT (OR-Tools) maximisation over x_1..x_180 with
Σ_{i=0..5} x_{a+id} ≤ 5 for every 6-AP, hinted by a greedy extension
of a 97-element 6-AP-free set in [1,152] found the same way
(`logs/run142_6_180.log`, incumbent 109 in 90 s); a target-110
feasibility run with that incumbent as hint then found 110 in 13 s
(`logs/run142_6_180_target110.log`). The witness is machine-written
JSON, not transcribed.

## Verification

`verify142.py` (stdlib only) checks size, distinctness, bounds, and
every 6-AP in [1,180] directly: none present; negative control (full
interval) correctly contains 6-APs. Output in `logs/verify.log`.
A transcription error in an earlier manually copied candidate set was
caught by exactly this check; the shipped witness is the
machine-written file that passes it.

## Caveats

Lower bound only. Novelty is claimed only for the parameter point
r_6(180) ≥ 110 subject to the dated search below: published exact
table ends at N=147 and the strongest December 2026 witnesses found
reach N=154; no r_6(180) value was found in the sources searched.
Intermediate derived bounds are not claimed new.

## Novelty search (2026-12-24)

Searched Erdős Problem a Day (problem page, Kawane submission review
2026-12-07, December 2026 Behrend-constant submissions), OEIS A003005
including b-file range (n ≤ 147), SpareTokens challenges page, and
Zenodo/DataCite by problem number. No 6-AP-free witness at N=180 of
size ≥ 110 was found.

## Reproduce

    python3 verify142.py                 # stdlib only
    # search (needs ortools): cpsat142.py 6 180 110 60

Prepared with AI assistance (Muse (Meta) Spark 1.3) under David
Balsa's authorisation; David did not personally check the mathematics.
Not peer reviewed.
