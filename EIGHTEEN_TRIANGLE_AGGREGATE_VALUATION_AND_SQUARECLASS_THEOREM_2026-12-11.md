# M-172 — eighteen-triangle aggregate squareclass and valuation law

**Date:** 2026-12-11  
**Type:** cross-theorem synthesis discovered by scanning the main-branch theorem sequence, including the early physical-support/matching-leg results and the later nine-area/nine-hypotenuse results.  
**Status:** exact hand proof for every hypothetical primitive perfect cuboid with integral face and body diagonals. Candidate-new synthesis relative to the targeted literature search; not an absolute priority claim. No E1, Kummer-rank, or Smith-rank hypothesis is used.

## 1. The pattern and question

The main branch contains several prime-local laws that at first appear to describe different objects:

- M-107/M-112: every odd prime in the physical squarefree support \(N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))\) occurs to odd total valuation in the six normalized matching-triangle legs; more precisely the six-leg product has the lower divisibility \(N_1^3N_2^5\).
- M-139: the product of the nine primitive face/body/matching hypotenuses is the cube \((DZ)^3\), and every prime has total valuation three times its maximum valuation in that nine-element family.
- M-163: among \(N_{\rm odd}\)-primes, the nine-hypotenuse product sees exactly those dividing \(D\); all other physical-support primes are absent from all nine hypotenuses.
- M-167: the nine-area product sees every \(N_{\rm odd}\)-prime, with support-type-dependent valuations. In particular its valuation is \(6\max(r,s)+\min(r,s)\) on an ordinary edge atom, but it has a different formula on a diagonal atom.

This raises a natural cross-network question:

> **Question.** Do the nine-area and nine-hypotenuse valuation profiles, which look different separately, become one uniform law when the two nine-element families are multiplied together? More precisely, for every odd \(p\mid N_{\rm odd}\), is the valuation of the product of all eighteen primitive triangle areas and hypotenuses equal to \(6\max(r,s)+\min(r,s)\) on every two-coordinate physical support atom with endpoint valuations \(r,s\), and equal to \(6t\) on singleton support of valuation \(t\)?

**Answer: yes.** The area and hypotenuse networks compensate exactly on the diagonal atoms. The combined product has a simple minimum-endpoint parity law, as well as an exact global squareclass identity.

## 2. Definitions

Let \(A,B,C\) be the primitive edges, \(E,F,G\) the face diagonals, and \(D\) the body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\]
and set \(Q=q_Aq_Bq_C\), \(P=uveQ\).

Let \(\mathcal A_9\) be the nine primitive triangle areas from M-142, and \(\mathcal H_9\) the nine primitive triangle hypotenuses from M-121/M-139. Define
\[
\Pi_{\mathcal A}=\prod_{\mathcal A\in\mathcal A_9}\mathcal A,\qquad
\Pi_{\mathcal H}=\prod_{H\in\mathcal H_9}H,\qquad
\Pi_{18}=\Pi_{\mathcal A}\Pi_{\mathcal H}.
\]
Use the M-121/M-142 quantities
\[
Z=\frac{EFG}{uveQ},\qquad
W=\frac{A^3B^3C^3D}{32P^3}.
\]
M-142 proves \(W\in\mathbb Z\) and \(\Pi_{\mathcal A}=2DEFG\,W^2\); M-121 proves \(\Pi_{\mathcal H}=(DZ)^3\) and \(\gcd(D,Z)=1\).

## 3. Theorem (M-172)

For every hypothetical primitive positive perfect cuboid with integral face and body diagonals,
\[
\boxed{\Pi_{18}=2EFGZ\,(D^2ZW)^2.}\tag{1}
\]
In particular,
\[
\boxed{\operatorname{sf}(\Pi_{18})=\operatorname{sf}(2EFGZ).}\tag{2}
\]

There is also an exact valuation profile on the physical squarefree support. Fix any odd prime \(p\mid N_{\rm odd}\).

1. **Singleton support \(\{X\}\)** for \(X\in\{A,B,C\}\), with \(t=v_p(X)\), or **singleton body-diagonal support \(\{D\}\)** with \(t=v_p(D)\):
   \[
   \boxed{v_p(\Pi_{18})=6t.}\tag{3}
   \]

2. **Any two-coordinate physical atom support \(XY\)**, where \(X,Y\) are distinct members of \(\{A,B,C,D\}\), with
   \[
   r=v_p(X)>0,\qquad s=v_p(Y)>0,
   \]
   has \(r+s\) odd, so \(r\ne s\), and
   \[
   \boxed{v_p(\Pi_{18})=6\max(r,s)+\min(r,s).}\tag{4}
   \]

Consequently the parity of the eighteen-triangle aggregate at every \(p\mid N_{\rm odd}\) is
\[
\boxed{
v_p(\Pi_{18})\equiv
\begin{cases}
0\pmod2,&\text{singleton physical support},\\
\min(r,s)\pmod2,&\text{two-coordinate atom support }XY.
\end{cases}}\tag{5}
\]
Thus, on \(N_{\rm odd}\), the squareclass of the eighteen-triangle aggregate detects the parity of the smaller endpoint valuation on each physical atom; singleton-support primes make no contribution.

## 4. Proof

### 4.1 Exact global product identity

M-142 gives
\[
\Pi_{\mathcal A}=2DEFG\,W^2,
\]
and M-121 gives
\[
\Pi_{\mathcal H}=(DZ)^3.
\]
Multiplying,
\[
\begin{aligned}
\Pi_{18}
&=2DEFG\,W^2\cdot D^3Z^3\\
&=2EFGZ\cdot(D^2ZW)^2,
\end{aligned}
\]
which proves (1) and (2).

### 4.2 Prime-local valuation profile

M-163 says that for \(p\mid N_{\rm odd}\),
\[
v_p(\Pi_{\mathcal H})=
\begin{cases}
0,&p\nmid D,\\
3v_p(D),&p\mid D.
\end{cases}\tag{6}
\]
M-167 supplies the area-product valuations. We combine them by the exhaustive physical-support cases.

- **Singleton edge \(\{X\}\).** M-167 gives \(v_p(\Pi_{\mathcal A})=6t\). Since \(p\nmid D\), (6) gives \(v_p(\Pi_{\mathcal H})=0\). The total is \(6t\).

- **Ordinary edge atom \(XY\subset\{A,B,C\}\).** Write \(r=v_p(X)\), \(s=v_p(Y)\). Since \(p\mid N_{\rm odd}\), \(r+s\) is odd. M-167 gives
  \[
  v_p(\Pi_{\mathcal A})=6\max(r,s)+\min(r,s).
  \]
  Here \(p\nmid D\), so the hypotenuse contribution is zero by (6). This is (4).

- **Singleton body diagonal \(\{D\}\).** M-167 gives \(v_p(\Pi_{\mathcal A})=3d\), where \(d=v_p(D)\). M-139/M-163 give \(v_p(\Pi_{\mathcal H})=3d\). The total is \(6d\).

- **Diagonal atom \(XD\).** Put \(a=v_p(X)\) and \(d=v_p(D)\). The support-parity theorem gives \(a+d\) odd, hence \(a\ne d\). M-167 gives
  \[
  v_p(\Pi_{\mathcal A})=
  \begin{cases}
  6a-2d,&a>d,\\
  a+3d,&d>a.
  \end{cases}
  \]
  Since \(p\mid D\), (6) adds \(3d\). Therefore
  \[
  v_p(\Pi_{18})=
  \begin{cases}
  6a-2d+3d=6a+d,&a>d,\\
  a+3d+3d=a+6d,&d>a,
  \end{cases}
  \]
  which is exactly \(6\max(a,d)+\min(a,d)\).

These are all possible support types for an odd prime dividing \(N_{\rm odd}\), by the six-atom physical-support theorem. This proves (3)–(4). Reducing (3) modulo 2 gives zero; reducing (4) modulo 2 gives \(\min(r,s)\), proving (5). \(\square\)

## 5. Why the compensation is the point

The diagonal-atom case is where the two networks genuinely interact. If \(a=v_p(X)>d=v_p(D)\), the area product has exponent \(6a-2d\), while the hypotenuse product contributes \(3d\); their sum is \(6a+d\). If \(d>a\), the area exponent is \(a+3d\), and the hypotenuse exponent is again \(3d\); their sum is \(a+6d\). In both orientations the result is the same symmetric endpoint expression.

The ordinary-edge case already has the same \(6\max+\min\) formula entirely on the area side, because those primes are invisible in the nine hypotenuses. Singleton support is the complementary simple case: it contributes a multiple of six and hence no aggregate squareclass parity.

This is a useful unification of theorem families that were developed at different stages:
- M-107/M-112 describe the six normalized matching legs and their odd total valuation / cubic divisibility.
- M-139/M-163 describe the nine hypotenuses and their cube law / exact \(D\)-support intersection.
- M-167 describes the nine areas and their full \(N_{\rm odd}\)-support.
- M-172 shows that the *combined* eighteen-object aggregate has one support-uniform valuation formula and a closed squareclass.

It does **not** say that \(\Pi_{18}\) is a square: the factor \(2EFGZ\) in (1) is not shown to be a square. It does not prove E1, construct a perfect cuboid, or prove nonexistence. The result is a necessary identity conditional on a hypothetical primitive perfect cuboid.

## 6. Literature search and novelty boundary

The targeted literature search asked for the exact product/squareclass of the nine primitive face/body/matching triangle areas multiplied by the corresponding nine primitive hypotenuses, and for a prime-local \(6\max(r,s)+\min(r,s)\) law on the physical support atoms.

The inspected sources establish adjacent components, but no equivalent eighteen-triangle aggregate or endpoint-valuation law was located:

- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), treats the seven original segment lengths and elementary divisibility restrictions; it does not form the nine primitive triangle areas and nine primitive hypotenuses. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, Integers 17 (2017), A3, gives a modulo-\(125\) divisibility alternative and a product-divisibility consequence for the seven segment lengths; it does not state the normalized eighteen-triangle product. https://math.colgate.edu/~integers/r3/r3.pdf
- Ivan Korec, *Lower Bounds for Perfect Rational Cuboids*, Mathematica Slovaca 42 (1992), 565–582, gives body-diagonal prime restrictions and lower bounds; the inspected result does not state the area/hypotenuse aggregate. https://dml.cz/handle/10338.dmlcz/132903
- John Leech, *A Remark on Rational Cuboids*, Canadian Mathematical Bulletin 24 (1981), 377–378, studies rational-cuboid constructions and simultaneous quadratic conditions, not this normalized nine-area/nine-hypotenuse product. https://doi.org/10.4153/CMB-1981-058-1
- The 2026 AMRAL common-hypotenuse programme develops Gaussian-prime and body-diagonal factorization restrictions, but the inspected papers do not state the eighteen-triangle area/hypotenuse aggregate. https://amral.evemisslab.com/en/perfect-cuboid/papers/

The web search also used combinations of “perfect cuboid,” “primitive triangle areas,” “nine primitive hypotenuses,” “product,” and “valuation.” It returned the adjacent cuboid and primitive-Pythagorean-triangle literature above, not an equivalent statement. **No published answer was found in this targeted search.** The answer here is a direct derivation from M-121, M-142, M-163, and M-167. The exact algebraic identity is a short synthesis of those established formulas; the candidate contribution is the combined valuation law and its interpretation as a minimum-endpoint parity detector. This is not an absolute priority claim, and the search was not exhaustive across MathSciNet/zbMATH, dissertations, or multilingual sources.

## 7. Dependencies and audit boundary

- M-75 / physical six-atom support theorem: exhaustive singleton and two-coordinate support types.
- M-107/M-112: six normalized matching-leg valuation parity and divisibility.
- M-121/M-139: exact nine-hypotenuse cube product and primewise valuation conservation.
- M-142: exact nine-area product \(2DEFGW^2\).
- M-163: exact nine-hypotenuse support/valuation intersection with \(N_{\rm odd}\).
- M-167: exact nine-area valuation by physical support type.

The proof is hand-derived from these theorem statements; no new computation is needed. The result is independent of E1 and the Kummer/Smith branches.
