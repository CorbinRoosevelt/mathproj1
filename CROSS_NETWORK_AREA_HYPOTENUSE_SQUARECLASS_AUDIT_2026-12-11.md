# Cross-network squareclass comparison and the M-143 dependency trap

**Date:** 2026-12-11  
**Type:** main-branch cross-theorem scan; exact conditional identity plus proof-status audit.  
**Status:** the algebraic comparison is proved from the displayed formulas of M-140 and M-143. Its interpretation as a theorem for every hypothetical perfect cuboid is **not established**, because M-143 is explicitly proof-audit pending and its matching-square-root support case has a known gap. This note does not upgrade M-143.

## 1. The pattern noticed across theorem families

The scan compared two different aggregates on the nine primitive Pythagorean triangles:

- M-140: the three-fold gcd energy of the nine primitive hypotenuses;
- M-143: the 81 cross-gcd incidences between the nine primitive areas and the nine primitive hypotenuses.

Write
\[
\mathfrak G_3=\prod_{|I|=3}\gcd(H_i:i\in I)
\]
for the M-140 three-fold hypotenuse energy, and
\[
\mathscr C=\prod_{i=1}^9\prod_{j=1}^9\gcd(\mathcal A_i,H_j)
\]
for the M-143 area–hypotenuse cross-energy. The common notation is
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
Z=\frac{EFG}{uveQ},\quad
R=\gcd(h_A,h_B,h_C),\quad
\Delta=\gcd(Q,T),
\]
and
\[
\Omega=\prod_{X\in\{A,B,C\}}\gcd\!\left(q_X,\frac X{q_X}\right).
\]

The seeming pattern is that the two energies have the same squareclass except for the edge-leading diagonal overlap \(\Omega\).

## 2. The exact algebraic answer, conditional on M-143

M-140 proves
\[
\mathfrak G_3=DZ\,R^8\Delta^2.
\tag{1}
\]
M-143 states
\[
\mathscr C=D^9\Omega^9\Delta^4Z^3R^4.
\tag{2}
\]
Dividing (2) by (1) gives
\[
\frac{\mathscr C}{\mathfrak G_3}
=\frac{D^8\Omega^9\Delta^2Z^2}{R^4}
=\Omega\left(\frac{D^4\Omega^4\Delta Z}{R^2}\right)^2.
\]
Therefore the exact conditional identity is
\[
\boxed{\left[\frac{\mathscr C}{\mathfrak G_3}\right]=[\Omega]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.}
\tag{3}
\]
Equivalently, the cross-network energy and the three-fold hypotenuse energy agree in squareclass if and only if \(\Omega\) is a square.

This is the answer to the formal pattern question. It identifies the correction term exactly; it is not merely an unspecified parity discrepancy.

## 3. Primewise meaning of the correction

For a prime on a diagonal physical atom \(q_X\), put
\[
d=v_p(D),\qquad x=v_p(X).
\]
The diagonal support theorem gives \(x\ne d\), and
\[
v_p(q_X)=\min(x,d).
\]
Consequently
\[
v_p(\Omega)=
\begin{cases}
\min(d,x-d),&x>d,\\
0,&d>x.
\end{cases}
\tag{4}
\]
Thus \(\Omega\) records the **edge-leading** diagonal support, where the edge valuation exceeds the body-diagonal valuation. By contrast,
\[
v_p(\Delta)=
\begin{cases}
0,&x>d,\\
\min(x,d-x),&d>x,
\end{cases}
\]
records the **body-diagonal-leading** orientation. In particular \(\gcd(\Omega,\Delta)=1\).

The two terms are complementary orientation selectors, not duplicate notation. A tempting conjecture would be that \(\Omega\) is always a square, which would make the two energies have identical squareclass. But (4) shows that this would require
\[
\min(d,x-d)\equiv0\pmod2
\]
for every edge-leading diagonal prime. None of M-117, M-121, M-123, M-138, or M-140 establishes this parity condition.

## 4. Critical proof-status audit: why this is not yet a theorem

The formula (3) depends on M-143. The current M-143 file itself labels its proof status “proof-audit pending” and records the precise obstruction in §3.4:

- Its \(p\mid Z\) case assumes all six physical atoms \(u,v,e,q_A,q_B,q_C\) are \(p\)-units.
- The unequal-endpoint support classification it invokes is established for primes dividing the master gcd \(g\), not for every prime on an ordinary atom \(u,v,e\).
- M-149/M-150 retain balanced ordinary-edge cases outside \(g\).
- M-153 exhibits an Euler brick with \(p\mid v\) and \(p\mid x_E\), and computes the resulting extra local contribution to the 81-term energy.
- M-154 shows that the simultaneous Master and space-diagonal radicands are both locally squares in \(\mathbb Z_p\) at the balanced profile; if their global roots exist, they satisfy a signed congruence. Thus a one-prime local argument does not eliminate the profile.

The Euler-brick example is not a perfect cuboid, so it is not a counterexample to M-143's intended scope. But the missing perfect-space-diagonal exclusion has not been proved. Therefore (2), and hence the universal perfect-cuboid interpretation of (3), remains unverified.

**Disposition:** the squareclass formula is a valid formal consequence of the two displayed aggregate formulas; the claim that it holds for every hypothetical perfect cuboid is only conditional on repairing or proving M-143. Treating it as an established cross-theorem theorem would be a false positive.

## 5. The question exposed by the pattern

> Does the global condition \(f_1=\square\), together with the Master-Hit condition, rule out every balanced ordinary-edge prime \(p\mid u,v,e\) that also divides the corresponding normalized face hypotenuse \(x_F,x_E,x_G\)? If not, can the M-143 cross-energy be repaired by adding an explicit balanced-overlap factor, and what is its interaction with \(\Omega\) and \(\Delta\)?

M-153/M-154 answer only the local part: the balanced profile is realizable by an Euler brick, and the two square radicands are locally compatible at the prime. They do not answer the global perfect-cuboid question. A repair of M-143 must account for the balanced ordinary-atom/\(Z\)-support contribution rather than assume it away.

## 6. Literature check

The targeted search looked for (i) the 81-term area–hypotenuse gcd energy, (ii) the nine-triangle three-fold hypotenuse gcd energy, (iii) a squareclass relation between them, and (iv) a theorem excluding balanced ordinary-edge primes under the perfect-space-diagonal condition.

The inspected literature did not supply such a result:

- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), studies the Master-Hit space-diagonal norm, Gaussian factorization, and an exponent-one blocker conjecture; the abstract reports finite verification and a Mordell–Weil construction, not the area/hypotenuse gcd energies or the balanced-prime exclusion. https://arxiv.org/abs/2605.00573
- Sharipov, *Perfect Cuboids and Irreducible Polynomials*, treats symmetric cuboid equations and parametrizations, not the nine-primitive-triangle incidence-energy comparison. https://matem.anrb.ru/sites/default/files/files/vupe13/Sharipov.pdf
- Dragan, “Notes on a Particular Class of Perfect Cuboids” (2014), and Plick, “A New Constraint on Perfect Cuboids” (2017), are adjacent work on triangle configurations and segment divisibility; neither states the cross-energy squareclass relation or the needed balanced-prime exclusion. The exact M-143 literature review records the inspected primary texts and links.

No published answer to the global question was located. This is a targeted negative literature result, not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search.

## 7. Findings and next proof target

1. **Exact algebra:** assuming M-143's formula, \([\mathscr C/\mathfrak G_3]=[\Omega]\).
2. **Geometric interpretation:** \(\Omega\) is the edge-leading diagonal overlap; \(\Delta\) is the complementary body-diagonal-leading overlap.
3. **False-positive warning:** M-143 is not currently proof-complete. Its balanced ordinary-edge \(Z\)-support case is not covered by the cited \(p\mid g\) classification.
4. **No answer from literature:** no source inspected proves \(\Omega\) square or excludes the balanced ordinary-edge profile globally.
5. **Research target:** establish the global Master-Hit obstruction to balanced ordinary-edge/\(Z\)-support, or derive the corrected 81-term cross-energy including that profile. Only after that can (3) be promoted from a conditional algebraic comparison to a theorem about every hypothetical perfect cuboid.

No E1 proof, perfect-cuboid construction, or nonexistence result is claimed.
