# The physical and genus-five K4s carry the same abstract S4 edge module, but not the same geometric action

**Date:** 2026-12-11  
**Scope:** cross-theorem synthesis of M-84, M-89, M-93, and M-168. This is an exact finite-group/label representation result plus a precise obstruction to interpreting the full action as a deck-cover symmetry. It is not an arithmetic atom-to-divisor map, a Selmer obstruction, or a perfect-cuboid nonexistence result.

## 1. The question exposed by scanning across the early and middle theorem families

M-84 identifies the six physical gcd atoms with the six edges of the physical K4 and records the full geometric S4 quotient acting on its four square-coordinate vertices. M-89 identifies the six genus-five half-function divisors with the six nonzero characters of (Z/2)^3 other than the triple character. M-93 pairs these six characters under addition by the omitted triple character. M-168 identifies the B-star S3 with the point stabilizer of one physical K4 vertex.

These statements suggest a stronger pattern than the already-recorded S3 crosswalk:

> **Question.** Is the six-character permutation module from the genus-five infinity-divisor table actually the same full S4 edge-permutation module as the six physical gcd atoms, with the omitted triple character playing the role of the fixed point of the S4 action? If so, does this give a full S4 symmetry of the genus-five curve, or only an abstract representation on its six labels?

## 2. Exact answer on the six labels: yes, the two S4 modules are isomorphic

Let V=F_2^3 with basis e_U,e_V,e_W, and put
[
w=e_U+e_V+e_W.
]
M-89's six divisor characters are exactly
[
mathcal X=V\setminus{0,w}
={e_U,e_V,e_W,e_U+e_V,e_U+e_W,e_V+e_W}.
]
The omitted nontrivial character is w=chi_UVW.

The group GL(V)=GL_3(F_2) acts transitively on the seven nonzero vectors of V. Hence the stabilizer
[
G_w=\{g\in GL_3(F_2):g(w)=w\}
]
has order 168/7=24.

There is a concrete tetrahedral realization. Take the four affine vertices
[
mathcal T=\{0,e_U,e_V,e_W\}.
]
Their six pairwise differences (which equal sums in characteristic two) are
[
{x+y:x,y\inmathcal T, x\ne y\}
=mathcal X.
]
The sum of the four vertices is w. Every permutation of the four vertices extends uniquely to an affine transformation x↦Lx+t of V. Its linear part L fixes w, since the sum of the four image vertices is still w. Conversely, the resulting 24 linear parts are distinct and exhaust G_w. Thus
[
G_w\cong S_4,
]
and its action on the six elements of X is precisely the action of S4 on the six edges of the tetrahedron T.

This is not just an order count: it gives the explicit edge-label model already implicit in M-89.

### The concrete M-168-compatible labeling

Choose the vertex correspondence
[
B\leftrightarrow0,quad A\leftrightarrow e_U,quad
C\leftrightarrow e_V,quad D\leftrightarrow e_W.
]
Then the physical K4 edges and genus-five character labels match as follows:
[
egin{array}{c|c|c}
\text{physical atom edge}&\text{character}&\text{genus-five linear form}\
\hline
AB=v&e_U&B+E\
BC=e&e_V&B+G\
BD=q_B&e_W&B+D\
AC=u&e_U+e_V&E+G\
AD=q_A&e_U+e_W&E+D\
CD=q_C&e_V+e_W&G+D
\end{array}
]
The linear forms are understood up to the common scale U/A, as in M-88/M-89. The three edges at B map to the three weight-one characters; the opposite triangle maps to the three weight-two characters. The point-stabilizer S3 in M-168 is exactly the subgroup of this S4 fixing the vertex 0 (equivalently, B), and it permutes the three weight-one labels and the three weight-two labels in parallel.

Therefore the full physical six-edge permutation representation and the six-character permutation representation are isomorphic as abstract S4-sets and hence as permutation modules over F2.

## 3. Why this does not give a full S4 automorphism of the fixed genus-five cover

The genus-five curve is the (Z/2)^3-cover
[
C:quad y_U^2=\tau^2+U^2,quad
y_V^2=\tau^2+V^2,quad
y_W^2=\tau^2+W^2.
]
Its deck group is G=(Z/2)^3. The six branch points of C→P1_tau are
[
\tau=\pm iU,\quad \pm iV,\quad \pm iW.
]
Their inertia labels in G are, respectively, the three basis vectors e_U,e_V,e_W (each occurs at a pair of branch points). Thus the branch data distinguishes the three-element subset
[
mathcal I=\{e_U,e_V,e_W\}\subset V.
]

Any automorphism of the curve that normalizes the deck group G induces an automorphism of G and permutes the ramification points of the quotient map. It must therefore carry inertia generators to inertia generators, even if its induced automorphism of the base P1_tau is nontrivial. Its induced linear action on V must preserve I. The subgroup of G_w preserving I is just the coordinate-permutation subgroup S3. It is strictly smaller than G_w≅S4.

For an explicit witness, transpose the affine vertices 0 and e_U while fixing e_V and e_W. The induced linear part L fixes w but sends
[
L(e_V)=e_U+e_V,qquad L(e_W)=e_U+e_W.
]
It therefore sends weight-one inertia labels to weight-two characters and does not preserve I. This S4 element acts perfectly well on the six abstract edge labels, but it cannot be induced by an automorphism of the given G-cover that normalizes its deck group and preserves the displayed base-cover structure.

There is a second distinction: permuting U,V,W is naturally an isomorphism between the correspondingly relabeled members of the parameterized family. For fixed, distinct numerical U,V,W, it is not automatically an automorphism of that one fixed curve. The S3 crosswalk in M-168 is an incidence/family symmetry; it should not be silently promoted to an automorphism of an individual fiber.

**Precise boundary:** this argument rules out a full S4 lift through the given deck-group-normalizing, base-cover structure. It does not classify every possible automorphism of every special genus-five fiber, nor rule out an unrelated correspondence between its Jacobian and a surface Picard representation.

## 4. Literature search and what it does (and does not) answer

The targeted literature search located the two geometric ingredients separately:

- Stoll–Testa, *The surface parametrizing cuboids*, arXiv:1009.0388, determine the geometric automorphism group of the cuboid surface and its S4 quotient acting on the four square-coordinate labels. Their six Pythagorean quadrics give the physical K4 edge system. See https://arxiv.org/abs/1009.0388 and the full paper https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf.
- Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers*, arXiv:2609.14526, supplies the symmetric genus-five master-fiber curve and its elliptic quotient structure. See https://arxiv.org/abs/2609.14526.
- The general theory of automorphisms of generalized Fermat covers explains why automorphisms normalizing a deck group must preserve its branch/inertia data; see *Automorphisms of generalized Fermat curves*, Journal of Pure and Applied Algebra 221 (2017), https://doi.org/10.1016/j.jpaa.2016.12.011. The present cover has repeated inertia labels and should not be identified without qualification with the standard distinct-branch generalized-Fermat setup.

I did not find a published source explicitly identifying M-89's six-character set with M-84's physical S4 edge module, or asserting a full S4 lift to this fixed genus-five cover. The answer to the representation question is supplied directly by the finite-field construction above. The literature search is targeted, not exhaustive; this is not an absolute priority claim.

## 5. What is new here, and what is not

**Exact new cross-theorem statement:** under the explicit vertex/character dictionary in §2, the six physical atom labels and six genus-five divisor-character labels are isomorphic as full S4 permutation sets. M-168's B-star S3 is the vertex stabilizer in this common S4 model.

**False-positive interpretation rejected:** the common S4 module does not imply that the genus-five curve has the physical surface's full geometric S4 symmetry. Its displayed branch-inertia subset is preserved only by the S3 coordinate-permutation subgroup inside the abstract S4 stabilizer of w.

**Not established:** an S4-equivariant morphism between the cuboid surface and the genus-five curve; an S4 action on the fixed curve or its Jacobian extending the cover action; an identification of the six physical atom squareclasses with the six principal divisor functions as arithmetic values; any new valuation constraint; E1; or cuboid nonexistence.

The result is representation-theoretic and incidence-level. In particular, the six divisor vectors are principal divisors, so their permutation labels alone do not produce six independent Picard classes.

## 6. Research consequence

The right next geometric question is narrower than “does the whole S4 act on the genus-five curve?”:

> Does the physical surface S4 action act on a natural rank-six correspondence or local system whose restriction to the B-star S3 recovers the genus-five character module, even though the fixed genus-five cover itself has only the S3-compatible branch-inertia symmetry?

A positive answer would require constructing the correspondence and checking its action on branch/inertia data; an abstract module isomorphism is not enough. A negative answer could be established by showing that any proposed correspondence would force the forbidden weight-one/weight-two inertia permutation.

## 7. Dependencies

- M-22/M-84: minimal six-observation decoder and physical K4 S4 representation.
- M-26–M-30/M-88–M-89: genus-five curve, six Kummer half-functions, infinity divisor character table, and second K4.
- M-93: pairing of the six characters by the omitted triple character.
- M-168: B-star S3 as the point stabilizer inside the cuboid-surface S4.
- Stoll–Testa, arXiv:1009.0388.
- Cipollini, arXiv:2609.14526.

No new M-number is assigned: this is a cross-theorem representation/caveat note, not a new arithmetic theorem family.
