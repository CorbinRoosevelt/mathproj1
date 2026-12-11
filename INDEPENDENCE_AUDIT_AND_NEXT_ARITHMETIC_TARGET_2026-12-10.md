# Independence audit: what the cross-program connections actually strengthen

**Date:** 2026-12-10  
**Claim:** M-104  
**Status:** exact dependency and information-content audit of M-20, M-22/M-77, M-28/M-46, M-75, M-83–M-87, M-90/M-91/M-92, and M-97–M-103. This note distinguishes new coordinate identifications from genuinely additional arithmetic restrictions. It is not an obstruction.

## 1. Short answer

The connections do **not** show that all methods are equally weak. They show that some apparently separate descriptions are the same information in different coordinates, while other descriptions impose genuinely different restrictions. The repository now has a clearer separation between:

- **coordinate redundancy:** the same squareclass data rewritten by an invertible permutation, a fixed twist, or the same incidence matrix;
- **derived consequences:** a theorem transported through another coordinate system, useful for lookup and pruning but not an independent test;
- **complementary constraints:** restrictions on different arithmetic quantities that can be intersected;
- **unresolved gluing:** the step where those complementary local restrictions must be shown compatible across primes and globally.

A coordinate identification is valuable infrastructure, but it cannot be counted as a second independent obstruction.

## 2. Redundancy classes: do not double-count these

### 2.1 The \(K_3\) pairwise-product operator

M-20's map
\[
(X,Y,Z)\mapsto(XY,YZ,XZ)
\]
has additive matrix
\[
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}
\]
and diagonal kernel \(\langle(1,1,1)\rangle\).

M-94's genus-five \(K_3\) incidence map is exactly this matrix. M-99 makes the identification explicit. M-100's quarter-character triple becomes the same operator after the fixed middle-coordinate correction by \(2\). Therefore these are not three independent rank-three tests. They are one quotient map, viewed through physical matching, genus-five incidence, and quarter-character coordinates.

### 2.2 The legacy and modular \(X(8)\) twists

M-101 proves the base parameters are equal:
\[
s=(B+iC)/(D-A)=(A+D)/(B-iC)=\xi.
\]
Thus \((d_1,d_2,d_3)=(2c_1,c_3,c_2)\). This is an exact input/twist dictionary, not a second descent condition and not an isomorphism of the full covering curves.

### 2.3 The fifth elliptic factor

M-91 proves that the fifth Kummer vector is an affine function of the earlier four and adds no rank: the stacked \(15\times6\) map still has rank five and the same all-six common kernel. It adds a useful explicit gluing equation and weighted-sum local data, but it is not a sixth independent Kummer observation.

## 3. Complementary constraints: these are not all the same test

### 3.1 Physical gcd-atom information

M-22/M-77 reconstruct the six physical gcd-atom parities from physical incidence/product observations. M-75 adds the exact one-5-atom law and the E1 normalization support consequences. This is information about the original physical lengths and gcds.

### 3.2 Genus-five sparse Kummer information

M-28/M-46 concern a different \(K_4\): the six unweighted sum-edge parities. The unrestricted matrix has a common-twist kernel, but the arithmetic image in the stated all-odd rank-two branch is zero-or-one-hot, so the four-quotient map is injective on the seven admissible states. This is not the physical atom decoder; it sees a different set of six quantities.

### 3.3 E1/Gaussian and Euclid-factor information

M-42/M-47/M-49/M-53/M-54/M-82 constrain Gaussian orientation, common-content factors, residual selectors, and normalized product-diagonal residues. M-83–M-87 further determine which exact Euclid factors contain a prime, up to the remaining local common twist \(\tau_p\) on the \(q_A\) stratum. These are not recoverable from either parity decoder alone.

### 3.4 Weighted fifth-factor information

M-90 supplies weighted sums; M-92 gives the independent prime-support alternative
\[
p\mid(VE\pm UG)\Longrightarrow p\mid B
\quad\text{or}\quad p\equiv1,7\pmod8.
\]
For \(p=3,5\), this forces \(p\mid B\). Combined with M-75, the 5-atom must be in the physical B-star \(\{v,e,q_B\}\). This is a genuine intersection of a weighted-sum restriction with physical gcd support. It remains conditional on 5 actually dividing a weighted sum.

## 4. What M-100–M-103 add, and what they do not

- **M-100:** turns the quarter-character orientation cases into a fixed squareclass formula and product \([W_AW_BW_C]=[2]\). This is a useful exact normal form, but its \(K_3\) rank content is the same pairwise-product quotient.
- **M-101:** identifies the legacy and modular parameters and explicitly assigns modular twist classes to physical opposite-edge matchings. This removes a coordinate ambiguity; it does not identify the descent curves.
- **M-102:** intersects weighted-sum support with the unique 5-atom law and the modular matching windows. It yields a two-of-three quarter-character 5-support pattern, conditional on 5 dividing a weighted sum. At 3 it excludes one overlap channel.
- **M-103:** further intersects that B-star condition with the E1 normalization signatures. Conditional on 5 dividing a weighted sum, only \(000,010,111\) remain among the three E1 normalization support vectors. This is a real conditional pruning of an admissible support list, but not a contradiction.

Thus M-102/M-103 are stronger than a mere renaming: they intersect distinct support theorems. But they remain support-level and conditional.

## 5. The actual bottleneck: turn support into a forced valuation or sign

The repository repeatedly reaches a local dictionary:
\[
\text{physical atom}
\to\text{matching / modular twist}
\to\text{Kummer or E1 channel}
\to\text{Euclid factor}.
\]
The remaining unknowns are not the labels. They are the exponents and leading-unit signs:
- whether a permitted atom actually occurs in a weighted sum, and with what valuation;
- whether the B-star atom \(v,e,q_B\) determines \(v_5(VE+UG)\) or \(v_5(VE-UG)\);
- whether the M-91 affine fifth-factor Kummer class, after the M-28 sparse-image restriction, can satisfy the E1 and Gaussian local conditions simultaneously;
- whether the \(q_A\) common twist \(\tau_p\) is globally constrained by the shared-side equations;
- whether the remaining \(p^2q\) diagonal orbits and the two E1 square conditions can be satisfied simultaneously over all primes.

These are the places where independent methods can actually reinforce each other. A proof that one support stratum forces a valuation parity incompatible with an E1 square condition would be genuine progress. A new matrix with the same row space would not.

## 6. Recommended next experiment

For each of the three possible 5-atoms in the B-star,
\[
v,\quad e,\quad q_B,
\]
work in the exact physical/master substitutions and calculate the 5-adic leading terms of
\[
VE+UG,\quad VE-UG,\quad WE+UD,\quad WG+VD,
\]
not just their prime support. Then push the resulting valuation/sign data through:

1. M-83's weighted physical K4 star;
2. M-86's exact Euclid-factor table;
3. M-91's affine fifth-factor Kummer formula;
4. M-28/M-46's sparse local sum-edge image;
5. M-75/M-103's E1 normalization signature.

Keep the three B-star cases separate: \(q_B\) is in the E1 common-content layer, whereas \(v,e\) are not. M-87's \(q_A\)-only common twist must not be imported into \(q_B\).

A bounded symbolic or computational search can discover a pattern, but any resulting valuation law must be proved from the exact equations and checked against countermodels such as M-52.

## 7. Crosslinks

- [M-20/M-94/M-99 common pairwise-product operator](LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md).
- [M-100 quarter-character normal form](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).
- [M-101 exact modular \(X(8)\) parameter identity](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md).
- [M-102 exceptional-prime modular support](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).
- [M-103 E1 support refinement](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md).
- [M-91 fifth-factor affine gluing](FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md).
- [M-92 weighted-sum B-star theorem](WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md).
- [M-86 exact Euclid-factor incidence](WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md).
- [M-87 local common twist](QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md).

## 8. Conclusion

The methods are neither wholly independent nor equally weak. The coordinate-level strands collapse to a smaller number of common operators, while the physical, Kummer, E1/Gaussian, Euclid-factor, and weighted-sum restrictions remain complementary. The research has become better organized and has gained conditional pruning statements. It has not yet gained a contradiction or a new global obstruction. The decisive next step is valuation/sign-level compatibility, not another coordinate matrix.


## 9. Atom labels are literally shared (M-105)

A potential notation concern is resolved by M-105: the E1 cross-gcds \(\gcd(A,G),\gcd(B,F),\gcd(C,E)\) equal the physical K4 body-diagonal gcds \(\gcd(A,D),\gcd(B,D),\gcd(C,D)\) exactly. The cross-program support intersections are therefore on identical integer atoms.
