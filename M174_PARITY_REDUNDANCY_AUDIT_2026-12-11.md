# M-174 parity redundancy audit — the two recovered endpoint bits are one bit

**Date:** 2026-12-11  
**Type:** exact correction/clarification to the interpretation of M-174.  
**Status:** hand proof. The M-174 identities are correct, but calling the recovery a two-bit completion can suggest two independent bits. They are not independent.

## 1. Question

M-174 combines
[
v_2(W_C)\equiv\epsilon+m\pmod2,
\qquad
v_2(\mathcal L_6/\Pi_{18})\equiv M-1\pmod2,
]
where
[
m=\min(v_2(B),v_2(C)),\quad
M=\max(v_2(B),v_2(C)),\quad
\epsilon=\mathbf1_{v_2(B)<v_2(C)}.
]
It says the pair recovers the parities of both even-edge valuations. The natural follow-up question is:

> **Are these genuinely two independent parity bits, or does the primitive Pythagorean structure already force the smaller and larger even-edge valuations to have the same parity, making one of the two cross-network coordinates redundant?**

**Answer:** the latter. The two identities are both correct, but they encode the same parity bit with known offsets.

## 2. Primitive Pythagorean constraint

Let \(e=\gcd(B,C)\). The triple
[
(B/e,C/e,G/e)
]
is primitive. In every primitive Pythagorean triple, one leg is odd and the other is divisible by 4. Therefore
[
\{v_2(B/e),v_2(C/e)\} = \{0,2k\}
\quad\text{for some }k\ge1.
]
Since \(v_2(e)=m\), it follows that
[
\boxed{M-m=2k\ge2,\qquad M\equiv m\pmod2.}
\tag{1}
]
This is an elementary primitive-Pythagorean fact, not a new cuboid theorem.

## 3. The apparent two-bit recovery collapses to one bit

M-173's exact global squareclass identity is
[
[\mathcal L_6/\Pi_{18}]=[NP],
\]
and the valuation calculation gives
[
v_2(\mathcal L_6/\Pi_{18})
\equiv M-1
\equiv m-1\pmod2
\tag{2}
]
by (1).

M-100 gives
[
v_2(W_C)\equiv\epsilon+m\pmod2.
\tag{3}
]
Using \(M\equiv m\), equations (2)–(3) imply the exact compatibility
[
\boxed{
v_2(W_C)+v_2(\mathcal L_6/\Pi_{18})
\equiv\epsilon+1\pmod2.
}
\tag{4}
]
Equivalently,
[
v_2(W_C)\equiv
\epsilon+v_2(\mathcal L_6/\Pi_{18})+1\pmod2.
]
Thus once the ordering bit \(\epsilon\) is known, either M-100's individual quarter-character coordinate or M-173's quotient determines the parity of both \(m\) and \(M\). The second coordinate is an independent *verification channel*, not an independent endpoint-parity bit.

The M-174 recovery formula remains valid:
[
m\equiv v_2(W_C)+\epsilon,\qquad
M\equiv v_2(\mathcal L_6/\Pi_{18})+1\pmod2.
]
But the right sides are forced equal. No two-dimensional parity information is being recovered.

## 4. What remains genuinely distinct

The redundancy is only at the parity level. M-138's residue condition
[
q_Bq_C\equiv5\pmod8\iff m=2
]
distinguishes the exact boundary value \(m=2\) from \(m\ge3\), which cannot be recovered from the parity bit alone. M-135's gap dichotomy and M-138's atom residue therefore retain information not contained in (2)–(4).

This audit does **not** show that M-138 or M-135 is redundant. It only corrects the interpretation of the two parity coordinates in M-174.

## 5. Literature boundary

The primitive-Pythagorean input is classical: the Euclidean parametrization has even leg \(2rs\) with \(r,s\) of opposite parity, hence that leg is divisible by 4. A concise source stating the primitive-triple parametrization and the even-leg structure is Keith Conrad, *Pythagorean Triples*, Theorem 1.2; see https://kconrad.math.uconn.edu/blurbs/ugradnumthy/pythagtriple.pdf. The standard congruence proof is modulo 4. Roberts (2010) also records strong 2-adic segment divisibility constraints for a hypothetical perfect cuboid: https://austms.org.au/wp-content/uploads/Gazette/2010/Mar10/37%281%29Web.pdf.

The literature supplies the primitive-Pythagorean parity fact and adjacent cuboid 2-adic restrictions. The redundancy equation (4) is supplied here by composing that fact with M-100 and M-173. It is a correction/clarification of the repository's own cross-network interpretation, not a new external theorem or a cuboid obstruction.

## 6. Scope

All statements are conditional on the hypothetical primitive perfect-cuboid setup of M-100/M-173. The proof uses no E1 hypothesis and gives no existence or nonexistence result. M-174's squareclass identities stand; the only correction is interpretive: **two displayed recovery formulas, one underlying parity bit**.
