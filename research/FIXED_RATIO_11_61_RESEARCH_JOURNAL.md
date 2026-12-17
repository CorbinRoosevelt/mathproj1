# 11/61 fixed-ratio research journal

**Purpose.** This is the persistent working conversation for successive research sessions on whether a perfect cuboid can have an edge/body-diagonal ratio of 11/61. It is deliberately a research log, not a polished proof and not a numbered claim ledger.

**Standing instruction to every future research session:** Read this file first, then read `FIXED_RATIO_LEDGER.md` and `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` (and check the current repository state) before doing mathematics. Continue from the latest entry. Do not ask the user to re-authorize continuation. Choose the next mathematically justified task, carry it through as far as possible, and record the result and next task here. Never manufacture progress, never silently upgrade exploratory work to a theorem, and never reuse an abandoned argument without repairing its exact defect.

## Research protocol

1. **Claim statuses are mandatory.** Mark each substantive statement as:
   - **Proved:** complete derivation with hypotheses and exceptional cases.
   - **Computationally verified:** reproducible computation with explicit finite scope or certified hypotheses.
   - **Exploratory:** plausible route or unfinished derivation.
   - **Refuted/abandoned:** invalid argument, with the precise failure recorded.
2. **Audit before dependency.** No downstream argument may rely on an exploratory or unaudited claim. Independently rederive key identities; check signs, units, gcds, parity, denominators, zero cases, and converse implications.
3. **Try to falsify.** Search for counterexamples to intermediate lemmas, not merely examples supporting them. Use exact arithmetic whenever possible.
4. **A calculation must have a target.** Before a new line of attack, state what it could prove and what it would eliminate. Afterwards state what it actually establishes. More congruences are not automatically progress.
5. **Descent means strict decrease.** Identify the positive integer measure and prove it decreases. Divisibility observations alone are not a descent.
6. **Computational honesty.** Record code/commands, versions, hypotheses, and bounds. Finite searches are not universal proofs. Never report ranks, Selmer groups, point classifications, or certificates that were not actually computed and checked.
7. **Preserve negative knowledge.** Keep failed approaches and their failure modes. Do not quietly revive them.
8. **Repository discipline.** Integrate results into the existing fixed-ratio ledger and this journal. Do not create a new M-number for this case. Update the repository index/catalog if the repository convention requires it.
9. **Session closeout.** Every entry ends with: proved this session; exploratory/unresolved; errors corrected; next concrete task.

## Stable mathematical starting point

The target is a perfect cuboid with one edge (11k) and body diagonal (61k). The opposite face diagonal is forced to be (60k), so the other two edges (B,C) satisfy
[
B^2+C^2=3600k^2.
]
Writing (g=gcd(B,C)), (B=ga,C=gb), gives the exact reversible system
[
\boxed{
a^2+b^2=H^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad
\gcd(a,b)=1,
}
\tag{R}
]
with positive integers. Conversely, every positive integer solution gives a cuboid with edges ((11H,60a,60b)) and body diagonal (61H). Full derivation: [fixed-ratio companion note](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).

By a direct finite residue calculation at (p=3,7,19), every solution of (R) satisfies
[
\boxed{399=3\cdot7\cdot19\mid ab.}
]
This is proved and recorded in the companion note. It is only a necessary condition; the coordinate-axis residue cases survive. Do not call it a contradiction or a descent.

After swapping (a,b), take (a) odd and (b) even; then ((a,b,H)) is a primitive Pythagorean triple.

The earlier Gaussian-integer exploration is explicitly **not proved**: its unit/conjugation/sign coverage and some valuation arguments were not established. Do not use its family or modulo-9 claims as premises unless independently repaired.

## Entry 1 — 2026-12-16: establish durable context and audit the curve direction

### Motivation

The previous work had an exact Diophantine reduction and one local support condition, but the conversation repeatedly restarted from partial context. This journal is intended to prevent rediscovery, repetition of failed arguments, and untracked changes in claim status.

### Exact genus-2 consequence (proved, but weaker than (R))

Set (x=a/b), (r=H/b), (s=M/b), (q=N/b). A rational solution of (R) yields
[
r^2=1+x^2,\
s^2=3721x^2+121,\
q^2=121x^2+3721.
]
Multiplying gives the necessary rational-point condition
[
Y^2=(x^2+1)(3721x^2+121)(121x^2+3721),
\quad Y=rsq.
\tag{G}
]
The polynomial is squarefree of degree six, so its smooth projective hyperelliptic model has genus 2. The implication from (R) to (G) is proved. The converse is **not** established: a square product does not imply that its three factors are individually rational squares. Thus determining (G(mathbb Q)) alone may not settle (R); the stronger simultaneous-square condition must be retained.

### Genus-5 complete-intersection direction (geometry claimed; arithmetic unresolved)

The projective closure of (R) is the intersection of three diagonal quadrics in (mathbb P^4):
[
a^2+b^2-H^2=0,\
3721a^2+121b^2-M^2=0,\
121a^2+3721b^2-N^2=0.
]
The previous session asserted that the curve is smooth of genus 5 and that forgetting each of the five coordinates gives five genus-one quotient curves. These are promising structural claims, but they must be independently checked before being used as established arithmetic input. In particular:
- Verify the diagonal complete-intersection smoothness criterion and all relevant (3\times3) minors directly.
- Verify that each coordinate-forgetting projection has degree two onto a smooth intersection of two quadrics, including exceptional/degenerate fibers.
- Derive explicit equations for the five quotient curves and their Jacobians; do not merely state that they are elliptic.
- Do not infer that separate rational points on the five quotients are compatible lifts to the original curve.
- No elliptic ranks, 2-Selmer groups, covering collections, or rational-point classification have been computed in this project as of this entry.

A previous conversational response cited Stoll-related material without a verifiable source record in the repository. Treat that citation and any literature-derived assertion as unverified until bibliographic details and the precise theorem are checked.

### Strategic assessment

The genus-2 curve is a cheap necessary consequence but may lose too much information. The genus-5 diagonal intersection potentially retains the full simultaneous-square problem and may have a Jacobian with exploitable quotient structure. The next work should prioritize an exact, audited derivation of the quotient maps and explicit genus-one models, then determine whether their arithmetic can constrain common lifts. In parallel, local analysis should be carried out on the full system (R), including the cases (a\equiv0) or (b\equiv0\pmod p), rather than only on the ratio chart where both are units.

### Closeout

**Proved / retained:** exact equivalence (R); (399\mid ab); implication (R) (Rightarrow) genus-2 curve (G); genus of (G) is 2 because its defining sextic is squarefree.

**Exploratory / requires audit:** genus-5 smooth complete-intersection description; five elliptic quotient/Jacobian strategy; any claimed isogeny decomposition or literature method.

**Refuted / not admissible as premises:** earlier Gaussian family and modulo-9 eliminations until full unit/sign/valuation audit is supplied.

**Next concrete task:** independently verify the genus-5 smoothness criterion and coordinate-forgetting quotient maps, and derive explicit equations for all five genus-one quotients. Then compute exact local restrictions on (R) at primes beyond 3, 7, and 19 only if they can distinguish surviving coordinate-axis cases or feed into a global descent.
