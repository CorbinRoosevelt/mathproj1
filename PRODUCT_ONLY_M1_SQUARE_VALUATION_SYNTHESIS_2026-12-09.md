# Product-only branch: exact valuation synthesis for \(m_1\)

**Date:** 2026-12-09  
**Status:** proved hand deduction from existing identities/valuation lemmas; novelty unassessed.  
**Coverage:** necessary condition for every hypothetical cuboid in the product-only normal form.

## Target card

- **Universal target:** exclude every primitive perfect cuboid.
- **Branch covered:** \(x>y>z>0\), \(x,y,z\) odd, \(\gcd(x,y,z)=1\), \(y^2\ne xz\), \(R=\kappa^2\), \(Q>0\), and \(A^2(m-\kappa)=mS\).
- **Definitions:**
  \[
  m=xyz,\quad S=x^2+y^2-z^2,\quad
  Q=x^2z^2+y^2z^2-x^2y^2,
  \]
  \[
  R=(x^2+y^2)(x^2-z^2)(y^2-z^2),\quad
  h=\gcd(m,\kappa),\quad m_1=m/h.
  \]
- **Bottleneck:** determine whether the simultaneous square conditions \(m_1\in\mathbb Z^2\) and \(e=S/(m_1-\kappa/h)\in\mathbb Z^2\), together with the no-bad-prime criterion, can ever occur in the product-only branch.
- **Falsifier:** an exact product-only triple satisfying all of those conditions and no bad prime.

## Theorem

If a perfect cuboid exists in this branch, then
\[
\boxed{m_1=\frac{xyz}{\gcd(xyz,\kappa)}\text{ is a perfect square}.}
\]
Moreover, with
\[
k_1=\kappa/h,\qquad d=m_1-k_1,\qquad e=S/d,
\]
one has \(d\mid S\), \(e\) is an integer square, and
\[
A^2=m_1e.
\]

This does not eliminate the branch. It proves that every prime valuation in \(m_1\) must be even, including primes supported on exactly two coordinates.

## Proof

Use the identities from the branch equation and \(\kappa^2=R\):
\[
A^2Q=m(m+\kappa),\qquad A^2(m-\kappa)=mS.
\]
Let \(p\mid m\). Since \(\gcd(x,y,z)=1\), \(p\) divides exactly one or exactly two of \(x,y,z\). Write \(v=v_p\). Since \(h=\gcd(m,\kappa)\),
\[
v(m_1)=v(m)-\min\{v(m),v(\kappa)\}.
\]

### Case 1: \(p\) divides exactly one coordinate

Suppose \(p^a\parallel x\) and \(p\nmid yz\). Then
\[
Q\equiv y^2z^2\not\equiv0\pmod p.
\]
Put \(b=v(\kappa)\). The identity \(A^2Q=m(m+\kappa)\) gives:
- if \(b<a\), then \(v(A^2)=a+b\), while \(v(m_1)=a-b\); these have the same parity;
- if \(b\ge a\), then \(v(m_1)=0\).

Since \(A^2\) is a square, \(v(m_1)\) is even. If the unique coordinate divisible by \(p\) is \(y\) or \(z\), use respectively
\[
Q\equiv x^2z^2\pmod p,\qquad Q\equiv -x^2y^2\pmod p.
\]
The same argument applies.

### Case 2: \(p\) divides exactly two coordinates

Suppose first \(p\mid x,y\), \(p\nmid z\), and put \(a=v(x)\), \(b=v(y)\). Then
\[
S\equiv-z^2\not\equiv0\pmod p,\qquad
U=(x^2-z^2)(y^2-z^2)\not\equiv0\pmod p.
\]
If \(a\ne b\), the valuation of \(x^2+y^2\) is \(2\min(a,b)\), so
\[
v(\kappa)=\min(a,b).
\]
The branch equation gives
\[
v(A^2)=a+b-\min(a,b)=\max(a,b)=v(m_1).
\]
Thus this exponent is even.

If \(a=b=e_0\), write \(x=p^{e_0}x_0\), \(y=p^{e_0}y_0\), with \(p\nmid x_0y_0\). If \(p\mid x_0^2+y_0^2\), the source's exact bad-pair lemma says \(p^{e_0}\nmid A^2\), contradicting the cuboid divisibility \(x\mid A^2\). Therefore \(p\nmid x_0^2+y_0^2\). It follows that \(v(\kappa)=e_0\), and the branch equation gives
\[
v(A^2)=e_0=v(m_1).
\]
Again this exponent is even.

For the pairs \((x,z)\) and \((y,z)\), replace the plus form by \(x^2-z^2\) or \(y^2-z^2\). The remaining factor in \(R\) and \(S\) are \(p\)-adic units, so the same argument applies.

Every prime exponent in \(m_1\) is therefore even, proving that \(m_1\) is a square.

Finally, \(m=hm_1\), \(\kappa=hk_1\), and the branch equation gives
\[
A^2(m_1-k_1)=m_1S.
\]
Because \(\gcd(m_1,k_1)=1\), also \(\gcd(m_1,m_1-k_1)=1\). Hence \(d=m_1-k_1\) divides \(S\), and
\[
A^2=m_1(S/d)=m_1e.
\]
Since both \(A^2\) and \(m_1\) are squares, \(e\) is an integer square.

## Relation to the external research

This is a synthesis of the source-level identities \`A_sq_mul_Q\`, \`onevar\`, \`twovar_lt\`, \`twovar_eq_good\`, and \`twovar_eq_bad\` in \`Kantharr/PerfectCuboidResearch\`. The external source's Route F already tests \(m_1\) and \(e\) for squareness. This note does **not** claim novelty or priority. Its added value is to make the two-variable valuation cases explicit in the \(m_1\)-square deduction and to record a reproducible independent exact-arithmetic audit.

The external Lean project was inspected but not built independently. The hand proof above is the stated evidence for the theorem; the audit script is only a finite consistency check.

## Exact audit

The companion \`product_only_m1_valuation_audit.py\` enumerates odd primitive product-only triples through \(x\le1500\) with \(R\) square and \(Q>0\). It checks the exact rational valuation formulas in both support cases for every prime dividing \(xyz\). Passing the audit is not a proof of the theorem and does not establish novelty.


## Finite diagnostic execution (2026-12-09)

The companion audit script was executed through \(x\le1500\). All assertions passed, with counts:
- 20 \(R\)-square, \(Q>0\), \(m>\kappa\) candidates;
- 51 one-coordinate prime instances with \(v_p(\kappa)<v_p(m)\);
- 4 one-coordinate prime instances with \(v_p(\kappa)\ge v_p(m)\);
- 13 two-coordinate unequal-valuation instances;
- 13 two-coordinate equal-good instances;
- 1 two-coordinate equal-bad instance;
- 82 prime instances total.

This is a bounded consistency check of the local valuation formulas, not a proof. The scan does not filter candidates by requiring \(A^2=mS/(m-\kappa)\) to be a rational square. Its four one-coordinate \(v_p(\kappa)\ge v_p(m)\) instances are therefore diagnostics of the invalid “all three R-factors are units” inference, not counterexamples to the full cuboid branch. The exact witness and corrected support normalization are documented in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.


## Cross-program links (second-generation)

Cross-program links: PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md is the corrected support foundation; CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md identifies the unique possible partial-coordinate atom; ATOM_VISIBILITY_MATRIX_2026-12-09.md packages that information as selector P. The next bridge is the translation of m_1 square valuations into master-tuple signed factors and E1.


## Graph-theoretic crosslink

See [K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md): the six gcd atoms are the edges of (K_4). This note's incidence/character/selector data can be read as cycle-space, cut-space, star-at-(A), or residual-triangle data as specified there. The graph interpretation is support-level and does not upgrade this note's result into a global cuboid obstruction.
