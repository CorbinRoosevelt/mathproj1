# Prime allocation, six physical gcd atoms, and the six Euclid factors

**Date:** 2026-12-09  
**Scope:** Crosswalk of the all-odd torsion-T prime-allocation theorem, the physical six-atom decomposition, and the three-triangle Euclid-factor square identity. This is an exact synthesis of existing results, not a new global obstruction.

## 1. Three coordinate systems for the same prime

For a hypothetical primitive perfect cuboid, let \(A\) be the odd edge, \(B,C\) the even edges, \(E,F,G\) the face diagonals, and \(D\) the space diagonal. Set
\[
N=\operatorname{sf}(ABCD/2),\qquad
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}.
\]
The three \(t_i\) are positive rationals below 1 and satisfy
\[
N\eta_i^2=t_i(1-t_i^2),\qquad
t_1t_2+t_1t_3+t_2t_3=1,\qquad
[t_1t_2t_3]=[N].
\]

In the all-three-odd rank-two Kummer-T branch, the additional conditions are
\[
q/N\in\mathbb Q^{\times2},\quad
A_T:=\prod_i(1+t_i)\in\mathbb Q^{\times2},\quad
B_T:=\prod_i(1-t_i)\in\mathbb Q^{\times2}.
\]
The symbol \(A_T\) is distinguished from the physical edge \(A\).

The existing full-\(N\) allocation theorem proves that, for every prime \(p\mid N\), exactly one of
\[
v_p(t_1),\ v_p(t_2),\ v_p(t_3)
\]
is nonzero, and that nonzero valuation is odd. The same exact-one allocation is recorded for the two-odd Kummer-T pattern in RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md. It is **not** a theorem for every Kummer target or for rank three.

This gives a prime-index map
\[
\iota:\{p:p\mid N\}\longrightarrow\{1,2,3\},
\]
defined by the unique nonunit \(t_{\iota(p)}\). The map is a bookkeeping invariant of these T-target branches; it is not yet identified with a physical gcd-atom label.

## 2. The sign of the valuation selects one of six pair factors

Write each reduced fraction as
\[
t_i=\frac{a_i}{b_i},\qquad 0<a_i<b_i,\qquad \gcd(a_i,b_i)=1.
\]
For \(\{i,j,k\}=\{1,2,3\}\), define
\[
\Delta_i^-:=b_jb_k-a_ja_k,\qquad
\Delta_i^+:=b_jb_k+a_ja_k.
\]
These are not cuboid diagonals; the superscripts denote the sign in the pair product.

Fix \(p\mid N\), and let \(i=\iota(p)\). The other two \(t_j,t_k\) are \(p\)-adic units. Their individual curve equations imply
\[
v_p(1-t_j^2)>0,\qquad v_p(1-t_k^2)>0.
\]
If \(p\) is odd, \(t_j,t_k\equiv\pm1\pmod p\).

- If \(v_p(t_i)>0\), compatibility gives \(t_jt_k\equiv1\pmod p\), so \(a_ja_k\equiv b_jb_k\pmod p\), and \(p\mid\Delta_i^-\).
- If \(v_p(t_i)<0\), compatibility gives \(t_j+t_k\equiv0\pmod p\), so \(t_jt_k\equiv-1\pmod p\), and \(p\mid\Delta_i^+\).

At \(p=2\), all four numerator/denominator entries for the two unit coordinates are odd, so both \(\Delta_i^-\) and \(\Delta_i^+\) are even; the sign-sensitive conclusion is only needed for odd primes.

Consequently the full-\(N\) divisibility already proved in TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md,
\[
N\mid\prod_{i=1}^3\Delta_i^-\Delta_i^+,
\]
has a sharper *labelled witness*: every odd prime \(p\mid N\) divides the factor \(\Delta_{\iota(p)}^-\) or \(\Delta_{\iota(p)}^+\), with the sign determined by the sign of the unique nonzero valuation. This does not assert that no other \(\Delta\)-factor is divisible by \(p\).

## 3. Pullback to the six physical gcd atoms

The physical support atoms are
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
They are pairwise coprime. In fact, they are exactly the six pairwise gcds of the four physical lengths \(A,B,C,D\):
\[
\gcd(A,B)=v,\quad \gcd(A,C)=u,\quad \gcd(B,C)=e,
\]
\[
\gcd(A,D)=q_A,\quad \gcd(B,D)=q_B,\quad \gcd(C,D)=q_C.
\]
For the last three equalities use the elementary right-triangle identity \(\gcd(r,h)=\gcd(r,s)\) when \(r^2+s^2=h^2\), applied to \((A,G,D)\), \((B,F,D)\), and \((C,E,D)\).

Thus a prime belongs to one of the six atoms if and only if it divides at least two of \(A,B,C,D\); pairwise coprimality says it can belong to at most one such pair.

For an odd prime \(p\), put
\[
\alpha=v_p(A),\quad\beta=v_p(B),\quad
\gamma=v_p(C),\quad\delta=v_p(D).
\]
Then
\[
p\mid N\quad\Longleftrightarrow\quad
\alpha+\beta+\gamma+\delta\equiv1\pmod2.
\]

If \(p\) belongs to the atom \(\lambda=\gcd(L_r,L_s)\), write \(r=v_p(L_r)\), \(s=v_p(L_s)\). The other two lengths are \(p\)-units, and
\[
v_p(ABCD)=r+s=2\min(r,s)+|r-s|
=2v_p(\lambda)+|r-s|.
\]
Therefore
\[
\boxed{p\mid N\iff |r-s|\text{ is odd}\qquad(p\mid\lambda).}
\]
If \(p\) belongs to none of the six atoms, it divides at most one of \(A,B,C,D\), and \(p\mid N\) exactly when that single nonzero length valuation is odd. This makes the six-atom support decomposition complete for the parity of \(ABCD\): the atom tells us the pair, while the valuation excess (or the lone valuation) decides whether \(p\) enters \(N\).

The six atoms also control the product-only coordinates \(x=E-B,\ y=F-C,\ z=D-G\): for \(p\mid A\), the atoms \(v,u,q_A\) respectively identify the only coordinate that can have an intermediate valuation. This is a different projection of the same support data. The unresolved issue is how this physical coordinate label determines the half-angle index \(\iota(p)\).

A useful immediate filter is
\[
3\nmid q_Aq_Bq_C,
\]
because every prime in a \(q\)-atom is \(1\bmod4\). Therefore if \(3\mid N\), the physical prime 3 is either in one of \(u,v,e\) or in none of the six atoms. The local T-branch theorem then assigns it to exactly one \(t_i\), and the 3-adic asymmetry note further says that the two unit coordinates have unequal positive odd valuations of \(1-t_j^2\), one exactly the absolute value of the nonzero \(v_3(t_i)\). This gives a concrete local test for any proposed map from \(\{u,v,e\}\) to the half-angle index \(\iota(3)\).

### The still-open incidence problem

There are six physical atoms and six signed half-angle pair factors \(\Delta_i^\pm\). The equal cardinalities are suggestive but do not prove a bijection. The missing theorem is an explicit prime-by-prime rule connecting:
1. the atom containing \(p\), or the fact that \(p\) is in no gcd atom;
2. the parity of the residual physical length valuations;
3. the unique half-angle index \(\iota(p)\);
4. the sign \(\operatorname{sgn}v_p(t_{\iota(p)})\), hence the selected \(\Delta_i^\pm\).

This should be attacked by substituting the exact half-angle formulas into the six atom strata and doing \(p\)-adic expansions. A table inferred from numerical examples is not enough.

## 4. Exact bridge to the six Euclid factors

For each derived triangle, divide by its leg gcd \(K_i\) and choose primitive Euclid parameters \((m_i,n_i)\), with
\[
m_i>n_i>0,\quad \gcd(m_i,n_i)=1,\quad m_i+n_i\text{ odd}.
\]
Exactly one of the three numerator legs \(AD/K_A,BD/K_B,CD/K_C\) is even, by the strict 2-adic gap in the physical edges.

For a triangle whose numerator leg is odd,
\[
t_i=\frac{m_i-n_i}{m_i+n_i}.
\]
For the unique triangle whose numerator leg is even,
\[
t_k=\frac{n_k}{m_k}.
\]
These two cases are important: treating all three \(t_i\) as \((m_i-n_i)/(m_i+n_i)\) would lose the single factor of 2 in the product square class.

After relabelling so the even-numerator triangle is \(k=3\), the reduced fractions are
\[
(a_1,b_1)=(m_1-n_1,m_1+n_1),\quad
(a_2,b_2)=(m_2-n_2,m_2+n_2),\quad
(a_3,b_3)=(n_3,m_3).
\]
The all-odd T denominator theorem gives the exact integer-square identity
\[
\boxed{
(m_1^2-n_1^2)(m_2^2-n_2^2)m_3n_3=N\ell^2
}
\]
for some \(\ell\in\mathbb Z_{>0}\). This is simply \(H a_1a_2a_3=N\ell^2\) with \(H=b_1b_2b_3\), now expressed in primitive triangle parameters.

Independently, the physical diagonal-sum identity M-15 gives
\[
\boxed{\prod_{i=1}^3m_i(m_i+n_i)=w^2}
\]
for an integer \(w=ABC\mathcal Z/(2K_0)\), where \(\mathcal Z\) is the rational hyperbola coordinate and \(2K_0\mid ABC\mathcal Z\) is already proved in the M-15 note.

Multiplying the two squareclass identities and removing square factors yields the complementary-factor relation
\[
\boxed{
[N]=
[m_1(m_1-n_1)\,m_2(m_2-n_2)\,n_3(m_3+n_3)].
}
\]
The formula is invariant under permuting the three triangles, provided \(k\) denotes the unique even-numerator triangle and \(i,j\) the other two.

This is a new coordinate-level way to combine the \(N\)-allocation identity with the residual all-odd T square condition. It is not an additional obstruction: it is algebraically equivalent to those two existing squareclass/integer-square identities. Its value is that it puts \(N\) on three complementary Euclid factors, which can now be compared with the cross-triangle parity law
\[
v_p(m_1(m_1+n_1))+v_p(m_2(m_2+n_2))
+v_p(m_3(m_3+n_3))\equiv0\pmod2.
\]

### New question: can the complementary factors be atom-labelled?

For odd \(p\mid N\), the unique nonunit \(t_i\) forces \(p\) into exactly one of the two coprime factors representing its numerator or denominator:
- \(m_i-n_i\) or \(m_i+n_i\), if the numerator leg is odd;
- \(n_i\) or \(m_i\), if the numerator leg is even.

The square identity \(\prod m_i(m_i+n_i)=w^2\) forces any odd valuation in one of its six factors to be matched in another triangle. The question is whether the physical atom and the sign allocation determine where that compensating valuation must occur. No cross-triangle gcd theorem of this strength is currently proved.

## 5. Connection to the 5-adic E1 trident

At \(p=5\), the physical six-atom theorem says exactly one atom contains 5 for every primitive Euler brick. The E1 normalization gcds \(h_A=gq_A,h_B=gq_B,h_C=gq_C\) therefore have only the four support patterns
\[
000,\quad010,\quad001,\quad111.
\]
Plick's modulo-125 theorem further says that the 5-adic valuation budget across the seven physical lengths totals at least four, with one length divisible by 25 and a second 25-divisible length or two additional 5-divisible lengths among the remaining six.

The torsion-T allocation theorem gives a different coordinate description if \(5\mid N\): exactly one \(t_i\) has odd nonzero 5-adic valuation, selecting one \(\Delta_i^\pm\). The new joint question is whether the unique physical 5-atom, its E1 signature, and Plick's exponent budget determine the selected half-angle index and sign. Since all three statements are exact but presently expressed in different coordinates, this is a finite, sharply formulated bridge problem.

## 6. The 3-adic refinement as a model case

If \(3\mid N\) in the all-odd T branch, write \(e=v_3(t_i)\ne0\) for the unique nonzero valuation. The other two coordinates are units and
\[
\{v_3(1-t_j^2),v_3(1-t_k^2)\}=\{|e|,f\},\qquad f>|e|,\quad f\text{ odd}.
\]
For a unit \(t=a/b\), this is
\[
v_3((b-a)(b+a))=v_3(1-t^2).
\]
Thus exactly one of the two unit coordinates has 3-adic distance to \(+1\) or \(-1\) of the same order as the exceptional coordinate's valuation; the other is strictly closer to one of these signs. The sign pattern is same-sign for \(e>0\) and opposite-sign for \(e<0\).

This is a model for what a full atom-to-half-angle incidence theorem might look like: not just “the prime is in one coordinate,” but a valuation equality and strict inequality among the other two coordinates.

## 7. Research questions and priority

1. Prove the full six-atom to six-\(\Delta_i^\pm\) local incidence table for odd primes, including primes in no gcd atom.
2. Derive exact \(p\)-adic expansions for \(t_1,t_2,t_3\) in each atom stratum \(u,v,e,q_A,q_B,q_C\); distinguish the prime's residual valuation from the atom's gcd exponent.
3. Combine the atom-labelled \(\Delta\)-factor with the complementary Euclid-factor identity to force a cross-triangle gcd or valuation constraint.
4. Specialize first to \(p=3\) and \(p=5\), where independent local theorems already supply extra asymmetry or exponent budget.
5. Determine whether the all-odd T exact-one allocation and two-odd T exact-one allocation can be packaged as one theorem on the rank-two Kummer target and odd-index set. Do not extend it to O-target or rank-three configurations without proof.
6. Use the full denominator identities \(H a_1a_2a_3=N\ell^2\), \(N\mid\prod_i\Delta_i^-\Delta_i^+\), and \(\prod_i m_i(m_i+n_i)=w^2\) to seek a height or radical inequality. The current bounds \(H^2>3\sqrt3N\) and \(N<H^4\) are lower bounds on denominator height, not contradictions.

## 8. Status and source crosswalk

Existing inputs:
- M-06/M-09/M-12: six physical gcd atoms, E1 cross-gcd trident, and derived-triangle gcd product.
- M-13: \([t_1t_2t_3]=[N]\).
- M-15: all-odd T diagonal-sum and six-Euclid-factor square identity.
- K-02: two-odd T exact-one allocation.
- TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md: all-odd T exact-one allocation and full denominator identities.
- TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md: strict 3-adic asymmetry.
- E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md: four E1 normalization support patterns and Plick crosswalk.

The complementary-factor identity is registered as M-17. The physical six-atom to signed-factor incidence table remains open. The perfect-cuboid problem remains open.


## Graph-theoretic crosslink

See [K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md): the six gcd atoms are the edges of (K_4). This note's incidence/character/selector data can be read as cycle-space, cut-space, star-at-(A), or residual-triangle data as specified there. The graph interpretation is support-level and does not upgrade this note's result into a global cuboid obstruction.


## Sum–difference valuation crosslink (M-23)

The formulas t1=(EF−BC)/(AD), t2=(EG−AC)/(BD), t3=(FG−AB)/(CD) imply that a nonzero p-adic valuation of t_i requires p to divide the corresponding physical endpoint pair. Thus an atom u,v,e excludes respectively T indices 2,3,1; q-atoms do not distinguish indices. The exact sum/difference balance identifies the weighted datum still missing for signed Δ_i selection. See TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md.


## Ordinary-edge valuation leader theorem (M-24)

For an odd prime p in one of u=(A,C), v=(A,B), e=(B,C), the endpoint valuations are unequal whenever p|N. The larger-valuation endpoint among A,B,C determines the unique nonunit torsion parameter: A↦t1, B↦t2, C↦t3. The corrected valuation-pair argument shows that the selected parameter has exact magnitude equal to the endpoint valuation gap; its sign can be either positive or negative depending on which of the sum/difference factors carries the high valuation. See M-32 for the full support-stratum magnitude theorem. See [ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md](ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md) (M-24).

This completes the atom-to-index lookup on the three ordinary-edge atoms, but not on q_A,q_B,q_C or the D-only/no-atom stratum. It is valid as an all-three-odd rank-two Kummer-T index statement; the local valuation inequalities themselves are elementary cuboid identities.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Edge-supported prime partition (M-25)

Let \(N_i\) be the product of odd primes \(p\mid N\) for which \(t_i\) is the unique nonunit. The completed support-to-index theorem gives
\[
N_{\rm odd}=N_1N_2N_3,\qquad \gcd(N_i,N_j)=1,\qquad
N_1\mid A,\quad N_2\mid B,\quad N_3\mid C.
\]
The F2 decoder identifies the six-atom support; M-24 uses the valuation leader on \(u,v,e\), and M-25 fixes the diagonal atoms \(q_A,q_B,q_C\) and excludes D-only support. The parity matrix itself does not encode the valuation leader. See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## Genus-five Kummer crosslink (M-26)

The master-tuple coordinates map exactly to Cipollini's genus-five curve by \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\). The three pairwise split elliptic quotients and the fourth three-factor quotient carry four explicit points that are all doubles; their Kummer images are trivial and their halves are correlated. M-25's \(N_i\)-partition becomes \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). The atom-divisor pullback to the four elliptic halves remains open. See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md.


## Exact magnitude/sign correction (M-32)

The earlier M-24 proof's assertion that the selected ordinary-edge torsion valuation is always positive was too strong: cancellation in the selected sum can make its valuation the larger member of the pair. The corrected statement is that its absolute value is exactly the endpoint valuation gap, while its sign is selected by the sum-versus-difference factor. M-32 extends the exact-magnitude rule to diagonal atoms and singleton A/B/C supports. This correction does not alter the unique-index table or the sign-to-Delta rule in Sections 2–3.


## M-85 cross-triangle Euclid-factor compensation

For odd p|N in the all-odd rank-two T branch, let i be the unique nonunit t-index and C_j=m_j(m_j+n_j) the three matching-triangle Euclid factors. The global square C_1C_2C_3=W^2 gives v_p(C_i) mod 2=1_{v_p(t_i)<0} and the two other C-factor parities sum to that same bit. Thus a negative selected valuation has exactly one compensating unit triangle whose C-factor has odd p-valuation; a positive selected valuation has zero or two such unit triangles. On q_A, the M-42 channel gives 1_{p|G_+}=v_p(C_2C_3) mod 2. Full proof: CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.
