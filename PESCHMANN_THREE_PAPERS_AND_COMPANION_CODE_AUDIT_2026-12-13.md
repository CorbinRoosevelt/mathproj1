

## 10. Final closeout disposition (13 December 2026)

The full claim-by-claim status, exact (E_A') twist correction, generic-rank theorem, Paper 2 conjecture boundary, 2,040-fibre bounded coverage, and remaining audit dependencies are consolidated in [PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md](PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md). In brief: Paper 1's independent Kummer/2-descent obstruction survives, but its (E_A') companion rank scan is a different quadratic twist; Paper 2's universal blocker/E1 remain conjectures; Paper 3 plus Cipollini claim all 2,040 fibres with max(m,n)<=100, while the Cipollini all-order p-adic tail bound remains un-audited here. None of these results resolves the unbounded master-fibre tail or the repository's fixed (s=4) genus-five rational-point problem.

# Literature and code audit: Peschmann's three 2026 Euler-brick papers

Date: 2026-12-13

## Purpose

This note records a first-pass audit of the directly relevant papers and their public companion repository. It distinguishes proved theorems, finite-fibre results, and computationally bounded evidence. It also records what these papers do not resolve about the project's fixed genus-five T_4 cover and its remaining elliptic factor.

## 1. The three directly relevant papers

### Paper 1 — genus-three reduction and elliptic obstructions

René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328 (10 April 2026).

- Reduces a perfect cuboid to a pair of simultaneous quartic square conditions.
- Constructs the genus-three curve C_A: w^2 = lambda^8 + A lambda^4 + 1, with A=2-4c(s)^2 and s=a/b.
- Identifies three elliptic quotients E_A, E_A', E_A'' and their Jacobian decomposition up to Q-isogeny.
- Proves a Kummer-character obstruction on torsion and excludes specified 2-descent classes.
- Explicitly leaves a residual descent class untreated. It does not compute the genus-five Coleman-Chabauty set or decompose the four-dimensional Prym in the T_4 cover.

Source: https://arxiv.org/abs/2604.09328

### Paper 2 — exponent-one blockers and Mordell-Weil generation

René Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573 (1 May 2026).

- Reports an exponent-one prime blocker for every one of 151,575 fully factored Master-Hit records.
- Reports 1,222,841 further generated Master-Hits across 411 elliptic fibres, for 1,284,670 records total.
- The Mordell-Weil generation is explicitly bounded. The abstract's finite database claims should not be read as an exhaustive enumeration of all rational points on every fibre or as a global proof of cuboid nonexistence.
- The public code README says the full PostgreSQL database and factorisation logs are hosted separately; the Git repository contains scripts but not the full database dump.

Source: https://arxiv.org/abs/2605.00573

### Paper 3 — torsion-intersection on 1,072 master-tuple fibres

René Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072 (30 April 2026).

- Proves nonexistence on 1,072 specific (m,n)-fibres among the 2,040 coprime opposite-parity pairs with max(m,n)<=100.
- The key lemma: for a degree-two quotient H_{m,n}->E_q with rank(E_q(Q))=0 and no rational ramification points, |H_{m,n}(Q)|<=2|E_q(Q)_tors|. Since eight degenerate rational points are known, a quotient with torsion order four forces these to be all the points.
- For E_3, the quotient is unramified over Q; for E_uV there are four rational ramification points and a refined lift count.
- Rank zero is certified either by PARI ellrank (2-descent) or, for ambiguous bounds, by exact modular-symbol evaluation of L(E,1)/Omega_E on semistable curves, together with modularity and Kolyvagin. The paper states no GRH or BSD assumption is used for these certificates.
- This is a substantial unconditional result on finitely many fibres, not a proof for all fibres and not a solution of the global perfect-cuboid conjecture.

Source: https://arxiv.org/abs/2604.28072

## 2. Companion repository audit

Author's public repository:
https://github.com/renpe/euler-brick-obstructions

The repository contains separate paper1, paper2, and paper3 trees. The paper3 data file `paper3/data/scan_full_M100.jsonl` was fetched and parsed independently:
- 2,040 records (all coprime opposite-parity pairs in the stated range);
- 1,072 records marked proven;
- 827 proven via E_3;
- 245 proven via E_uV.

This matches the abstract and the body of Paper 3. 
The 1,072 records split exactly as follows in the fetched JSONL:
- 359 via E_3 with PARI ellrank;
- 468 via E_3 with modular-symbol nonvanishing;
- 209 via E_uV with PARI ellrank and the refined torsion-lift count;
- 36 via E_uV with modular-symbol nonvanishing and the refined torsion-lift count.

Thus the public machine-readable scan is internally consistent with the paper's total and its stated 468+36 modular-symbol resolutions.
The shorter `paper3/data/proven_fibers.csv` has 117 rows and corresponds to the earlier M_MAX=50 release described in the repository README; it is not the full M_MAX=100 list.

The main full-scan worker is `paper3/analysis/jh_torsion_full_worker.py`. Its E_3 rank-zero route uses the exact torsion-order criterion. For the refined E_uV route, it calls PARI's `hyperellratpoints` with a height bound and only accepts a lift count when the number of returned affine points plus points at infinity matches the independently computed torsion order. Older exploratory scripts such as `jh_torsion_intersect.sage` use small-height brute force and should not be confused with the later full-worker proof pipeline.

## 3. Relevance to our unresolved s=4 T_4 cover

Our fixed genus-five T_4 specialization has
[
J(C_{T_4})\sim E_A\times E_A'\times E_A''\times E_+\times E_-,
]
with known ranks 1,1,1,1,0 and the remaining factor
[
E_A'': y^2=x(x-49)(x-529),\qquad 0\leq\operatorname{rank}E_A''(\mathbb Q)\leq2.
]

Paper 3 is highly relevant methodologically: it demonstrates that rank-zero elliptic quotients plus a degree-two map can force a genus-three fibre to have only its degenerate rational points. But its 1,072 certificates are for particular master-tuple fibres. They do not certify rank zero for our fixed E_A''; our exact local-root-number calculation gives W(E_A'')=-1, unlike the rank-zero quotients used in those certificates. Nor does Paper 3 compute the rational points on our genus-five T_4 cover.

Paper 2's large database and blocker phenomenon concern the Master-Hit surface and its boundedly generated records. They may provide useful arithmetic data, but do not directly resolve the fixed E_A'' rank or the genus-five T_4 rational-point problem.

## 4. Concrete next research tasks

1. Reproduce the 1,072-fibre rank-zero and torsion criteria from the public Paper 3 scripts, rather than treating the abstract as a black box.
2. Derive the exact change of variables between the fixed T_4 genus-five cover and the master-tuple fibre models, if one exists. Do not identify elliptic factors solely because the papers use the same labels E_A'' or E_3.
3. Search the author's paper1/paper3 scripts and data for any specialization isomorphic or isogenous to the exact model y^2=x(x-49)(x-529). A match must be established by exact invariants or an explicit isogeny, not visual resemblance.
4. Continue the independent descent on the fixed E_A'', including the surviving d=2,3,5 coverings. The new d=2 gcd reduction is not yet an insolubility proof.

## 5. Status discipline

No global perfect-cuboid nonexistence theorem is claimed. No rank determination for the fixed E_A'' is claimed. The 1,072 Paper 3 fibres are genuine finite-fibre results, and the 1,284,670 Paper 2 Master-Hits are finite computational records. The next step is to test exact model correspondences and reproduce the relevant certificates.


## 6. Exact j-invariant test against the Paper 3 E_3 family

The model comparison can be sharpened from a finite scan to an exact exclusion of **Q-isomorphism** with every rational master-tuple E_3 fibre.

Paper 3 gives
\[
E_3:\quad v^2=(V_2^2w^2+4U_2^2)(W_2^2w^2+4U_2^2),
\]
where \(U_2=m^2-n^2\), \(V_2=2mn\), and \(W_2=m^2+n^2\), with \(m,n\in\mathbb Q\), \(mnU_2V_2W_2\ne0\). For a quartic \(y^2=(Aw^2+C)(Bw^2+C)\), its Jacobian has a model
\[
Y^2=X\bigl(X^2-2C(A+B)X+C^2(A-B)^2\bigr)
 =X(X-C(\sqrt A+\sqrt B)^2)(X-C(\sqrt A-\sqrt B)^2).
\]
Here \(A=V_2^2\), \(B=W_2^2\), \(C=4U_2^2\), and \(C=(2U_2)^2\) is a rational square. Thus the two nonzero 2-torsion roots, up to a common square scaling and signs, have ratio
\[
\lambda_{m,n}=\left(\frac{V_2+W_2}{V_2-W_2}\right)^2
=\left(\frac{(m+n)^2}{-(m-n)^2}\right)^2
=\left(\frac{m+n}{m-n}\right)^4.
\]
The sign is immaterial to the cross-ratio convention; the ratio is a positive rational fourth power.

For our fixed curve \(E_A'':Y^2=X(X-49)(X-529)\), the Legendre parameter is \(\lambda_0=49/529\), and
\[
j(E_A'')=256\frac{(1-\lambda_0+\lambda_0^2)^3}{\lambda_0^2(1-\lambda_0)^2}
=\frac{16840406336564161}{604708416900}.
\]
Two Legendre parameters give the same j-invariant only if one is among the six transforms \(\lambda_0,1-\lambda_0,1/\lambda_0,1/(1-\lambda_0),\lambda_0/(\lambda_0-1),(\lambda_0-1)/\lambda_0\). These six values are
\[
\frac{49}{529},\quad\frac{480}{529},\quad\frac{529}{49},\quad\frac{529}{480},\quad-\frac{49}{480},\quad-\frac{480}{49}.
\]
The last two are negative, while \(\lambda_{m,n}>0\). None of the first four is a rational fourth power: their prime valuations include respectively exponents \(2,-2\) at 7 and 23; \(5,1,1,-2\) at 2,3,5,23; and the corresponding reversed/negated exponents for the reciprocals. A rational fourth power has every prime valuation divisible by four.

**Conclusion:** no rational master-tuple E_3 fibre in this family is Q-isomorphic to our fixed \(E_A''\). This is an exact all-rational-parameters statement, not merely a scan up to \(\max(m,n)=100\).

**Limit:** this j-invariant argument does not exclude Q-isogeny. Different j-invariants can occur in the same isogeny class, and rank is preserved under Q-isogeny. The next meaningful comparison is therefore an isogeny-class test (for example via conductors and explicit rational isogenies), not another search for an identical model. It also does not address the Paper 3 \(E_{uV}\) quotient.

The quartic/Jacobian calculation above is the standard binary-quartic invariant calculation; it should be retained as a derivation, not mistaken for an isogeny computation.


## 7. Small-prime rational-isogeny tests against both Paper 3 quotient families

The preceding Legendre-parameter calculation applies to **both** Paper 3 elliptic quotient families, not just (E_3). The (E_{uV}) quartic has the corresponding form
\[
V^2=(V_2^2u^2-4U_2^2)(W_2^2u^2-4U_2^2).
\]
Changing the common sign of the constant term changes the signs of the two nonzero Jacobian 2-torsion roots together, but not their ratio. Thus both quotient families have the same (j)-invariant family, parametrised by a rational Legendre parameter (t^4), up to the six Legendre transformations. In particular, the preceding direct-isomorphism exclusion covers (E_{uV}) as well.

I then tested whether our fixed curve could be connected to any member of either family by a **rational cyclic isogeny of prime degree 2, 3, or 5**. For a rational cyclic ℓ-isogeny, the target j-invariant must be a rational root of the classical modular polynomial \(\Phi_\ell(j_0,Y)\), where
\[
j_0=16840406336564161/604708416900.
\]
The modular-polynomial tables used for the degree-5 calculation are the public tables maintained by Andrew Sutherland at MIT (the page documents the coefficient-file convention and construction references): https://math.mit.edu/~drew/ClassicalModPolys.html.

### Degree 2

The three rational 2-isogeny quotients of (E_A'') have j-invariants
\[
\frac{65553197996161}{20996010000},\quad
\frac{898045580910239}{115117148363070},\quad
\frac{67176973097223766561}{91487391870}.
\]
For the first, the six rational Legendre parameters are
\[
225/64,\ -161/64,\ 225/161,\ -64/161,\ 161/225,\ 64/225.
\]
None is a rational fourth power: the positive values have prime valuations not all divisible by four, and the negative values cannot be fourth powers. For each of the other two quotient j-invariants, the degree-six Legendre equation factors as three irreducible quadratics over \(\mathbb Q\), so there is no rational Legendre parameter at all. Hence none of the three 2-isogenous quotients is Q-isomorphic to a member of either Paper 3 family.

### Degrees 3 and 5

Exact substitution and factorisation over \(\mathbb Q\) gives:
- \(\Phi_3(j_0,Y)\) is irreducible of degree 4 in \(Y\);
- \(\Phi_5(j_0,Y)\) is irreducible of degree 6 in \(Y\).

The degree-5 polynomial is degree 6, as expected for the classical prime-level modular polynomial. The MIT coefficient file lists only terms up to symmetry; the reflected off-diagonal terms were included in reconstructing the full polynomial. Neither polynomial has a rational root. Therefore there is no rational cyclic 3-isogeny or rational cyclic 5-isogeny from (E_A'') to a member of either Paper 3 quotient family.

### Scope of this conclusion

Combining Sections 6 and 7, no Paper 3 quotient curve is Q-isomorphic to (E_A''), and no such curve is the target of a rational cyclic isogeny of prime degree 2, 3, or 5 from (E_A'').

This is **not** a complete Q-isogeny-class exclusion. It does not test other prime degrees; nor does it rule out a Q-isogeny whose kernel is non-cyclic and does not admit a rational subgroup of prime order. No rank certificate from Paper 3 can therefore be transferred to our curve on the basis of this work. The exact modular-polynomial factorisations are arithmetic computations, not a rank computation.


## Superseding rank certificate (2026-12-13)

The earlier notes about the root number of E_A'' and the absence of a rank certificate are superseded. An exact PARI/GP 2-descent on the minimal model [1,-144,0,1548,396] returned [0,0,2,[]] (both effort 0 and effort 10), proving rank E_A''(Q)=0 unconditionally. PARI computes global root number +1. The reproducible workflow and full evidence are in
PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md.


## 8. M-195 quartic obstruction: exact prior-art boundary (13 December 2026)

The project's d=2 branch now reduces to the binary quartic
\[
s^2=72a^4+289a^2b^2+200b^4
 =(9a^2+8b^2)(8a^2+25b^2).
\]
M-195 proves that this equation has no solution for any nonzero integer
pair (a,b), without a primitivity or mod-3 hypothesis. Homogeneity
reduces to a primitive pair; the two quadratic factors are coprime by
the gcd-161 identity and the mod-7/mod-23 nonresidue checks; modulo 3,
one of the factors is always 2.

**Comparison with Peschmann's papers.** Paper 1, section 10, proposes the genus-five
cover C_T4:z^2=f(P+T4)/f(P) and explicitly leaves a rank/Prym
decomposition gap. It does not display the present d=2 quartic model:
searches of the primary PDF for the exact coefficients 960 and 3448
return no match. Paper 3 proves nonexistence on 1,072 specified
master-tuple fibres by rank-zero elliptic quotients and torsion
intersection; its primary PDF likewise contains no match for 960 or
3448. These are important conceptual and methodological predecessors,
but neither inspected paper states this exact covering obstruction.

**Comparison with this repository.** The repository's own prior-art map
is part of the literature audit, not merely a log of our discoveries:
see EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md,
SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md, research/sources.json, and
the exact curve/isogeny comparison above. A repository code search
finds the reduced quartic in the earlier M-193 local-sieve note, the
parent d=2 reduction, and the M-195/M-196 cross-references; the
quadratic factor split is first recorded in M-195. Thus the strengthened
all-integer theorem is new relative to the project's prior recorded
deductions. Public exact-coefficient searches also returned no direct
match, but that is not a proof of literature novelty.

**Novelty status:** mathematically proved and new within the current
repository's deduction history; external novelty remains provisional
pending a wider search of older quartic/Thue and 2-descent literature.
The underlying genus-five strategy and elliptic-descent framework are
not claimed as new.


## 9. Cipollini's complementary 968-fiber elimination (literature update, 13 December 2026)

A fourth directly relevant paper must now be included:

Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526 (13 September 2026):
https://arxiv.org/abs/2609.14526

Its theorem eliminates the 968 admissible \((m,n)\)-pairs left over from Peschmann's 1,072-fiber result. The two papers together prove nonexistence on **all 2,040 admissible master-tuple fibers with \(\max(m,n)\le100\)**. This is an unconditional bounded-fiber theorem, not the global perfect-cuboid conjecture: a hypothetical master tuple is not known to satisfy \(m\le100\).

The architecture of Cipollini's proof is worth retaining:
- A full five-descent on each of the 968 fibers leaves only the degenerate rank-three survivor space; modulo signs, the remaining classes are the identity and infinity classes.
- The infinity class is eliminated uniformly by mapping over \(\mathbb Q(i)\) to the CM curve \(y^2=x^3-x\), whose rank over \(\mathbb Q(i)\) is zero.
- The identity class is eliminated by explicit cross-covers, Kummer parity, exact rank-zero quotients, and whole-fiber concordant-form arguments.
- The final 120 fibers require a correlated \(p\)-adic height/Kummer sieve; the paper keeps local disks and bad-prime contributions in the same state calculation and gives all-order tail bounds.
- Two terminal fibers, \((80,33)\) and \((94,93)\), use higher 2-isogeny descent; other final fibers use exact rank-zero descents, modular-symbol \(L\)-value certificates, or height/Kummer sieves.

The companion package is public:
https://github.com/mrricky22/968-fibers
It contains the exact inputs, scripts, outputs and fiber-by-fiber data. The paper states that bounded rational-point searches are not used for completeness.

### A correction inherited from the literature

Cipollini explicitly corrects a printed resultant in Peschmann's 1,072-fiber paper: the resultant in the genus-three \(H_{m,n}\) model is not the printed \(256U^4V^4\). The corrected expression is given in Cipollini §1, immediately after the discriminant identities. The correction does not affect the nonvanishing, smoothness, or genus-three conclusion, but any future symbolic reproduction should use Cipollini's corrected resultant rather than copy the earlier printed value.

### Relation to the repository's fixed \(s=4\) results

The 2,040-fiber theorem fixes \((m,n)\) and proves the absence of a positive specialization in the other Pythagorean parameter pair. The repository's M-191 theorem fixes \(s=a/b=4\) and classifies the corresponding genus-five curve while leaving the other parameter free. These are complementary slices of the two-parameter master-tuple space. Neither subsumes the other: M-191 is one fixed \(a/b\) slice with unbounded \((m,n)\), while the combined Peschmann–Cipollini result covers every \(a/b\) on the finite set \(\max(m,n)\le100\).

### Relation to M-199/M-200/M-201

M-201 gives the general discrepancy explicitly: with \(V=8s(1-s^2)/(1+s^2)^2\), the code model is a quadratic twist of the actual quartic-quotient Jacobian by
\[
d(s)=-s(1-s^2).
\]
At \(s=1/4\), the actual quotient has rank one and the code model rank zero. This affects the interpretation of the Paper 1 rank scan, but not its unconditional nonexistence theorem. The actual quotient has the explicit point \((-4,1920/289)\), and PARI proves rank exactly one. This is independently consistent with Paper 1 §6.4, which gives the Weierstrass roots \(0,-(\alpha-\beta)^2,-(\alpha+\beta)^2\) for \(E_A'\); at this parameter those are \(0,-2116/289,-196/289\). The code model's rank-zero output therefore does not match the quotient model explicitly written in the paper. The companion script's separate (E_A) Weierstrass model matches the paper's (E_A) quotient, so this audit does not affect its reported 42 rank-zero specializations. The completed 119-specialization PARI workflow finds no rank-zero actual quotient among the 119 tested: all 119 actual ranks are certified positive, while the code model has 54 rank-zero cases, all mismatches (run 49182956598). M-203 strengthens this finite audit to a generic statement: the actual (E_A') family has a rational section (P(s)=(-4,4V(s))) that is non-torsion, so its generic rank is at least one.

M-199/M-200 concern the Sha[2] structure of the rank-zero \(E_A''\) factor and its 2-isogenous partner. The actual \(E_A'\) quartic quotient at \(c=161/289\) has rank one; its Jacobian and 2-isogenous target are the common \(-1\)-twists of the M-199 pair. M-201 identifies a separate \(-15\)-twist used by the Paper 1 companion rank-scan script, which is not the quotient Jacobian. These are elliptic arithmetic results at the same parameter value; they are not any of the 2,040 master-tuple fiber nonexistence certificates, and should not be counted as additional eliminated \((m,n)\)-fibers.

A scope clarification: Paper 3's companion rank worker (paper3/analysis/jh_full_decomp.sage) constructs its three elliptic factors by applying PARI's ellfromeqn directly to the quartic quotient equations. That is a different computation from Paper 1's hand-written E_A' Weierstrass model, so M-201 does **not** establish a defect in Paper 3's 1,072-fiber proof. Paper 2's pari_rank_scan.sage also uses ellfromeqn for its quartics; its separate metadata issue is that it names PARI's third ellrank output sha2_dim even though that output is the dimension of Sha[2]/2Sha[4], not generally the full Sha[2] dimension.

The literature tree now relevant to this project is:
1. Peschmann Paper 1 (arXiv:2604.09328): genus-three curve, three elliptic quotients, Kummer/2-descent obstructions.
2. Peschmann Paper 2 (arXiv:2605.00573): exponent-one blockers and bounded Master-Hit/Mordell–Weil database construction.
3. Peschmann Paper 3 (arXiv:2604.28072): structural master-tuple converse and 1,072 fiber eliminations.
4. Cipollini (arXiv:2609.14526): complementary 968 eliminations; together with Paper 3 covers all 2,040 fibers through \(m=100\).
5. The repository's M-191 and M-195–M-203: a fixed \(s=4\) genus-five classification, a separate d=2 torsor obstruction, and the Sha/twist refinements. These are not a global perfect-cuboid proof.


## M-200 strengthening — full 2-primary vanishing on the actual quartic quotient pair

The exact rank-one PARI outputs for the actual quartic Jacobian pair are [1,1,0,[point]] on both curves. Their rational 2-torsion dimensions are T=2 and T=1. Using PARI's \(r_2=C-T-s\) and \(C=T+R+S\), with R=1 and s=0, gives S=dim Sha[2]=0 on each curve. This implies the stronger unconditional statement Sha(F_1)[2∞]=Sha(F_2)[2∞]=0: any nonzero 2-primary torsion element would have a nonzero multiple of order two. No finiteness conjecture is used.

This is a specific twist comparison, not a new general phenomenon: quadratic twists with varying rank and Selmer rank are a classical subject (Mazur–Rubin, *Ranks of twists of elliptic curves and Hilbert's tenth problem*, Invent. Math. 181 (2010), https://link.springer.com/article/10.1007/s00222-010-0252-0). The exact arithmetic for the Peschmann specialization is recorded in [M-200](M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md).


## 10. Important genus-five distinction: M-191 is not yet Peschmann's \(C_{T_4}\)

Paper 1, §10, defines the genus-five curve
\[
C_{T_4}:\quad z^2=\frac{f(P+T_4)}{f(P)}
\]
as a double cover of the specialized elliptic curve \(E_A\). Its distinguished deck involution has elliptic quotient \(E_A\), and the paper leaves the rank of its Jacobian/Prym factor unresolved.

The repository's M-191 curve is a different genus-five construction:
\[
C_{\mathrm{biq}}:\quad
\alpha^2=h^4+2ch^2+1,\qquad
\beta^2=h^4-2ch^2+1.
\]
It is a biquadratic fibre product over \(\mathbb P^1_h\), with a natural degree-two quotient to the genus-three curve \(C_A\) and two other natural elliptic quotients
\[
Q_\pm:\quad y^2=h^4\pm2ch^2+1.
\]
At \(c=161/289\), the exact \(j\)-invariants are
\[
j(Q_+)=j(Q_-)=\frac{330240275458561}{67652010000},
\]
whereas the elliptic base \(E_A:y^2=(x+A)(x-2)(x+2)\), \(A=2-4c^2\), of Peschmann's \(C_{T_4}\) has
\[
j(E_A)=\frac{164810665209657549410090824321}{60743509039087274201760000}.
\]
Thus the displayed natural elliptic quotient of \(C_{T_4}\) is not either of the displayed natural elliptic quotients \(Q_\pm\) of M-191. This rules out identifying the two *as these displayed double-cover models*; it is not, by itself, a proof that the abstract genus-five curves cannot be isomorphic under some other involution.

Accordingly, M-191's exact 16-point classification does **not** currently solve the \(C_{T_4}\) rational-point problem posed in Paper 1, §10. The two genus-five curves must remain separate objects in the project map until an explicit birational/isomorphism or a stronger non-isomorphism argument is supplied. M-199/M-200 concern the elliptic quotients and their quadratic twists; they do not compute \(J(C_{T_4})(\mathbb Q)\) or its Prym rank.


### M-203 update: an explicit 2-isogenous elliptic quotient

The M-191 fibre product has three further involutions with genus-one quotients
\[
(h,\alpha,\beta)\mapsto(-1/h,-\alpha/h^2,-\beta/h^2)
\]
whose quotient is the genus-one quartic \(y^2=q^4-8q^2+16c^2\). Its Jacobian is \(y^2=x(x+1024)(x+3600)\), a 2-isogenous curve to Peschmann's \(E_A''\) factor \(y^2=x(x-49)(x-529)\). This gives M-191 a second rank-zero elliptic descent and an independent proof of its 16-point classification; see [M-203](M203_S4_GENUS_FIVE_THREE_ELLIPTIC_QUOTIENTS_AND_SECOND_RANK_ZERO_DESCENT_2026-12-13.md).

This improves the structural connection to Paper 1, but the quotient is the 2-isogenous partner of \(E_A''\), not \(E_A\). The Paper 1 curve \(C_{T_4}\to E_A\) therefore remains a distinct covering problem unless a separate birational or isogeny-of-coverings argument is supplied. The new quotient does not yet determine the Prym rank left open in Paper 1, §10.


## Database labels for the Sha twist pair

The strengthened PARI audit identifies the untwisted Peschmann quotient pair as \(F_1=38640\mathrm{cf}4\) and \(F_2=38640\mathrm{cf}5\), in isogeny class 38640.cf. Their common \(-1\)-twist is \(E=4830\mathrm{bh}3\) and \(J=4830\mathrm{bh}6\), in isogeny class 4830.bh. The exact minimal models are printed by PARI's database-identification routine in [successful run 49184008505](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505). These labels make the twist relationship visible in the standard Cremona/LMFDB database, rather than relying only on equation or \(j\)-invariant comparisons.
