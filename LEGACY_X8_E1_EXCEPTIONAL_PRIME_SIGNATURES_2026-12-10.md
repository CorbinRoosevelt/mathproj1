# The modular exceptional-prime channels sharpen the E1 normalization signatures

**Claim:** M-103  
**Date:** 2026-12-10  
**Status:** exact consequence of the E1 normalization gcd factorization, M-75, M-92, and M-102. This is a conditional support refinement, not an obstruction.

## 1. E1 normalization data

Write the three E1 normalization gcds as
\[
h_A=gq_A,\qquad h_B=gq_B,\qquad h_C=gq_C,
\]
with
\[
q_A\mid g,\qquad \gcd(g,q_B)=\gcd(g,q_C)=1.
\]
M-75 gives the complete 5-adic support table from the unique 5-atom:
- \(q_A\): all three \(h_i\) are divisible by 5, with \(v_5(h_A)>v_5(h_B)=v_5(h_C)\);
- \(q_B\): only \(h_B\) is divisible by 5;
- \(q_C\): only \(h_C\) is divisible by 5;
- \(u,v,e\): all three valuations are equal, so the support is \(000\) or \(111\).

## 2. Refined 5-adic signatures when a weighted sum is divisible by 5

If 5 divides either fifth-factor weighted sum, M-92 forces \(5\mid B\). M-75 then restricts the unique 5-atom to the B-star
\[
\{v,e,q_B\}.
\]
M-102 identifies these three alternatives with modular twist channels:
\[
e\leftrightarrow d_1,\qquad q_B\leftrightarrow d_2,\qquad v\leftrightarrow d_3.
\]

The E1 normalization signatures therefore reduce to:

| Unique 5-atom / modular channel | E1 support \((h_A,h_B,h_C)\) |
|---|---|
| \(e\) / \(d_1\) | \(000\) or \(111\) |
| \(q_B\) / \(d_2\) | \(010\) |
| \(v\) / \(d_3\) | \(000\) or \(111\) |

Thus, conditional on a 5-divisor of a weighted sum, the only possible E1 support patterns are
\[
\boxed{000,\quad010,\quad111.}
\]
The \(001\) pattern allowed by the unconditional M-75 theorem is removed because its unique atom \(q_C\) is not in the B-star. The \(q_A\) pattern is likewise impossible because \(q_A\) is not in the B-star.

The two equal-support cases \(e\) and \(v\) remain indistinguishable from the binary support vector alone; their modular labels \(d_1\) and \(d_3\) retain the distinction.

## 3. The 3-adic E1 signature is always equal across the three normalizers

Every prime divisor of \(q_A,q_B,q_C\) is \(1\bmod4\), so
\[
3\nmid q_Aq_Bq_C.
\]
Therefore, without any weighted-sum hypothesis,
\[
v_3(h_A)=v_3(g)=v_3(h_B)=v_3(h_C).
\]
The 3-adic E1 support vector is always \(000\) or \(111\).

If 3 also divides a fifth-factor weighted sum, M-92 forces \(3\mid B\), and M-102 says that any common divisor with a modular twist class must occur through \(d_1/e\) or \(d_3/v\); the \(d_2/u\) channel is excluded. The E1 support vector nevertheless remains equal across all three coordinates, because all three q-atoms are 3-units.

## 4. Interpretation

This creates a three-layer support diagram:
\[
\text{weighted-sum prime}
\longrightarrow
\text{B-star atom}
\longrightarrow
\text{modular twist }d_i
\longrightarrow
\text{E1 normalization support}.
\]
At 5, the middle twist \(d_2\) is singled out by the E1 pattern \(010\), while the outer twists \(d_1,d_3\) both give equal support \(000/111\). At 3, all E1 normalizers have equal valuation, even though the possible modular overlap channels are only \(d_1,d_3\).

This is a sharper crosswalk of existing support information. It does not determine valuation magnitudes, the sign of a Kummer coordinate, or a Selmer obstruction.

## 5. Crosslinks

- M-75 — unique 5-atom and E1 normalization signatures.
- M-92 — weighted-sum prime support.
- M-102 — modular \(X(8)\) exceptional-prime channels.
- [E1 5-adic signature](E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md).
- [M-103 source note](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md).


## 6. Atom identity assurance (M-105)

The E1 factors \(q_A,q_B,q_C\) are exactly the physical K4 atoms \(\gcd(A,D),\gcd(B,D),\gcd(C,D)\). Thus the 5-adic B-star restriction in §2 is applied to the same \(q_B\) occurring in \(h_B=gq_B\), not to a distinct cross-gcd. See [M-105](E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md).
