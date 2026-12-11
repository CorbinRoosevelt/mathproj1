# Complete higher gcd-energy spectrum of the nine primitive areas

**Date:** 2026-12-11  
**Type:** cross-theorem synthesis of M-75/M-142/M-167/M-171; exact prime-local theorem.  
**Status:** hand proof by exhaustive physical-support valuation profiles. This gives the full nine-area subset-gcd spectrum, but unlike M-140 it is parameterized by the complete local profile; it is not compressed to the common content \(\Gamma\). No E1 or nonexistence consequence.

## 1. Question

M-140 gives, for the nine primitive hypotenuses, all subset-gcd energies in terms of two global invariants \(R,\Delta\). M-142 gives the nine primitive areas and their common content \(\Gamma\); the earlier audit showed \(\Gamma\) alone does not determine even the pairwise area energy. M-167 classifies the area-product valuation on every odd physical support stratum, and M-171 identifies the additional balanced ordinary-edge overlap profile.

The richer question is:

> **Can one nevertheless write an exact all-level gcd-energy spectrum for the nine areas, if one retains the full prime-local physical-support profile, including the balanced ordinary-edge case?**

**Answer: yes.** There is a uniform threshold-count formula, and the required local profiles are completely explicit. This is a genuine full spectrum, though not a two-invariant compression like M-140.

## 2. Definition of the area energies

Order the nine primitive areas as
\[
\mathcal A_9=(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC};
\mathcal B_A,\mathcal B_B,\mathcal B_C;
\mathcal M_A,\mathcal M_B,\mathcal M_C).
\]
For \(1\le k\le9\), define
\[
\boxed{\displaystyle
\mathfrak E_k(\mathcal A_9)
=\prod_{\substack{I\subseteq\{1,\ldots,9\}\\|I|=k}}
\gcd(\mathcal A_i:i\in I).}
\tag{1}
\]
Repeated numerical values retain their distinct indexed positions.

For a prime \(p\), let
\[
c(p)=(c_1,\ldots,c_9)
=(v_p(\mathcal A_1),\ldots,v_p(\mathcal A_9)),
\]
and define the threshold counts
\[
N_p(t)=\#\{i:c_i\ge t\},\qquad
1\le t\le \max_i c_i.
\]
Then the exact identity
\[
\boxed{\displaystyle
v_p(\mathfrak E_k)=
\sum_{t=1}^{\max_i c_i}\binom{N_p(t)}{k}}
\tag{2}
\]
holds for every \(k=1,\ldots,9\), with \(\binom nk=0\) for \(n<k\). Indeed, for each indexed k-subset \(I\),
\[
\min_{i\in I}c_i
=\sum_{t\ge1}\mathbf1_{\{c_i\ge t\ \forall i\in I\}},
\]
and summing over all I counts exactly \(\binom{N_p(t)}k\) subsets at threshold t.

## 3. Exhaustive local profiles

The six physical atoms are pairwise coprime. The physical-support theorem and the primitive face-triangle argument leave the following nonzero profiles. Coordinates are in the fixed area order above. Cyclic permutations of A,B,C give the other cases.

### (S) Singleton edge support \(\{A\}\)

For \(a=v_p(A)>0\),
\[
\boxed{c(p)=(a,a,0;\ a,0,0;\ a,a,a).}
\tag{S}
\]
There are six entries equal to a and three zero entries. Hence
\[
\boxed{v_p(\mathfrak E_k)=\binom6k a.}
\tag{3}
\]

### (D0) Singleton body-diagonal support \(\{D\}\)

For \(d=v_p(D)>0\),
\[
\boxed{c(p)=(0,0,0;\ 0,0,0;\ d,d,d).}
\tag{D0}
\]
Thus
\[
\boxed{v_p(\mathfrak E_k)=\binom3k d.}
\tag{4}
\]

### (O) Ordinary edge atom with unequal endpoint valuations

For example, p divides \(v=\gcd(A,B)\). Put
\[
r=v_p(A),\quad s=v_p(B),\quad h=\min(r,s),\quad
\delta=|r-s|>0.
\]
Then
\[
\boxed{c(p)=(\delta,r,s;\ r,s,h;\ \delta,\delta,r+s).}
\tag{O}
\]
This is M-142's local vector. Its all-level energies are given explicitly by (2), using the threshold profile of this displayed nine-tuple. In particular, k=1 gives \(6\max(r,s)+h\), and k=2 gives the pair-energy exponent computed from the same tuple.

### (B) Balanced ordinary edge atom, including M-171 overlap

For example, p divides \(v\) and
\[
v_p(A)=v_p(B)=c>0.
\]
Let
\[
\alpha=v_p(x_E),\qquad x_E=\frac{E}{v q_C},
\]
where \(\alpha\ge0\). The case \(\alpha=0\) is balanced without normalized-hypotenuse overlap; \(\alpha>0\) is precisely the M-171 balanced-overlap case. The nine-area vector is
\[
\boxed{c(p)=(0,c,c;\ c,c,c+\alpha;\ 0,0,2c).}
\tag{B}
\]
This includes M-171's correction stratum without treating it as an exceptional afterthought. For each threshold,
\[
N_p(t)=
\begin{cases}
6,&1\le t\le c,\\
2,&c<t\le c+\alpha,\\
1,&c+\alpha<t\le2c,
\end{cases}
\]
with empty ranges omitted (the first interval counts the six entries at least c: the two c face entries, two c body entries plus the c part of c+alpha, and the 2c matching entry; note that this count is **six** only when \(\alpha=0\) and must be corrected when \(\alpha>0\) by the next line). More uniformly, to avoid endpoint overlap ambiguity, the exact threshold counts are
\[
\boxed{
N_p(t)=
\begin{cases}
6,&1\le t\le c,\quad\text{if }\alpha=0,\\
6,&1\le t\le c,\quad\text{if }\alpha>0\text{ and }t\le c,\\
2,&c<t\le c+\alpha,\\
1,&c+\alpha<t\le2c.
\end{cases}}
\]
For \(\alpha>0\), the six entries at least t for t≤c are: four entries of valuation c (two face and two body), the body entry c+alpha, and the matching entry 2c, so indeed six. Thus (2) gives
\[
\boxed{
v_p(\mathfrak E_k)
=c\binom6k
+\alpha\binom2k
+\max(c-\alpha,0)\binom1k
}
\tag{5}
\]
where this expression requires care when \(\alpha>c\): the 2c entry can remain above c+alpha only if alpha<c. A fully correct universally valid form, directly from the vector, is
\[
\boxed{
v_p(\mathfrak E_k)
=\sum_{t=1}^{c}\binom6k
+\sum_{t=c+1}^{c+\alpha}\binom2k
+\sum_{t=c+\alpha+1}^{2c}\binom1k,
}
\tag{6}
\]
where the three ranges are interpreted literally and may overlap in their valuation thresholds only through the displayed counts. Equivalently, the threshold count for t is
\[
N_p(t)=
\mathbf1_{t\le c}\cdot4
+\mathbf1_{t\le c+\alpha}
+\mathbf1_{t\le2c}.
\tag{7}
\]
Equation (7) is the preferred exact formula and resolves all relative sizes of c and alpha.

### (XD) Diagonal atom support \(XD\)

For example, p divides \(A,D\). Put
\[
a=v_p(A)>0,\quad d=v_p(D)>0,\quad x=\min(a,d).
\]
The support-parity theorem gives \(a\ne d\). The area vector is
\[
\boxed{c(p)=(a,a,0;\ a-x,0,0;\ a+d,a+d-2x,a+d-2x).}
\tag{XD}
\]
Use (2) with this tuple. This covers both edge-leading and D-leading orientations; the distinction matters and cannot be compressed to \(\Gamma\).

All other primes have the zero vector and contribute 1 to every \(\mathfrak E_k\).

## 4. The spectrum theorem

**Theorem.** For every hypothetical primitive positive perfect cuboid, the nine area energies (1) satisfy, for every prime p and every k,
\[
\boxed{
\mathfrak E_k(\mathcal A_9)
=\prod_p p^{\Phi_k(c(p))},\qquad
\Phi_k(c)=\sum_{t\ge1}\binom{\#\{i:c_i\ge t\}}k,
}
\tag{8}
\]
where \(c(p)\) is exactly one of the local profiles (S), (D0), (O), (B), (XD), up to coordinate permutation, or is zero.

This is an exact all-level spectrum. It is not merely an algorithmic restatement: the physical support theorem restricts all prime-local vectors to this short explicit list, and each vector is derived from the nine area formulas. The formula simultaneously includes:
- unequal ordinary atoms, whose endpoint imbalance feeds M-142's \(\Gamma\);
- balanced ordinary atoms, including M-171's extra overlap parameter \(\alpha\);
- singleton edge and singleton body-diagonal support;
- both orientations of diagonal-atom support.

## 5. Comparison with M-140 and the content-only false positive

M-140 has a stronger compression: all nine hypotenuse energies are functions of two global coprime invariants \(R,\Delta\). No analogous compression to the single area content \(\Gamma\) is possible. The ordinary-atom examples
\[
(r,s)=(2,1),\qquad(r,s)=(4,1)
\]
have the same \(v_p(\Gamma)=1\), but pair-energy exponents 39 and 69. Balanced profiles add a further independent parameter \(\alpha\), which is invisible to \(\Gamma\) and is exactly the M-171 correction source.

Thus the accurate duality statement is:
- **True:** the nine-area network has a complete all-level gcd-energy spectrum from its full local valuation profile.
- **False:** the spectrum is determined by \(\Gamma\) alone.
- **Not established:** a finite small set of global area invariants, analogous to \(R,\Delta\), compresses every area energy.

The theorem does not imply any energy is a square, does not prove E1, and does not prove perfect-cuboid nonexistence.

## 6. Literature search

A targeted search asked for higher-order subset-gcd products of the nine primitive cuboid face/body/matching triangle areas and for an area-side analogue of the nine-hypotenuse spectrum.

The inspected general gcd-matrix literature includes:
- Altınışık, Sagan, and Tuğlu, *GCD matrices, posets, and nonintersecting paths*: https://users.math.msu.edu/users/bsagan/Papers/Old/gcd.pdf
- Li, *The determinants of GCD matrices* (1990): https://doi.org/10.1016/0024-3795(90)90012-2
- Haukkanen, Wang, and Sillanpää, *On Smith's determinant*: https://scispace.com/pdf/on-smith-s-determinant-2de2u8v60e.pdf

These develop general gcd-matrix determinant/Smith-form methods, not the cuboid-specific nine-area subset-gcd energy spectrum. Perfect-cuboid sources inspected include:
- Plick, *A New Constraint on Perfect Cuboids* (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014): https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf

No exact nine-area all-level subset-gcd spectrum was located in this targeted search. This is not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search; no absolute priority claim is made.

## 7. Proof boundary and dependencies

- M-75: pairwise-coprime six-atom physical support classification.
- M-142: exact nine primitive area formulas and unequal ordinary-atom area valuation vector.
- M-167: singleton-edge, singleton-D, ordinary-atom, and diagonal-atom area-product valuation profiles.
- M-171: balanced ordinary-edge/normalized-face-hypotenuse overlap profile.
- The identity (2) is proved by counting k-subsets at each valuation threshold.

The result is conditional only on the existence of a hypothetical primitive perfect cuboid with the stated integral lengths. It is not a cuboid construction, a nonexistence proof, or an E1 result.

\(\square\)This includes M-171's balanced-overlap case without treating it as an exceptional afterthought. The exact threshold count is
\[
\boxed{
N_p(t)=4\mathbf1_{t\le c}
+\mathbf1_{t\le c+\alpha}
+\mathbf1_{t\le2c}.
}
\tag{5}
\]
Thus, for every \(k\),
\[
\boxed{
v_p(\mathfrak E_k)
=\sum_{t=1}^{\max(c+\alpha,2c)}
\binom{4\mathbf1_{t\le c}
+\mathbf1_{t\le c+\alpha}
+\mathbf1_{t\le2c}}{k}.
}
\tag{6}
\]
This formula automatically handles all three relative orderings of \(c, c+\alpha,2c\), including \(\alpha>c\). In particular, the pair-energy exponent is
\[
v_p(\mathfrak E_2)=6c+\min(c,\alpha)+\min(c,2c)+\min(c+\alpha,2c)
\]
if expanded by summing the six positive valuations pairwise; equivalently it is \(6c+\min(c,\alpha)+c+\min(c+\alpha,2c)\).
### (XD) Diagonal atom support \(XD\)

For example, p divides \(A,D\). Put
\[
a=v_p(A)>0,\quad d=v_p(D)>0,\quad x=\min(a,d).
\]
The support-parity theorem gives \(a\ne d\). The area vector is
\[
\boxed{c(p)=(a,a,0;\ a-x,0,0;\ a+d,a+d-2x,a+d-2x).}
\tag{XD}
\]
Use (2) with this tuple. This covers both edge-leading and D-leading orientations; the distinction matters and cannot be compressed to \(\Gamma\).

All other primes have the zero vector and contribute 1 to every \(\mathfrak E_k\).

## 4. The spectrum theorem

**Theorem.** For every hypothetical primitive positive perfect cuboid, the nine area energies (1) satisfy, for every prime p and every k,
\[
\boxed{
\mathfrak E_k(\mathcal A_9)
=\prod_p p^{\Phi_k(c(p))},\qquad
\Phi_k(c)=\sum_{t\ge1}\binom{\#\{i:c_i\ge t\}}k,
}
\tag{8}
\]
where \(c(p)\) is exactly one of the local profiles (S), (D0), (O), (B), (XD), up to coordinate permutation, or is zero.

This is an exact all-level spectrum. It is not merely an algorithmic restatement: the physical support theorem restricts all prime-local vectors to this short explicit list, and each vector is derived from the nine area formulas. The formula simultaneously includes:
- unequal ordinary atoms, whose endpoint imbalance feeds M-142's \(\Gamma\);
- balanced ordinary atoms, including M-171's extra overlap parameter \(\alpha\);
- singleton edge and singleton body-diagonal support;
- both orientations of diagonal-atom support.

## 5. Comparison with M-140 and the content-only false positive

M-140 has a stronger compression: all nine hypotenuse energies are functions of two global coprime invariants \(R,\Delta\). No analogous compression to the single area content \(\Gamma\) is possible. The ordinary-atom examples
\[
(r,s)=(2,1),\qquad(r,s)=(4,1)
\]
have the same \(v_p(\Gamma)=1\), but pair-energy exponents 39 and 69. Balanced profiles add a further independent parameter \(\alpha\), which is invisible to \(\Gamma\) and is exactly the M-171 correction source.

Thus the accurate duality statement is:
- **True:** the nine-area network has a complete all-level gcd-energy spectrum from its full local valuation profile.
- **False:** the spectrum is determined by \(\Gamma\) alone.
- **Not established:** a finite small set of global area invariants, analogous to \(R,\Delta\), compresses every area energy.

The theorem does not imply any energy is a square, does not prove E1, and does not prove perfect-cuboid nonexistence.

## 6. Literature search

A targeted search asked for higher-order subset-gcd products of the nine primitive cuboid face/body/matching triangle areas and for an area-side analogue of the nine-hypotenuse spectrum.

The inspected general gcd-matrix literature includes:
- Altınışık, Sagan, and Tuğlu, *GCD matrices, posets, and nonintersecting paths*: https://users.math.msu.edu/users/bsagan/Papers/Old/gcd.pdf
- Li, *The determinants of GCD matrices* (1990): https://doi.org/10.1016/0024-3795(90)90012-2
- Haukkanen, Wang, and Sillanpää, *On Smith's determinant*: https://scispace.com/pdf/on-smith-s-determinant-2de2u8v60e.pdf

These develop general gcd-matrix determinant/Smith-form methods, not the cuboid-specific nine-area subset-gcd energy spectrum. Perfect-cuboid sources inspected include:
- Plick, *A New Constraint on Perfect Cuboids* (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014): https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf

No exact nine-area all-level subset-gcd spectrum was located in this targeted search. This is not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search; no absolute priority claim is made.

## 7. Proof boundary and dependencies

- M-75: pairwise-coprime six-atom physical support classification.
- M-142: exact nine primitive area formulas and unequal ordinary-atom area valuation vector.
- M-167: singleton-edge, singleton-D, ordinary-atom, and diagonal-atom area-product valuation profiles.
- M-171: balanced ordinary-edge/normalized-face-hypotenuse overlap profile.
- The identity (2) is proved by counting k-subsets at each valuation threshold.

The result is conditional only on the existence of a hypothetical primitive perfect cuboid with the stated integral lengths. It is not a cuboid construction, a nonexistence proof, or an E1 result.

\(\square\)
