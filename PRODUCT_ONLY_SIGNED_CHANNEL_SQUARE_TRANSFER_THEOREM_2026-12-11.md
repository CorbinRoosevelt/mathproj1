# M-146: signed-channel square transfer for the product-only coordinate

**Date:** 2026-12-11  
**Status:** hand-proved necessary theorem in the product-only normal form; local exact-exponent regression passed. Candidate-new cross-program synthesis relative to the inspected corpus only.  
**Scope:** a hypothetical primitive perfect cuboid in the product-only branch, with the product-only/master-tuple crosswalk and corrected support split stated below. This is not a theorem about arbitrary triples satisfying only the radicand-square condition.

## 1. Target and notation

Use the product-only coordinates attached to the odd edge \(A\):
\[
x=E-B,\qquad y=F-C,\qquad z=D-G,
\]
where
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+G^2.
\]
They satisfy
\[
x\bar x=y\bar y=z\bar z=A^2,\qquad
\bar x=E+B,\quad \bar y=F+C,\quad \bar z=D+G.
\]
In the ordered product-only branch, \(x>y>z>0\), the coordinates are odd and primitive, and \(y^2\ne xz\).

Put
\[
m=xyz,\quad
S=x^2+y^2-z^2,\quad
Q=x^2z^2+y^2z^2-x^2y^2,
\]
\[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2)=\kappa^2,\qquad
h=\gcd(m,\kappa).
\]
The corrected product-only normalization gives
\[
m=hr^2,\quad \kappa=hk,\quad
S=(r^2-k)s^2,\quad h^2(r^2+k)=s^2Q,
\]
and the cuboid equation is
\[
A^2(m-\kappa)=mS.
\]
Write
\[
h=h_1h_0,\qquad s=h_1s_0,
\]
where \(h_1\) is the full prime-power part of \(h\) supported on primes dividing exactly one of \(x,y,z\), and \(h_0=h/h_1\) is supported on primes dividing exactly two coordinates. The corrected support theorem gives
\[
\gcd(h,s)=h_1,\quad \gcd(h_0,s_0)=1,\quad
r^2=m/h,\quad \gcd(r,s_0)=1.
\]
Define the \(z\)-only part
\[
h_{1,z}:=\gcd(h_1,z).
\]

In the master tuple \((a,b,m_0,n)\), write the four pairwise-coprime signed gcd factors
\[
d_{++}=\gcd(a+b,m_0+n),\quad
d_{--}=\gcd(a-b,m_0-n),
\]
\[
d_{+-}=\gcd(a+b,m_0-n),\quad
d_{-+}=\gcd(a-b,m_0+n).
\]
The established crosswalk gives
\[
g=d_{++}d_{--}d_{+-}d_{-+},\qquad
h_{1,z}\mid d_{++},
\]
and the exact complementary factor
\[
q_1:=\gcd(r,d_{++}).
\]

For a positive integer \(N\), let
\[
N_{++}:=\prod_{p\mid d_{++}}p^{v_p(N)}
\]
be its full \(d_{++}\)-supported part. In particular, \(r_{++}\) and \(z_{++}\) denote these parts of \(r\) and \(z\).

## 2. Theorem (M-146)

For every hypothetical primitive perfect cuboid in this product-only normal form, both exact identities hold:
\[
\boxed{\displaystyle z_{++}=h_{1,z}\,r_{++}^{\,2},}
\tag{M-146a}
\]
and
\[
\boxed{\displaystyle \gcd(z,d_{++})
=h_{1,z}\,q_1
=\gcd(h_1,z)\gcd(r,d_{++}).}
\tag{M-146b}
\]
Equivalently, there is an integer \(z_\perp\) with
\[
\gcd(z_\perp,d_{++})=1,\qquad
\boxed{\displaystyle z=h_{1,z}\,r_{++}^{\,2}z_\perp.}
\]
Thus the entire \(d_{++}\)-supported squareclass of \(z=D-G\) is exactly the squareclass of its one-coordinate \(h_1\)-content:
\[
[z_{++}]=[h_{1,z}]\quad\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.
\]

A useful weaker corollary, in the notation already used by the support-split note, is
\[
\boxed{\displaystyle
\gcd(r,d_{++})^2\,\gcd(h_1,z)\mid z.}
\tag{1}
\]
This strengthens the previously recorded \(q_1^2\mid z\): it retains the additional \(z\)-only common-content factor and, more importantly, identifies the full \(d_{++}\)-supported square root as \(r_{++}\), not merely its truncation \(q_1\).

## 3. Proof

Fix an odd prime \(p\mid d_{++}\). Put
\[
\alpha=v_p(a+b),\quad \gamma=v_p(m_0+n),\quad
e=\min(\alpha,\gamma),\quad M=\max(\alpha,\gamma).
\]
The local exponent allocation in the corrected product-only/master-tuple crosswalk has two main cases.

### Case I: \(\alpha\ne\gamma\)

If \(p\mid z\), the strict-gap row of the local table gives
\[
v_p(z)=2M,\qquad v_p(r)=M,\qquad v_p(h_{1,z})=0.
\]
Hence
\[
v_p(z)=v_p(h_{1,z})+2v_p(r).
\]
If \(p\nmid z\), the same row gives \(v_p(r)=v_p(h_{1,z})=v_p(z)=0\), so the identity still holds.

### Case II: \(\alpha=\gamma=e\)

Put \(\beta=v_p(\kappa)\) and \(c=v_p(z)\). The equal-gap local table has three subcases.

- If \(\beta<c\), then
  \[
  \beta+c=2e,\quad v_p(h_{1,z})=\beta,\quad
  v_p(r)=e-\beta.
  \]
  Therefore \(v_p(z)=c=\beta+2(e-\beta)\).

- If \(\beta>c\), then
  \[
  c=e,\quad v_p(h_{1,z})=e,\quad v_p(r)=0,
  \]
  so \(v_p(z)=v_p(h_{1,z})+2v_p(r)\).

- If \(\beta=c\), then
  \[
  v_p(h_{1,z})=c,\quad v_p(r)=0,
  \]
  and the same identity holds.

Thus, in every case and for every prime \(p\mid d_{++}\),
\[
\boxed{v_p(z)=v_p(h_{1,z})+2v_p(r).}
\tag{2}
\]

In addition, the same local cases give the exact minimum-exponent identity
\[
\boxed{v_p(\gcd(z,d_{++}))
=v_p(h_{1,z})+v_p(q_1).}
\tag{3}
\]
Indeed, in the strict-gap case with \(p\mid z\), both sides equal \(e\), and with \(p\nmid z\) both sides are zero. In the equal-gap cases \(\beta<c\), \(\beta>c\), and \(\beta=c\), the two sides are respectively \(e\), \(e\), and \(c\).

Multiplying (2) over \(p\mid d_{++}\) gives \(z_{++}=h_{1,z}r_{++}^2\), while multiplying (3) gives M-146b. Finally, \(q_1=\gcd(r,d_{++})\) divides \(r_{++}\), so (2) also gives the divisibility (1). \(\square\)

## 4. Relation to the E1 signed Gaussian channels

The four \(d_{\pm\pm}\) are not arbitrary labels: the master-tuple crosswalk identifies
\[
g_-=d_{++}d_{--},\qquad g_+=d_{+-}d_{-+},
\]
the two disjoint signed Gaussian gcd channels. M-146 singles out the \(d_{++}\)-component of the product-only coordinate \(z\), and gives its exact squareclass in terms of the one-coordinate support factor \(h_1\).

There is also an exact gcd-energy corollary. The corrected crosswalk gives
\[
d_{++}=\gcd(s,d_{++})q_1,
\]
while the local support classification gives \(\gcd(z,d_{--})=\gcd(s,d_{--})=1\). Combining these facts with M-146b yields
\[
\boxed{\displaystyle
\gcd(z,g_-)\,\gcd(s,g_-)=h_{1,z}d_{++}.}
\tag{4}
\]
Thus the product of the two common contents of the product-only coordinates \(z=D-G\) and \(s\) in the negative signed Gaussian channel is exactly the signed factor \(d_{++}\), weighted by the one-coordinate content \(h_{1,z}\). This is an additional compact form of the same primewise allocation, not a separate nonexistence argument.

This is a more precise bridge than the previously recorded divisibility \(q_1^2\mid z\):
- the \(d_{++}\)-supported part of \(z\) is not merely divisible by a square;
- after removing the exact one-coordinate content \(h_{1,z}\), it is a square at every prime in that signed channel;
- its square root is the full \(d_{++}\)-supported part of \(r\), which can be strictly larger than \(\gcd(r,d_{++})\).

This creates a concrete next interface with E1: determine whether the simultaneous master-square and E1-square conditions constrain \(h_{1,z}\) further, or force its squareclass to be trivial. M-146 itself does not make either assertion.

## 5. Literature and novelty assessment

Targeted inspection was made of:
1. Peschmann, *Odd-exponent blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, especially §§2 and 4.5, for the master tuple, canonical expressions, and signed Gaussian gcd channels;
2. Kantharr/PerfectCuboidResearch, especially lean/PerfectCuboid/Master.lean and Valuation.lean, for the product-only radicand reduction and the two-coordinate valuation cases;
3. the repository's corrected product-only support/master-tuple crosswalk and cross-gcd trident theorem, which supply the \(h_{1,z}\), \(r\), and \(d_{++}\) allocations.

The inspected sources contain the ingredients separately: product-only radicand and local two-variable valuation lemmas; master-tuple signed gcd factors; and the product-only/master-tuple crosswalk. I did not locate the exact primewise identities (2) and (3), the resulting d_{++}-supported square decomposition and gcd decomposition, or the signed-channel gcd-energy product (4), in those sources or in targeted web searches. Accordingly, M-146 is recorded as a **candidate-new cross-program theorem relative to the inspected corpus**, not as an absolute priority claim. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

Primary references:
- Peschmann: https://arxiv.org/abs/2605.00573
- Kantharr source: https://github.com/Kantharr/PerfectCuboidResearch
- Product-only/master-tuple crosswalk: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md
- Corrected valuation source: PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md

## 6. Evidence, limitations, and next target

**Evidence:** the proof is a hand composition of the explicit primewise cases in the corrected support/master-tuple crosswalk. The companion script m146_signed_channel_square_transfer_audit.py passed 2,385 exact local exponent cases. The script is a regression of the transcribed cases; it is not an independent proof of the valuation table, not a cuboid search, and not a Lean build.

**Scope limitation:** this is a necessary theorem for the product-only branch under the stated crosswalk. The external Kantharr Lean project was source-inspected, not independently built here. The result does not by itself eliminate that branch or assert a global theorem outside the normal form.

**Global force:** a strict new necessary squareclass condition; no support stratum is eliminated, and neither E1 nor perfect-cuboid nonexistence is proved.

**Next bottleneck:** combine (2) with the E1 normalized factors \(R/H\) and \(L/H\), and determine whether the \(d_{++}\)-supported squareclass \(h_{1,z}\) is constrained by the complementary \(d_{+-},d_{-+},d_{--}\) channels. Do not assume \(h_{1,z}=1\) or square without proof.
