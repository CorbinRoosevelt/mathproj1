# Master-tuple E1 gcd factor split

**Date:** 2026-12-09  
**Status:** proved elementary identity in the standard master-tuple domain; exact finite regression is corroborative only. This is a structural refinement, not an E1 obstruction.

## Setup

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
where
\[
a>b>0,\quad m>n>0,\quad \gcd(a,b)=\gcd(m,n)=1,\quad
a-b\equiv m-n\equiv1\pmod2.
\]
Thus \((U_i,V_i,W_i)\) are primitive Pythagorean triples, with \(U_i,W_i\) odd and \(V_i\) even.

Peschmann's E1 normalization uses
\[
g_0=\gcd(W_1U_2,U_1V_2),\quad
\xi=\frac{W_1U_2}{g_0},\quad
\eta=\frac{U_1V_2}{g_0}.
\]

## The factorization

Set
\[
\delta=\gcd(U_1,U_2),\qquad c=\gcd(W_1,V_2).
\]
Then
\[
\boxed{g_0=\delta c,\qquad \gcd(\delta,c)=1.}
\]
Consequently
\[
\boxed{\xi=\frac{W_1}{c}\frac{U_2}{\delta},\qquad
\eta=\frac{U_1}{\delta}\frac{V_2}{c}.}
\]

### Proof

First,
\[
\gcd(W_1,U_1)=\gcd(a^2+b^2,a^2-b^2)=1.
\]
Indeed the gcd divides \(2a^2\) and \(2b^2\), hence divides \(2\), while both entries are odd. Also
\[
\gcd(U_2,V_2)=\gcd(m^2-n^2,2mn)=1,
\]
since \(U_2\) is odd and \(\gcd(m^2-n^2,mn)=1\).

Now let \(p\) divide both \(W_1U_2\) and \(U_1V_2\). It must divide one factor from each product. The pairings \(W_1,U_1\) and \(U_2,V_2\) are impossible by the two gcd identities. Therefore the only possibilities are
\[
p\mid W_1,\ V_2
\quad\text{or}\quad
p\mid U_2,\ U_1.
\]
These two supports are disjoint, again because \(\gcd(W_1,U_1)=1\) (and also \(\gcd(U_2,V_2)=1\)). The valuations in the gcd are exactly the corresponding minima, so
\[
\gcd(W_1U_2,U_1V_2)
=\gcd(W_1,V_2)\gcd(U_2,U_1)=c\delta.
\]
The same support separation gives \(\gcd(c,\delta)=1\). Dividing the two products by \(g_0=\delta c\) gives the displayed formulas.

## Arithmetic of the extra factor \(c\)

Because \(W_1\) is odd,
\[
c=\gcd(a^2+b^2,2mn)=\gcd(a^2+b^2,mn).
\]
Since \(\gcd(m,n)=1\),
\[
c=\gcd(a^2+b^2,m)\,\gcd(a^2+b^2,n),
\]
and these two factors are coprime.

Every prime \(p\mid c\) satisfies
\[
p\mid a^2+b^2,\quad p\mid mn,\quad p\nmid ab,
\]
so \(-1\) is a quadratic residue modulo \(p\). Thus
\[
\boxed{p\mid c\implies p\equiv1\pmod4.}
\]
In particular \(c\) is odd and is supported entirely on split primes of \(\mathbb Z[i]\).

There is also a physical interpretation. If
\[
X=U_1U_2/\delta,\quad Y=V_1U_2/\delta,\quad
Z=U_1V_2/\delta,\quad d_{XY}=W_1U_2/\delta,
\]
then
\[
c=\gcd(d_{XY},Z),\qquad
(\xi,\eta)=\left(\frac{d_{XY}}c,\frac Zc\right).
\]
So the E1 pair is precisely the primitive pair of legs in the right triangle
\((d_{XY},Z,D)\), where \(D\) is the space diagonal if the final square condition holds.

## Why this is useful

The gcd removed in E1 is not an opaque common factor. It splits into:

1. \(\delta=\gcd(U_1,U_2)\), the normalization gcd already present in the primitive edge parametrization;
2. \(c=\gcd(W_1,V_2)=\gcd(a^2+b^2,mn)\), a coprime cross-factor supported only on primes \(1\bmod4\).

Thus the E1 primitive pair is the crossed product
\[
\left((W_1/c)(U_2/\delta),\ (U_1/\delta)(V_2/c)\right).
\]
This makes the prime support of the E1 normalization explicit and separates the common factors arising from the two Euclid pairs from the cross-common factors. In the previously established product-only/master-tuple bridge, the support factor (s) is a divisor of (delta) and is coprime to (abmn). Since (c\mid mn), it follows that (c) is coprime to (s), and hence
\[
\frac{g_0}{s}=\frac{\delta}{s}\,c
\]
is a product of coprime factors, with all primes in the second factor (1\bmod4). This should be compared with the four signed gcd factors \(d_{++},d_{--},d_{+-},d_{-+}\) and with the product-only \(h,r,s,t\) support split.

It is **not** yet a contradiction: \(c\) may be nontrivial, and knowing its primes are \(1\bmod4\) does not prevent \(\xi^2+\eta^2\) from being square. The next question is whether the master square condition \(M=\square\), together with the four signed gcd factors, forces a forbidden valuation or Euclid-parameter allocation in this crossed pair.

## Verification

\`verify_e1_gcd_factor_split.py\` checks the identities on 1,442,000 admissible parameter quadruples and factors \(c\) in each case. The proof above is universal; the regression is only an error check.


## The \(5\)-adic placement of the three E1 cross-gcds

For a physical cuboid with edges \(X,Y,Z\), write
\[
d_{XY}^2=X^2+Y^2,\quad d_{XZ}^2=X^2+Z^2,\quad
d_{YZ}^2=Y^2+Z^2,\quad D^2=X^2+Y^2+Z^2.
\]
The three E1 pairs are \((d_{XY},Z)\), \((d_{XZ},Y)\), \((d_{YZ},X)\), with cross-gcds
\[
q_Z=\gcd(d_{XY},Z),\quad q_Y=\gcd(d_{XZ},Y),\quad q_X=\gcd(d_{YZ},X).
\]
Then
\[
\boxed{5\mid D\iff 5\mid q_X\ \text{or}\ 5\mid q_Y\ \text{or}\ 5\mid q_Z.}
\]
For the forward implication, if \(5\mid D\), then \(X^2+Y^2+Z^2\equiv0\pmod5\). The nonzero square residues are \(1,4\), and no sum of three elements of \(\{1,4\}\) is \(0\bmod5\); hence one edge, say \(X\), is divisible by \(5\). Then \(d_{YZ}^2=D^2-X^2\equiv0\pmod5\), so \(5\mid d_{YZ}\) and \(5\mid q_X\). Conversely, \(5\mid X,d_{YZ}\) implies \(5\mid D\) from \(D^2=X^2+d_{YZ}^2\).

Therefore, at the prime \(5\):
- if \(5\nmid D\), all three E1 cross-gcds \(q_X,q_Y,q_Z\) are 5-adic units;
- if \(5\mid D\), at least one of the three cross-gcds contains a factor \(5\).

In the master-tuple coordinates, the corresponding \(c=\gcd(W_1,V_2)\) is exactly the physical cross-gcd for that orientation. Thus the \(p=5\) case in a \(g=p^2q\) body-diagonal split is not arbitrary: if \(5\mid g\), one of the three E1 normalizations must acquire a factor \(5\).

Plick's peer-reviewed modulo-\(125\) theorem adds the stronger seven-length condition: one length has \(v_5\ge2\), and among the other six either another has \(v_5\ge2\) or at least two have \(v_5\ge1\). The exhaustive residue crosswalk in \`plick_mod125_residue_crosswalk.py\` enumerates 53 square residues and 2,113 admissible ordered triples \((X^2,Y^2,Z^2)\bmod125\). It verifies the Plick alternative and records the 5-adic classes of all three E1 pair orientations. It is a local census, not a proof beyond the stated modulus.

The pair-class labels are \(0\) (5-adic unit), \(1\) (length valuation exactly one), and \(2\) (length valuation at least two). Across the \(3\cdot2113=6339\) E1 pair orientations, the exact counts are:
\[
\begin{array}{c|rrrrrr}
\text{sorted pair classes}&(0,0)&(0,1)&(0,2)&(1,1)&(1,2)&(2,2)\\
\hline
\text{count}&2100&1800&1350&312&618&159
\end{array}
\]
The space-diagonal classes occur 1,050 times with \(v_5(D)=0\), 606 times with \(v_5(D)=1\), and 457 times with \(v_5(D)\ge2\). The modulo-5 equivalence above is visible in the table: the 1,050 \(5\)-unit space-diagonal cases have all three cross-gcds 5-adic units; every case with \(5\mid D\) has at least one cross-gcd divisible by 5.



## Cross-program links (second-generation)

Cross-program links: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md gives q_A|g and q_B,q_C coprime to g; E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md classifies the 5-adic valuations of h_A,h_B,h_C; ATOM_VISIBILITY_MATRIX_2026-12-09.md proves that either even-edge ratio h_B/g or h_C/g completes the six-atom F2 support reconstruction. No identification of c with a physical q-atom is asserted.


## Graph-theoretic crosslink

See [K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md): the six gcd atoms are the edges of (K_4). This note's incidence/character/selector data can be read as cycle-space, cut-space, star-at-(A), or residual-triangle data as specified there. The graph interpretation is support-level and does not upgrade this note's result into a global cuboid obstruction.


## All-odd T physical-prime support crosslink (M-25)

M-25 shows that every odd prime \(p\mid N\) must divide at least one of \(A,B,C\), since a prime supported only on the space diagonal \(D\) would make all three torsion parameters nonunits. Thus \(N_{\rm odd}\mid\operatorname{rad}(ABC)\). The master-tuple/E1 translation of this physical support condition is an open cross-program task; no formula in the master variables is asserted here.


## T-branch prime partition crosslink (M-25)

In the all-odd rank-two T branch, the odd squarefree invariant splits into pairwise-coprime factors \(N_1N_2N_3=N_{\rm odd}\), with \(N_1\mid A,N_2\mid B,N_3\mid C\), where \(p\mid N_i\) exactly when \(t_i\) is the unique nonunit at \(p\). Translating this edge-supported prime partition into the master-tuple and E1 variables is a new concrete target; no such parameter formula is claimed here.


## Genus-five Kummer crosslink (M-26)

The master-tuple coordinates map exactly to Cipollini's genus-five curve by \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\). The three pairwise split elliptic quotients and the fourth three-factor quotient carry four explicit points that are all doubles; their Kummer images are trivial and their halves are correlated. M-25's \(N_i\)-partition becomes \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). The atom-divisor pullback to the four elliptic halves remains open. See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md.


## Archive sweep crosslink (2026-12-10)

Peschmann's primary text, arXiv:2605.00573, Lemma 4.13 uses exactly the same \(g_0=\gcd(W_1U_2,U_1V_2)\) normalization and \(f_1=g_0^2(\xi^2+\eta^2)\). The repository's M-04 theorem is a refinement of that lemma, proving \(g_0=\delta c\) with \(\delta=\gcd(U_1,U_2)\), \(c=\gcd(W_1,V_2)\), and \(\gcd(\delta,c)=1\). Peschmann's Proposition 4.21 additionally proves disjointness of the two Gaussian gcd channels \(\gcd(am+bn,an+bm)\) and \(\gcd(am-bn,an-bm)\). The literature sweep proposes to add those channels to the existing gcd-incidence matrix and isolate the residual exponent-two primes they do not see. This is a research target, not yet a new theorem. See LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md.

## M-34 downstream crosslink
The M-14 5-atom/E1 normalization signature now has a common comparison table with the all-odd rank-two T-branch torsion and genus-five half-Kummer data. See `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`; the E1 factor support is an additional coordinate, not yet proved incompatible with the Kummer fingerprint.



## M-37 signed-torsion crosslink (2026-12-10)

The q_A 5-adic sign ambiguity persists on the local master-parameter fiber: x=a/b↦−1/x preserves U_1/V_1 and reverses W_1/V_1, leaving both M and f_1 square conditions invariant. Thus the master/E1 square equations alone do not determine rho_1. See `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md`. Exact positive-integer gcd and signed-blocker constraints remain open.


## M-39 nested Gaussian-square crosslink

If the master norm and f1 are both squares, the normalized master Gaussian integer and the E1 Gaussian integer normalized by g0=δc must both be Gaussian squares up to units. Their common imaginary numerator U1V2 yields the exact ratio d/g0, where d=gcd(V1U2,U1V2). In addition f1−M=(U1U2)^2 yields a primitive Pythagorean triple after dividing by gcd(T,U1U2). See `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`.


## M-40 physical meaning of the E1 cross-factor

In the physical master-tuple coordinates (E=W_1U_2/g), (C=U_1V_2/g), the cross-gcd (c=gcd(W_1,V_2)) is exactly (q_C=gcd(E,C)). Equivalently (g_0=gcd(W_1U_2,U_1V_2)=gq_C). See `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`.


## Gaussian gcd channel completion (M-41)

The signed factors of g split exactly into Peschmann's two Gaussian gcds:
\[
\gcd(am+bn,an+bm)=d_{+-}d_{-+},\qquad
\gcd(am-bn,an-bm)=d_{++}d_{--}.
\]
The proof and q_A torsion-character consequence are recorded in GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md. This refines the prior disjoint-support comparison: the two Gaussian gcds are complementary two-channel bundles, and their label is exactly the M-38 q_A sign character.
