# M-167 — the nine-area network recovers the physical support hidden from the nine hypotenuses

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem support and valuation identity for every hypothetical primitive perfect cuboid with integral face and body diagonals. Candidate-new packaging relative to the inspected literature; not an absolute priority claim. No E1 or Kummer hypothesis is used.

## 1. The pattern and question

The repository has two results that at first look leave a gap:

- M-163 proves that every odd prime in
  \[
  N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))
  \]
  occurs in the six normalized matching-triangle legs, but among the nine primitive triangle hypotenuses it occurs **if and only if it divides \(D\)**. Thus the \(N_{\rm odd}\)-primes outside \(D\) disappear from the entire nine-hypotenuse network.
- M-142 constructs the nine primitive face/body/matching triangle areas and their exact product and common gcd. But it does not state the support intersection of their product with \(N_{\rm odd}\).

This suggests the question:

> **Question.** Are the \(N_{\rm odd}\)-primes that are invisible in all nine primitive hypotenuses genuinely lost from the nine-triangle system, or does the complementary nine-area network recover them? Can the area-side valuation be read directly from the physical support atom?

The answer is that the area network recovers **every** prime of \(N_{\rm odd}\), including those invisible in all nine hypotenuses. In fact,
\[
\boxed{\gcd\!\left(N_{\rm odd},\prod_{j=1}^9\mathcal A_j\right)=N_{\rm odd}.}
\]
Together with M-163, the area and hypotenuse networks give a clean support partition: every \(N_{\rm odd}\)-prime is area-visible; precisely the \(D\)-supported ones are also hypotenuse-visible.

## 2. Notation

Use the nine primitive triangle areas in M-142:
\[
\begin{aligned}
\mathcal F_{AB}&=\frac{AB}{2v^2},&
\mathcal F_{AC}&=\frac{AC}{2u^2},&
\mathcal F_{BC}&=\frac{BC}{2e^2},\\
\mathcal B_A&=\frac{AG}{2q_A^2},&
\mathcal B_B&=\frac{BF}{2q_B^2},&
\mathcal B_C&=\frac{CE}{2q_C^2},\\
\mathcal M_A&=\frac{ABCD}{2K_A^2},&
\mathcal M_B&=\frac{ABCD}{2K_B^2},&
\mathcal M_C&=\frac{ABCD}{2K_C^2},
\end{aligned}
\]
where
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\]
and \(K_A=uvq_Bq_C,\ K_B=veq_Aq_C,\ K_C=ueq_Aq_B\). Put
\[
\Pi_{\mathcal A}=\prod_{\mathcal A\in\mathcal A_9}\mathcal A.
\]
For an odd prime \(p\), write \(v_p\) for its valuation.

## 3. Theorem (M-167)

For every hypothetical primitive perfect cuboid,
\[
\boxed{\gcd(N_{\rm odd},\Pi_{\mathcal A})=N_{\rm odd}.}\tag{1}
\]
More precisely, for every odd \(p\mid N_{\rm odd}\), exactly one of the following support types occurs, and the valuation of the nine-area product is as listed.

1. **Singleton edge support \(\{X\}\).** If \(a=v_p(X)\), then
   \[
   \boxed{v_p(\Pi_{\mathcal A})=6a.}\tag{2}
   \]

2. **Ordinary edge-atom support \(XY\).** Let \(r=v_p(X)>0\), \(s=v_p(Y)>0\), \(h=\min(r,s)\), and \(\delta=|r-s|\). Since \(p\mid N_{\rm odd}\), \(r+s\) is odd, so \(r\ne s\). Then
   \[
   \boxed{v_p(\Pi_{\mathcal A})=6\max(r,s)+\min(r,s).}\tag{3}
   \]
   Equivalently it is \(3(r+s+\delta)+h\).

3. **Singleton body-diagonal support \(\{D\}\).** If \(d=v_p(D)\), then
   \[
   \boxed{v_p(\Pi_{\mathcal A})=3d.}\tag{4}
   \]

4. **Diagonal-atom support \(XD\).** Put \(a=v_p(X)\), \(d=v_p(D)\). The support-parity theorem gives \(a+d\) odd, hence \(a\ne d\). Then
   \[
   \boxed{
   v_p(\Pi_{\mathcal A})=
   \begin{cases}
   6a-2d,&a>d,\\
   a+3d,&d>a.
   \end{cases}}\tag{5}
   \]

In particular every case has strictly positive area-product valuation. The nine-area product therefore contains every prime of \(N_{\rm odd}\).

Combining (1) with M-163 gives the support table:
\[
\begin{array}{c|c|c}
p\mid N_{\rm odd}&p\mid\Pi_{\mathcal A}&p\mid\prod\mathcal H_9\\ \hline
p\nmid D&\text{yes}&\text{no}\\
p\mid D&\text{yes}&\text{yes}
\end{array}
\]
where \(\mathcal H_9\) is the nine-hypotenuse family. Thus the nine-area product has full \(N_{\rm odd}\)-support, while the nine-hypotenuse product has exactly \(\operatorname{rad}(D)\) as its intersection with that support.

## 4. Proof

The six physical gcd atoms are pairwise coprime, and the physical support theorem says that an odd prime dividing \(ABCD\) has singleton support on one of \(A,B,C,D\), or support on exactly one of the six two-coordinate atoms \(u,v,e,q_A,q_B,q_C\).

Fix \(p\mid N_{\rm odd}\). Because \(N_{\rm odd}\) is the odd squarefree part of \(ABCD/2\), the sum of the valuations of the physical coordinates in its support is odd.

### 4.1 Singleton edge

Suppose \(p\mid A\) and \(p\nmid BCD\), with \(a=v_p(A)\). All normalizing gcds are \(p\)-units. The two face areas incident to \(A\), the body area \(\mathcal B_A\), and all three matching areas have valuation \(a\); the other three areas are \(p\)-units. Hence the total is \(6a\). The other singleton-edge cases are cyclic.

### 4.2 Ordinary edge atom

Suppose \(p\mid v=\gcd(A,B)\), with \(r=v_p(A)\), \(s=v_p(B)\), and \(h=\min(r,s)\). The other physical coordinates and the other five atoms are \(p\)-units. Since \(p\mid N_{\rm odd}\), \(r+s\) is odd, so \(r\ne s\). The unequal-valuation rule in
\[
E^2=A^2+B^2
\]
gives \(v_p(E)=h\), and \(v_p(v)=h\). Directly from the nine area formulas, their valuations are
\[
(\delta,r,s;\ r,s,h;\ \delta,\delta,r+s),
\qquad \delta=|r-s|.
\]
Their sum is
\[
3\delta+3r+3s+h
=6\max(r,s)+\min(r,s)>0.
\]
The \(u\)- and \(e\)-atom cases are cyclic.

The inequality \(r\ne s\) is essential here. At a balanced ordinary-edge prime \(r=s\), the valuation of the opposite face hypotenuse can exceed \(h\); such a prime has even total valuation \(r+s\) in \(ABCD\), so it is not in \(N_{\rm odd}\). This is exactly why the balanced-prime phenomenon in M-153/M-154/M-164 does not invalidate (3).

### 4.3 Singleton body diagonal

If the support is \(\{D\}\), all face and body areas are \(p\)-units, while each of the three matching areas has valuation \(d=v_p(D)\). The total is \(3d>0\).

### 4.4 Diagonal atom

Suppose the support is \(AD\), with \(a=v_p(A)>0\), \(d=v_p(D)>0\). The other cases are cyclic. Put \(x=\min(a,d)\). From \(G^2=D^2-A^2\), unequal valuations give
\[
v_p(G)=v_p(q_A)=x.
\]
The other physical atoms are \(p\)-units. Substitution in the nine area formulas gives the valuation vector
\[
(a,a,0;\ a-x,0,0;\ a+d,\ a+d-2x,\ a+d-2x).
\]
Its sum is
\[
2a+(a-x)+(a+d)+2(a+d-2x)=6a+3d-5x.
\]
If \(a>d\), then \(x=d\), giving \(6a-2d>0\). If \(d>a\), then \(x=a\), giving \(a+3d>0\). The support-parity theorem excludes equality. This proves (5).

All support types have positive area-product valuation, proving (1). M-163 gives the hypotenuse column of the support table. \(\square\)

## 5. What this pattern does—and does not—say

This is a real support-complementarity statement, not a new obstruction:

- M-107: every \(N_{\rm odd}\)-prime occurs to odd total valuation in the six normalized matching legs.
- M-163: among the nine primitive hypotenuses, only the \(D\)-supported \(N_{\rm odd}\)-primes survive.
- M-167: every \(N_{\rm odd}\)-prime occurs in the product of the nine primitive areas, with an explicit valuation determined by its physical support type.

So the nine-area and nine-hypotenuse families are complementary in **support**, but not interchangeable in valuation: the area-product exponent is not uniformly \(3v_p(D)\), and its ordinary-edge and diagonal-atom formulas retain endpoint-valuation data.

The result does not make \(\Pi_{\mathcal A}\) a square or cube, does not strengthen E1, and does not prove cuboid nonexistence. It is a precise bridge from the early physical squarefree support and matching-leg network to the later nine-area network.

## 6. Literature boundary

The targeted search asked whether the prime support of the product of all nine primitive face/body/matching triangle areas had been identified with the physical squarefree support, especially as a complement to the nine-hypotenuse support restriction.

The inspected/search-returned literature gives adjacent but different results:

- Plick, *A New Constraint on Perfect Cuboids* (2017), proves divisibility restrictions on the seven original segment lengths, including a product-divisibility consequence; it does not use the nine primitive triangle areas or the support identity (1). Primary text: https://math.colgate.edu/~integers/r3/r3.pdf.
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), studies relations among Euclid-generated face triangles, but its generating pairs are not assumed coprime and the triangles need not be primitive; the nine-area support identity is not stated. Primary text: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf.
- Korec, *Lower Bounds for Perfect Rational Cuboids* (1992), gives body-diagonal prime restrictions, including the exclusion of prime-power and two-prime body diagonals; it does not state this area/hypotenuse support partition. Primary text: https://dml.cz/handle/10338.dmlcz/132903.
- M-142 in this repository already proves the exact nine-area gcd and product identity, but does not state the \(N_{\rm odd}\)-support formula (1); M-163 proves the complementary nine-hypotenuse support formula.

No equivalent support-partition theorem was located in this targeted search. The proof above answers the question directly by combining the six-atom support theorem with the explicit M-142 area formulas and M-163. This is a candidate-new cross-theorem packaging relative to the inspected corpus, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 7. Dependencies and scope

- M-75 / the six-atom physical support theorem: pairwise-coprime atoms and exhaustive singleton/two-coordinate support.
- M-107: definition and odd valuation property of \(N_{\rm odd}\).
- M-142: exact nine primitive triangle areas.
- M-153/M-154/M-164: balanced ordinary-edge primes and why they are parity-invisible to \(N_{\rm odd}\).
- M-163: exact support intersection with the nine primitive hypotenuses.

The theorem is hand-proved and conditional only on a hypothetical primitive perfect cuboid with integral face and body diagonals. It does not use E1, Kummer rank, Smith rank, or any bounded search.
