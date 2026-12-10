# The atom-visibility matrix: a one-dimensional blind square-class direction

**Date:** 2026-12-09  
**Status:** exact finite-dimensional linear-algebra theorem on the six-atom incidence model. This is a new synthesis of the existing incidence and product-only crosswalks, not a cuboid obstruction and not an absolute novelty/priority claim.

## 1. Why another matrix is useful

The repository already has the physical edge/diagonal incidence matrix (M) and the derived-triangle character matrix (T). It established that (T) adds no row-space dimension to (M). The product-only analysis supplies a different kind of information: for a prime dividing the odd edge, the atom (v), (u), or (q_A) identifies the only coordinate (x), (y), or (z) that can carry an intermediate valuation.

The new calculation puts these two descriptions into one linear map. It answers a precise question:

> After recording (i) which physical lengths contain each gcd atom and (ii) which product-only coordinate can be partial, how much of the six-atom square-class data remains invisible?

Exactly one independent direction remains.

## 2. The three matrices

Order the six formal atom coordinates as
[
(u,v,e,q_A,q_B,q_C).
]
All matrices below are over (mathbb F_2), so a vector records the parity of the exponent of each atom in a formal square class.

The physical length-incidence matrix, with rows (A,B,C,D), is
[
M=
egin{pmatrix}
1&1&0&1&0&0\
0&1&1&0&1&0\
1&0&1&0&0&1\
0&0&0&1&1&1
end{pmatrix}.
]
The three derived-triangle gcd-character rows are
[
T=
egin{pmatrix}
1&1&0&0&1&1\
0&1&1&1&0&1\
1&0&1&1&1&0
end{pmatrix}.
]
As already proved in the connection atlas,
[
T_A=M_A+M_D,quad T_B=M_B+M_D,quad T_C=M_C+M_D.
]
Thus (T) is redundant once (M) is known.

Now encode the product-only *partial-coordinate selector*. The rows are ordered (x,y,z), and record respectively the atom (v,u,q_A):
[
P=
egin{pmatrix}
0&1&0&0&0&0\
1&0&0&0&0&0\
0&0&0&1&0&0
end{pmatrix}.
]
This is deliberately a selector, not a claim that every prime in the selected atom actually has intermediate valuation. The theorem says only that these are the unique atoms which *can* support a partial valuation in the corresponding coordinate.

## 3. Exact rank and kernel calculation

The ranks are
[
operatorname{rank}(M)=3,quad
operatorname{rank}(T)=2,quad
operatorname{rank}inom MT=3,
]
and, crucially,
[
oxed{operatorname{rank}egin{pmatrix}M\Pend{pmatrix}=5.}
]
Equivalently, adding the product-only selector contributes exactly two new independent binary constraints beyond the physical incidence matrix. Since there are six atom coordinates, the combined kernel is one-dimensional:
[
oxed{
keregin{pmatrix}M\Pend{pmatrix}
=langle(0,0,1,0,1,1)angle.
}
]
The sole residual formal square-class direction is therefore
[
oxed{[e q_B q_C].}
]

For comparison, a basis of (ker M) is
[
k_1=(1,0,0,1,0,1),quad
k_2=(0,1,0,1,1,0),quad
k_3=(0,0,1,0,1,1).
]
The selector acts by
[
P k_1=(0,1,1),quad P k_2=(1,0,1),quad P k_3=(0,0,0).
]
Thus it detects two of the three old incidence-kernel directions and leaves exactly (k_3). Since every row of (T) lies in the row space of (M), the Beauville/derived-triangle character rows also annihilate all three vectors (k_i); they do not remove this residual direction by linear incidence alone.

This is the useful refinement of the earlier matrix calculation: the product-only valuation geometry raises the observable rank from 3 to 5, but it does not make the six-atom system injective.

## 4. Arithmetic meaning of the remaining direction

The residual class
[
[e q_B q_C]
]
has a particularly meaningful shape:
- (e=gcd(B,C)) is the common factor of the two even edges;
- (q_B=gcd(B,F)) and (q_C=gcd(C,E)) are the two E1 cross-gcds *not* attached to the odd edge;
- every prime in (q_Bq_C) is (1mod4);
- the three classes ([u q_A q_C]), ([v q_A q_B]), and ([e q_B q_C]) are the three nonzero Beauville/kernel classes in the inspected formalization, with the external formal source inspected but not rebuilt locally.

So the unique direction missed by the physical-incidence plus product-only-selector matrix is not an arbitrary combination: it is exactly the even-edge common atom times the two even-edge E1 cross-gcds.

The derived-triangle gcd characters
[
K_A=uvq_Bq_C,quad K_B=veq_Aq_C,quad K_C=ueq_Aq_B
]
do not add linear detection of this kernel direction, because they are already (M)-row combinations. Their non-(2^k)-square properties and quarter-character refinements are genuinely arithmetic input, not more rows of the same incidence matrix.

## 5. Cross-program consequences and a targeted research problem

This isolates a concrete missing bridge rather than saying vaguely that the atom-to-half-angle map is unknown.

1. **E1 route.** The residual class contains (q_Bq_C), while the master-tuple E1 normalizations are (gq_A,gq_B,gq_C), with (q_Amid g) and (q_B,q_Cperp g). The E1 primitive-pair factorization (g_0=delta c), (c=gcd(a^2+b^2,mn)), is supported on Gaussian split primes. A prime-by-prime comparison of (e q_Bq_C) with (c) and the four signed factors (d_{++},d_{--},d_{+-},d_{-+}) is now a sharply specified target.
2. **Kummer-T route.** For odd (pmid N), the T-branch allocation chooses one half-angle coordinate (t_i), and the sign of its valuation chooses (Delta_i^-) or (Delta_i^+). The physical valuation formula determines whether (p) lies in an atom and the parity of its pair-valuation gap. The missing theorem can now be phrased as: determine whether the residual class (e q_Bq_C) controls a forced parity or signed-(Delta) pattern for the primes whose atom is (e,q_B,) or (q_C). No such map is proved here.
3. **Prime 5.** The unique-5-atom theorem says exactly one of the six atoms contains 5. If that atom is (e,q_B,) or (q_C), the residual class has odd 5-adic exponent; if it is (u,v,) or (q_A), the residual class is a 5-adic unit. This converts the four-pattern E1 5-adic signature into a direct test of the one-dimensional blind direction. It is a necessary-condition crosswalk, not an obstruction.
4. **Modular/Picard route.** The level-8 and Beauville data must contribute information not expressible by (M), (T), and (P). The residual class is a natural candidate for the character on which a Galois, theta, or divisor-theoretic refinement should be tested.

A useful next experiment is therefore not another unstructured residue search. For each prime (p), build a table with columns:
[
	ext{atom}(p),quad
(v_p(L_r),v_p(L_s))mod2,quad
	ext{partial coordinate},quad
iota(p),quad
operatorname{sgn}v_p(t_{iota(p)}),quad
Delta_{iota(p)}^pm,quad
v_p(gq_A,gq_B,gq_C).
]
Start with the three residual atoms (e,q_B,q_C), especially (p=3,5). The desired output is a theorem or a counterexample to a proposed incidence rule, not a pattern promoted from a finite sample.

## 6. Scope and verification

The matrix ranks and kernels are exact finite-dimensional calculations over (mathbb F_2). They use the established six-atom incidence and one-partial-coordinate theorem. No new cuboid, Euler brick, or rational point is constructed; no E1, Kummer, abc, or Vojta obstruction is proved. In particular, this calculation does not settle the perfect-cuboid problem.

**Novelty boundary:** the ingredients and the earlier (M,T) calculation were already recorded. The new synthesis is the addition of the product-only selector (P), the exact rank-five result, and the identification of its one-dimensional kernel with ([e q_Bq_C]). This is new relative to the repository's prior atlas; absolute priority is not claimed.


## 7. E1 completion: one even-edge orientation kills the blind direction

The master-tuple cross-gcd identities give the three E1 normalization gcds
\[
h_A=gq_A,\qquad h_B=gq_B,\qquad h_C=gq_C,
\]
with \(q_A\mid g\) and \(\gcd(g,q_B)=\gcd(g,q_C)=1\). At the level of atom square classes, the ratios \(h_i/g\) record \(q_i\). In particular, either even-edge orientation \(h_B/g=q_B\) or \(h_C/g=q_C\) supplies one of the missing coordinates.

Let
\[
Q_B=(0,0,0,0,1,0),\qquad Q_C=(0,0,0,0,0,1)
\]
be the corresponding selector rows. Then
\[
\boxed{\operatorname{rank}\begin{pmatrix}M\\P\\Q_B\end{pmatrix}
=\operatorname{rank}\begin{pmatrix}M\\P\\Q_C\end{pmatrix}=6.}
\]
By contrast, adding only \(Q_A=(0,0,0,1,0,0)\) leaves rank 5, because \(Q_A\) annihilates \((0,0,1,0,1,1)\). Thus the asymmetry already proved in the master tuple has an exact linear-algebra interpretation:

- the odd-edge E1 orientation \(q_A\) does **not** see the residual class;
- either even-edge E1 orientation \(q_B\) or \(q_C\) sees it and makes the six-atom formal square-class vector recoverable.

This is stronger than merely observing that \(q_Bq_C\) occurs in the residual class. It says that one appropriately normalized even-edge E1 gcd is sufficient to complete the incidence system. The result is still only a support/square-class reconstruction: it does not show that the numerical E1 square condition is impossible or that the recovered class has a forbidden value.

A direct reconstruction is now available. The \(P\)-rows identify \(u,v,q_A\); one even-edge E1 ratio identifies \(q_B\) or \(q_C\); the physical length-incidence equations then recover the remaining atoms. Equivalently, the displayed augmented matrix has trivial kernel. This gives a precise target for any attempt to transfer the E1 arithmetic into the Kummer or modular coordinates.


### 5.1 Prime-local fingerprints of the residual class

The residual class also has useful exact local fingerprints.

- **At \(p=3\):** every prime in \(q_A,q_B,q_C\) is \(1\bmod4\), so \(3\nmid q_Aq_Bq_C\). Therefore
  \[
  3\mid e q_Bq_C\quad\Longleftrightarrow\quad 3\mid e.
  \]
  If \(3\mid N\) in a Kummer-T branch, the physical valuation theorem places 3 either in one of \(u,v,e\) or in no atom; the residual class distinguishes the \(e\)-orientation from the \(u,v\), and no-atom cases. This does not yet tell us which \(t_i\) receives 3.

- **At \(p=5\):** exactly one of the six atoms contains 5. The residual class has odd 5-adic exponent precisely when that atom is \(e,q_B,\) or \(q_C\). Combining this with the E1 signature theorem gives:
  
  | Unique 5-atom | E1 signature \((v_5(h_A),v_5(h_B),v_5(h_C))\) | \(v_5(e q_Bq_C)\bmod2\) |
  |---|---|---:|
  | \(u\) or \(v\) | \((r,r,r)\) | 0 |
  | \(e\) | \((r,r,r)\) | 1 |
  | \(q_A\) | \((r+a,r,r)\), \(a\ge1\) | 0 |
  | \(q_B\) | \((0,b,0)\), \(b\ge1\) | 1 |
  | \(q_C\) | \((0,0,c)\), \(c\ge1\) | 1 |

  Here \(r\ge0\), and the \(u,v,e\) rows have support \(000\) if \(r=0\) and \(111\) if \(r>0\). In the \(q_A\) row the support is \(111\), with the first valuation strictly larger. Thus the residual class refines the E1 5-adic support signature exactly where the \(u,v,e\) alternatives remain grouped together: it separates \(e\) from \(u,v\).

These are prime-local consequences of the already-proved atom and E1 valuation lemmas. They are not new congruence obstructions. Their value is diagnostic: \(p=3\) and \(p=5\) are the first primes at which to test the missing physical-atom-to-half-angle-index map.
