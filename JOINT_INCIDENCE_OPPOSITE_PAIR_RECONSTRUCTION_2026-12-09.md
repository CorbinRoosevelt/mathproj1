# Joint incidence–opposite-pair matrix: a six-coordinate reconstruction theorem

**Date:** 2026-12-09  
**Status:** exact finite-dimensional theorem over `F_2`, derived from the existing M-19/M-20 matrices. It is a new *repository-level synthesis*; no claim of priority over the mathematical literature and no cuboid nonexistence result.

## 1. Why combine the two existing matrix pictures?

The repository already has two coordinate systems on the six pairwise-coprime gcd atoms, ordered
[
(u,v,e,q_A,q_B,q_C).
]

1. The physical K4 incidence matrix (M) records which atom divides each of (A,B,C,D).
2. The opposite-edge matrix (O) groups the six K4 edges into its three perfect matchings:
   [
   X=[u q_B],quad Y=[v q_C],quad Z=[e q_A].
   ]
3. The product-only selector (P) records the partial-coordinate supports (x\leftarrow v, y\leftarrow u, z\leftarrow q_A).

The earlier notes studied (M,P) and (O,H) separately. The new question is what happens when *all three views are imposed simultaneously*.

## 2. Exact matrices

[
M=egin{pmatrix}
1&1&0&1&0&0\
0&1&1&0&1&0\
1&0&1&0&0&1\
0&0&0&1&1&1
end{pmatrix},qquad
P=egin{pmatrix}
0&1&0&0&0&0\
1&0&0&0&0&0\
0&0&0&1&0&0
end{pmatrix},
]
[
O=egin{pmatrix}
1&0&0&0&1&0\
0&1&0&0&0&1\
0&0&1&1&0&0
end{pmatrix}.
]

All ranks and kernels below are over (mathbb F_2). Direct Gaussian elimination gives
[
\operatorname{rank}(M)=3,qquad
\operatorname{rank}\binom MP=5,qquad
\operatorname{rank}\binom MO=4,
]
but
[
oxed{\operatorname{rank}\begin{pmatrix}M\\P\\O\end{pmatrix}=6.}
]

In fact, the full rank-six conclusion already holds if only the first two rows of (O) are appended:
[
\operatorname{rank}\begin{pmatrix}M\\P\\O_1\\O_2\end{pmatrix}=6.
]
Thus the third opposite-pair parity is redundant *after* physical incidence, product-only visibility, and the other two opposite-pair parities are known.

## 3. What the kernels say

The previously known M-19 kernel is
[
\ker\binom MP
=\langle(0,0,1,0,1,1)\rangle
=\langle[e q_B q_C]\rangle.
]
In the K4 picture this is exactly the triangle (B-C-D-B): its three edges are (e=BC,q_B=BD,q_C=CD). This is not just an arbitrary residual square class; it is the unique cycle left invisible by the odd-vertex star selector (P).

By contrast,
[
\ker\binom MO
=\left\langle
(1,0,1,1,1,0), (0,1,1,1,0,1)
\right\rangle.
]
The opposite-pair compression alone does not resolve physical incidence. It leaves a two-dimensional ambiguity.

The joint map has trivial kernel:
[
\boxed{\ker\begin{pmatrix}M\\P\\O\end{pmatrix}=0.}
]

**Interpretation:** the physical lengths, the three product-only partial-coordinate labels, and the opposite-edge pair products together recover all six atom parities. Neither of the two compressed views alone does this.

## 4. Relation to the Beauville character plane

The derived-triangle character matrix factors as
[
T=HO,qquad
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}.
]
Since (H) has rank two and kernel (\langle(1,1,1)\rangle), the three Beauville characters only see the pairwise products (XY,YZ,XZ), not the common twist (XYZ).

The total six-atom class
[
L=[uveq_Aq_Bq_C]=XYZ
]
fixes that common twist, as already recorded in M-20. The present joint theorem is different: it recovers the *six atom coordinates* by combining (M,P,O), rather than recovering only the three opposite-pair classes from (T) and (L).

This distinction matters. The K4 cycle-space kernel, the (H)-map common-twist kernel, and the M-19 residual triangle are three different kernels of three different maps. They must not be conflated.

## 5. New arithmetic target: lift parity reconstruction to valuations

For each odd prime (p), the matrices act on
[
\omega_p=(v_p(u),v_p(v),v_p(e),v_p(q_A),v_p(q_B),v_p(q_C))\pmod2.
]
The joint rank-six theorem reconstructs this parity vector from the three views. But the global cuboid problem needs more than parity:

- M-18 says whether (pmid N=\operatorname{sf}(ABCD/2)) is governed by a valuation *gap* on the K4 edge carrying (p), or by the lone vertex valuation if (p) is on no atom edge.
- Kummer-T says, in its specified rank-two branches, exactly one half-angle coordinate (t_i) has nonzero (p)-valuation, and its sign selects a signed Euclid factor.
- Product-only support says which of (x,y,z) can be partial when (pmid A).

The still-missing map is therefore not merely atom parity to Kummer index. It is a valuation-level map
[
(\text{K4 edge},\text{valuation gap},\text{product-only partial coordinate})
\longrightarrow
(i(p),\operatorname{sgn}v_p(t_i),\Delta_i^\pm).
]
The rank-six result tells us that the *support labels* are not inherently underdetermined once all three projections are used. It does **not** prove that these labels determine the Kummer index or valuation sign; that requires substituting the exact rational formulas for (t_i) and handling cancellation in their denominators.

## 6. Exact scope and verification

A small independent script, `joint_incidence_opposite_pair_audit.py`, performs Gaussian elimination over (mathbb F_2), checks all displayed ranks and kernels, and verifies (T=HO). The result is a finite matrix identity and can be checked without conjectures or numerical searches.

No claim is made that this proves E1, excludes a Kummer branch, identifies a prime-to-half-angle bijection, or solves the perfect-cuboid problem. Novelty relative to the external literature remains unverified. The next mathematical step is the valuation-level lift described in §5.


## 7. Minimal six-row basis and explicit decoder (M-22)

The rank-six stack can be reduced to six observations: M_A,M_B,M_C,P_v,P_u,O_1. Writing these as (a,b,c,U,V,X), the atom parity vector is recovered by
\[
(u,v,e,q_A,q_B,q_C)=(U,V,b+V+X+U,a+U+V,X+U,c+b+V+X).
\]
This is a minimal basis because six independent binary coordinates require at least six scalar observations. The companion audit tests all 64 parity vectors. This does not lift the decoder to integer valuations or the Kummer-T allocation map.
