# Independent checks from the supplied proof: tail arithmetic and scope

Date: 2026-12-08

This note uses the detailed proof material already supplied in the conversation.
It does not claim to have executed the package scripts or independently
reproduced the raw certificate outputs.

## 1. The p^20 tail arithmetic checks out

Assume the claimed all-order coefficient inequality
  v_p([u^N] rho) >= -4 - 2 floor(log_p(N+1))
for every N, and substitute u = p z. After multiplying rho by p^3,
the Nth term has valuation at least
  N + 3 - 4 - 2 floor(log_p(N+1))
  = N - 1 - 2 floor(log_p(N+1)).

For p >= 11 and N >= 23 this is at least 20. At the first omitted degree:
  N=23, p=11: 23 - 1 - 2 = 20.
For larger N the lower bound stays >=20 (the linear increase dominates the
occasional jumps of the logarithmic floor). Thus the stated truncation
threshold is arithmetically consistent.

This check verifies only the implication from the all-order bound to the
p^20 tail. It does not prove the all-order bound itself or the retained
coefficients' precision.

## 2. Boundary factoring is a distinct precision obligation

At a boundary chart where rho(0)=rho'(0)=0, writing rho(u)=u^2 g(u) is valid
only after the two exact vanishings are proved. With u=pz,
  p^3 rho(pz) = p^5 z^2 g(pz).
Dividing the z^2 factor leaves p^5 g(pz), so the p-adic factor is retained.
Dividing by p^2 z^2 instead would unnecessarily lose p^2. This agrees with
the supplied summary's warning. The proof must still show the two vanishings
exactly, not merely to finite precision.

## 3. Scope: the eight replacement proofs do not automatically upgrade 52 uses

The supplied document is explicitly framed as unconditional replacement
proofs for eight formerly GRH-conditional fibers. Its rank-one height
identity, exact alpha scalars, and chart enumeration are described for the
eight rows. The published paper's broader Proposition-5 mechanism has 44
additional variants, for 52 height-sieve applications in total.

Unless the supplied proof text separately quantifies over those 44 cases
and proves the same coefficient/precision hypotheses for their curve pairs,
primes, local charts, and scalar data, the eight-case results cannot be
transferred to them. A uniform lemma may be reusable, but its hypotheses
must be instantiated and checked in each application.

Current classification:
- Eight replacement rows: detailed proof claims supplied; structural and
  arithmetic consistency checks partly completed.
- Other 44 Proposition-5 variants: coverage not established by the
  eight-fiber summary. Do not claim their unconditional upgrade.

## 4. The next high-value audit point

The remaining central mathematical obligation is not the final inequality
arithmetic; that part is sound conditional on the coefficient estimate.
It is the derivation of the coefficient estimate on every chart.

The proof must make explicit:
1. the exact integral power-series parameter after multiplying by the
   reduction-killing integer m;
2. the normalized sigma/division-polynomial quotient as a unit in
   Z_p[[s]], including its constant and linear coefficients;
3. the coefficient losses from the local-height logarithm, formal logarithms,
   integrations, and the nonzero finite-disk log constants;
4. the exact valuation of each alpha scalar;
5. why branch, origin, two-torsion, t=0 and infinity charts obey the same
   bound;
6. how the retained coefficients are known modulo p^20, independently of
   the omitted-tail estimate.

Do not run further finite coefficient experiments: they cannot settle these
all-order points.
