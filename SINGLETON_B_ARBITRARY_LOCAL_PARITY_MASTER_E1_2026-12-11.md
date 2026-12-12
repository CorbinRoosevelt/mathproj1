# Arbitrary singleton-B parity survives the full master/E1 local system

**Date:** 2026-12-11  
**Classification:** exact \(p\)-adic local construction. It proves that no restriction on the singleton-\(B\) exceptional valuation parity can follow from the local master-hit and E1 square equations at one prime. It does not construct a global integer Master-Hit or a perfect cuboid.

## 1. Question

The previous global-product attempt reduced an odd singleton-\(B\) character to
\[
p\mid 2ab,\qquad p\mid U_2^2-V_2^2,
\qquad U_2=m^2-n^2,\quad V_2=2mn.
\]
Can the master-hit equation
\[
T^2=(V_1U_2)^2+(U_1V_2)^2
\]
or the E1 square condition
\[
f_1=(W_1U_2)^2+(U_1V_2)^2
\]
force the valuation \(v_p(U_2-V_2)\) to be even?

Answer: no, not locally, even when we impose that both Brahmagupta factors \(R/H,L/H\) are \(p\)-adic squares.

## 2. A fixed prime and two roots

Take \(p=113\). It has
\[
2^{28}\equiv1\pmod{113},
\]
so \(2\) is a fourth power modulo \(113\). The polynomial
\[
P(X)=X^2-2X-1
\]
has roots \(52,63\pmod{113}\). For either root \(\alpha\),
\[
V_2=2\alpha\equiv104\text{ or }13\pmod{113},
\quad
W_2=\alpha^2+1\equiv106\text{ or }15\pmod{113}.
\]
Both possible \(W_2\)-residues are squares modulo \(113\):
\[
106\equiv28^2,\qquad 15\equiv44^2\pmod{113}.
\]
This is the extra residue choice needed to make both E1 factors locally square, not just their product.

## 3. Construction for arbitrary positive integers \(r,s\)

Fix any \(r,s\ge1\). Work in \(\mathbb Z_{113}\). Choose \(a=113^r,\ b=2,\ n=1\); this keeps the first Euclid pair primitive and opposite-parity. Choose a \(113\)-adic root \(\alpha\) of \(P\) reducing to either \(52\) or \(63\), and put
\[
m=\alpha+113^s c,\qquad c\in\mathbb Z_{113}^{\times}.
\]
Since \(P'(\alpha)=2\alpha-2\) is a \(113\)-adic unit,
\[
v_{113}(U_2-V_2)
=v_{113}(m^2-2m-1)=s.
\tag{1}
\]
The two Euclid pairs are
\[
(U_1,V_1,W_1)=(a^2-4,4a,a^2+4),
\quad
(U_2,V_2,W_2)=(m^2-1,2m,m^2+1).
\]
Thus
\[
v_{113}(V_1)=r,\quad
U_1\equiv-4,\quad W_1\equiv4,\quad U_2\equiv V_2\pmod{113}.
\]
All \(U_1,U_2,V_2,W_1,W_2\) are units at \(113\), and \(q_B=q_C=1\) locally.

### Master-hit square

The right side
\[
(V_1U_2)^2+(U_1V_2)^2
\]
is congruent to \((U_1V_2)^2\), a nonzero square, modulo \(113\). Hensel's lemma therefore gives \(T\in\mathbb Z_{113}^{\times}\) with
\[
T^2=(V_1U_2)^2+(U_1V_2)^2,\qquad
T\equiv U_1V_2\pmod{113}.
\tag{2}
\]
Since \(U_2W_1\equiv-U_1V_2\pmod{113}\), this is precisely the singleton-\(B\) branch
\[
113\mid U_2W_1+T,\qquad 113\nmid U_2W_1-T.
\]
The exact identity
\[
(U_2W_1+T)(U_2W_1-T)
=U_1^2(U_2^2-V_2^2)
\]
then gives
\[
\boxed{v_{113}(U_2W_1+T)=s.}
\tag{3}
\]
Thus the exceptional Kummer character is \(s\bmod2\), and \(s\) was arbitrary.

### E1 square and both normalized factors

Put
\[
X=W_1W_2,\qquad Y=V_1V_2,\qquad R=X+Y,\quad L=X-Y.
\]
Here \(v_{113}(Y)=r\), while \(X\) is a unit. Modulo \(113\), \(X\equiv4W_2\), which is a square for either root choice above, since (4) and (W_2) are both squares modulo (113). Therefore
\[
R\equiv L\equiv X\pmod{113}
\]
are nonzero squares. Hensel's lemma gives \(113\)-adic square roots of both \(R\) and \(L\). Since
\[
RL=X^2-Y^2
=(W_1U_2)^2+(U_1V_2)^2=f_1,
\]
the E1 norm is a square as well. The common content \(H=q_Bq_C\) is a \(113\)-adic unit, so this is exactly the local normalized-factor condition \(R/H,L/H\in\mathbb Z_{113}^{\times2}\).

Consequently, for every prescribed pair \(r,s\ge1\), the local master-hit equation, the E1 square equation, the two separate normalized-factor square conditions, singleton-\(B\) support, and the selected \(E+G\) branch all coexist, with
\[
v_{113}(B)=r,\qquad \eta_B(113)=s\bmod2.
\]

## 4. Physical-coordinate interpretation

With the standard master dictionary and \(g\) a \(113\)-adic unit, the physical coordinates are
\[
A=U_1U_2/g,\quad B=U_2V_1/g,\quad C=U_1V_2/g,
\]
\[
E=U_2W_1/g,\quad F=U_1W_2/g,\quad G=T/g.
\]
The congruences above give
\[
v_{113}(B)=r,\qquad 113\nmid ACFG,\qquad
v_{113}(E+G)=s.
\]
The remaining physical square identities are exactly the two Euclid identities and (2); the space-diagonal square is \(f_1\). Thus this is a local solution of the full perfect-cuboid system over \(\mathbb Q_{113}\), not merely a formal solution of one isolated congruence.

## 5. Conclusion: a local no-go theorem for parity obstructions

**Theorem.** At the fixed prime \(113\), for every \(r,s\ge1\), there is a \(113\)-adic master tuple on the singleton-\(B\) stratum such that:
1. the master-hit square equation holds;
2. the E1 square equation holds;
3. both normalized Brahmagupta factors \(R/H\) and \(L/H\) are squares;
4. \(v_{113}(B)=r\);
5. \(\eta_B(113)=s\bmod2\).

In particular, the odd singleton-\(B\) character is compatible with every local valuation depth, even after imposing both square conditions. No proof of its global vanishing can come from a one-prime valuation argument or a finite-level local square test alone.

This is not a global integer solution. The \(113\)-adic choices of \(m\) and \(T\) need not be rational or integral, and simultaneous local solvability at one prime is not a local-global principle for this genus-five/master-fiber problem.

## 6. Literature comparison

The inspected literature develops global or fiberwise arithmetic beyond elementary congruences:
- Peschmann's quartic reduction identifies the simultaneous square problem and its elliptic/Kummer obstructions; it explicitly discusses the remaining covering obstruction and \(\mathbb Q(\sqrt2)\). [arXiv:2604.09328](https://arxiv.org/abs/2604.09328).
- Peschmann's torsion-intersection paper proves nonexistence on 1,072 specified master fibers, not a uniform singleton-\(B\) valuation-parity law. [arXiv:2604.28072](https://arxiv.org/abs/2604.28072).
- Cipollini eliminates the remaining 968 fibers with \(m\le100\), giving a complete bounded-fiber result for that range; the paper remains explicitly bounded in scope. [arXiv:2609.14526](https://arxiv.org/abs/2609.14526).
- Peschmann's exponent-one blocker work studies all-order prime-factor behavior of \(f_1\) over a large Master-Hit database, but the reported theorem is a verified phenomenon and the universal blocker remains conjectural. [arXiv:2605.00573](https://arxiv.org/abs/2605.00573).

I found no inspected source stating this fixed-prime, arbitrary-\((r,s)\) local construction. Its novelty is narrow and elementary: it is an explicit local flexibility theorem derived from the two Euclid parameterizations and Hensel's lemma. It is not a new global obstruction.

## 7. Next genuine target

The local system is now exhausted for this character: arbitrary parity and arbitrary valuation depth survive at one prime. The next possible obstruction must correlate **different primes** or use global rational-point information on the master fiber. A promising exact target is to determine whether the rational parameter \(m/n\) can simultaneously satisfy the required selected \(113\)-adic branches at every prime dividing \(ab\), while the master fiber \(T^2=(V_1U_2)^2+(U_1V_2)^2\) has a rational point. This is a global fiber/covering question, not a congruence question.

## Dependencies

- \`SINGLETON_B_EXCEPTIONAL_CHARACTER_GLOBAL_PRODUCT_DESCENT_2026-12-11.md\`
- \`SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md\`
- \`QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md\`
- \`E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md\`Fix any \(r,s\ge1\). Work in \(\mathbb Z_{113}\). Choose \(a=113^r,\ b=2,\ n=1\); this makes the first Euclid pair primitive and opposite-parity. Choose a \(113\)-adic root \(\alpha\) of \(P\) reducing to either \(52\) or \(63\). By the Chinese remainder theorem, choose a positive even integer \(m\) with
\[
m\equiv\alpha+113^s c\pmod{113^{s+1}},
\qquad c\not\equiv0\pmod{113}.
\]
Since \(P'(\alpha)=2\alpha-2\) is a \(113\)-adic unit, this ensures
\[
v_{113}(U_2-V_2)
=v_{113}(m^2-2m-1)=s.
\tag{1}
\]
Set \(n=1\). Both Euclid pairs are now genuine primitive, opposite-parity integer pairs; the master root (T) and the required E1 roots are taken in (mathbb Z_{113}).

The two Euclid pairs are
\[
(U_1,V_1,W_1)=(a^2-4,4a,a^2+4),
\quad
(U_2,V_2,W_2)=(m^2-1,2m,m^2+1).
\]
Thus
\[
v_{113}(V_1)=r,\quad
U_1\equiv-4,\quad W_1\equiv4,\quad U_2\equiv V_2\pmod{113}.
\]
All \(U_1,U_2,V_2,W_1,W_2\) are units at \(113\), and \(q_B=q_C=1\) locally.

### Master-hit square

The right side
\[
(V_1U_2)^2+(U_1V_2)^2
\]
is congruent to \((U_1V_2)^2\), a nonzero square, modulo \(113\). Hensel's lemma therefore gives \(T\in\mathbb Z_{113}^{\times}\) with
\[
T^2=(V_1U_2)^2+(U_1V_2)^2,\qquad
T\equiv U_1V_2\pmod{113}.
\tag{2}
\]
Since \(U_2W_1\equiv-U_1V_2\pmod{113}\), this is precisely the singleton-\(B\) branch
\[
113\mid U_2W_1+T,\qquad 113\nmid U_2W_1-T.
\]
The exact identity
\[
(U_2W_1+T)(U_2W_1-T)
=U_1^2(U_2^2-V_2^2)
\]
then gives
\[
\boxed{v_{113}(U_2W_1+T)=s.}
\tag{3}
\]
Thus the exceptional Kummer character is \(s\bmod2\), and \(s\) was arbitrary.

### E1 square and both normalized factors

Put
\[
X=W_1W_2,\qquad Y=V_1V_2,\qquad R=X+Y,\quad L=X-Y.
\]
Here \(v_{113}(Y)=r\), while \(X\) is a unit. Modulo \(113\), \(X\equiv4W_2\), which is a square for either root choice above, since (4) and (W_2) are both squares modulo (113). Therefore
\[
R\equiv L\equiv X\pmod{113}
\]
are nonzero squares. Hensel's lemma gives \(113\)-adic square roots of both \(R\) and \(L\). Since
\[
RL=X^2-Y^2
=(W_1U_2)^2+(U_1V_2)^2=f_1,
\]
the E1 norm is a square as well. The common content \(H=q_Bq_C\) is a \(113\)-adic unit, so this is exactly the local normalized-factor condition \(R/H,L/H\in\mathbb Z_{113}^{\times2}\).

Consequently, for every prescribed pair \(r,s\ge1\), the local master-hit equation, the E1 square equation, the two separate normalized-factor square conditions, singleton-\(B\) support, and the selected \(E+G\) branch all coexist, with
\[
v_{113}(B)=r,\qquad \eta_B(113)=s\bmod2.
\]

## 4. Physical-coordinate interpretation

With the standard master dictionary and \(g\) a \(113\)-adic unit, the physical coordinates are
\[
A=U_1U_2/g,\quad B=U_2V_1/g,\quad C=U_1V_2/g,
\]
\[
E=U_2W_1/g,\quad F=U_1W_2/g,\quad G=T/g.
\]
The congruences above give
\[
v_{113}(B)=r,\qquad 113\nmid ACFG,\qquad
v_{113}(E+G)=s.
\]
The remaining physical square identities are exactly the two Euclid identities and (2); the space-diagonal square is \(f_1\). Thus this is a local solution of the full perfect-cuboid system over \(\mathbb Q_{113}\), not merely a formal solution of one isolated congruence.

## 5. Conclusion: a local no-go theorem for parity obstructions

**Theorem.** At the fixed prime \(113\), for every \(r,s\ge1\), there is a \(113\)-adic master tuple on the singleton-\(B\) stratum such that:
1. the master-hit square equation holds;
2. the E1 square equation holds;
3. both normalized Brahmagupta factors \(R/H\) and \(L/H\) are squares;
4. \(v_{113}(B)=r\);
5. \(\eta_B(113)=s\bmod2\).

In particular, the odd singleton-\(B\) character is compatible with every local valuation depth, even after imposing both square conditions. No proof of its global vanishing can come from a one-prime valuation argument or a finite-level local square test alone.

This is not a global integer solution. The \(113\)-adic choices of \(m\) and \(T\) need not be rational or integral, and simultaneous local solvability at one prime is not a local-global principle for this genus-five/master-fiber problem.

## 6. Literature comparison

The inspected literature develops global or fiberwise arithmetic beyond elementary congruences:
- Peschmann's quartic reduction identifies the simultaneous square problem and its elliptic/Kummer obstructions; it explicitly discusses the remaining covering obstruction and \(\mathbb Q(\sqrt2)\). [arXiv:2604.09328](https://arxiv.org/abs/2604.09328).
- Peschmann's torsion-intersection paper proves nonexistence on 1,072 specified master fibers, not a uniform singleton-\(B\) valuation-parity law. [arXiv:2604.28072](https://arxiv.org/abs/2604.28072).
- Cipollini eliminates the remaining 968 fibers with \(m\le100\), giving a complete bounded-fiber result for that range; the paper remains explicitly bounded in scope. [arXiv:2609.14526](https://arxiv.org/abs/2609.14526).
- Peschmann's exponent-one blocker work studies all-order prime-factor behavior of \(f_1\) over a large Master-Hit database, but the reported theorem is a verified phenomenon and the universal blocker remains conjectural. [arXiv:2605.00573](https://arxiv.org/abs/2605.00573).

I found no inspected source stating this fixed-prime, arbitrary-\((r,s)\) local construction. Its novelty is narrow and elementary: it is an explicit local flexibility theorem derived from the two Euclid parameterizations and Hensel's lemma. It is not a new global obstruction.

## 7. Next genuine target

The local system is now exhausted for this character: arbitrary parity and arbitrary valuation depth survive at one prime. The next possible obstruction must correlate **different primes** or use global rational-point information on the master fiber. A promising exact target is to determine whether the rational parameter \(m/n\) can simultaneously satisfy the required selected \(113\)-adic branches at every prime dividing \(ab\), while the master fiber \(T^2=(V_1U_2)^2+(U_1V_2)^2\) has a rational point. This is a global fiber/covering question, not a congruence question.

## Dependencies

- \`SINGLETON_B_EXCEPTIONAL_CHARACTER_GLOBAL_PRODUCT_DESCENT_2026-12-11.md\`
- \`SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md\`
- \`QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md\`
- \`E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md\`
