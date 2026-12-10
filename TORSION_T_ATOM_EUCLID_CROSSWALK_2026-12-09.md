# Prime allocation, six physical gcd atoms, and the six Euclid factors

**Date:** 2026-12-09  
**Scope:** crosswalk of the all-odd torsion-`T` prime-allocation theorem, the physical six-atom decomposition, and the three-triangle Euclid-factor square identity. This is an exact synthesis of existing results, not a new global obstruction.

## 1. Three coordinate systems for the same prime

For a hypothetical primitive perfect cuboid, let (A) be the odd edge, (B,C) the even edges, (E,F,G) the face diagonals, and (D) the space diagonal. Set
[
N=operatorname{sf}(ABCD/2),qquad
t_1=rac{AD}{EF+BC},quad
t_2=rac{BD}{EG+AC},quad
t_3=rac{CD}{FG+AB}.
]
The three (t_i) are positive rationals below 1 and satisfy
[
Neta_i^2=t_i(1-t_i^2),qquad
t_1t_2+t_1t_3+t_2t_3=1,qquad
[t_1t_2t_3]=[N].
]

In the all-three-odd rank-two Kummer-(T) branch, the additional conditions are
[
q/Ninmathbb Q^{	imes2},quad
A_T:=prod_i(1+t_i)inmathbb Q^{	imes2},quad
B_T:=prod_i(1-t_i)inmathbb Q^{	imes2}.
]
(The symbol (A_T) is deliberately distinguished from the physical edge (A).)

The existing full-(N) allocation theorem proves that, for every prime (pmid N), exactly one of
[
v_p(t_1), v_p(t_2), v_p(t_3)
]
is nonzero, and that nonzero valuation is odd. The same exact-one allocation is recorded for the two-odd Kummer-(T) pattern in `RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md`. It is **not** a theorem for every Kummer target or for rank three.

This gives a prime-index map
[
iota:{p:pmid N}longrightarrow{1,2,3},
]
defined by the unique nonunit (t_{iota(p)}). The map is a bookkeeping invariant of these T-target branches; it is not yet identified with a physical gcd-atom label.

## 2. The sign of the valuation selects one of six pair factors

Write each reduced fraction as
[
t_i=rac{a_i}{b_i},qquad 0<a_i<b_i,qquad gcd(a_i,b_i)=1.
]
For ({i,j,k}={1,2,3}), define
[
Delta_i^-:=b_jb_k-a_ja_k,qquad
Delta_i^+:=b_jb_k+a_ja_k.
]
These are not cuboid diagonals; the superscripts denote the sign in the pair product.

Fix (pmid N), and let (i=iota(p)). The other two (t_j,t_k) are (p)-adic units. Their individual curve equations imply
[
v_p(1-t_j^2)>0,qquad v_p(1-t_k^2)>0.
]
If (p) is odd, (t_j,t_kequivpm1pmod p).

- If (v_p(t_i)>0), compatibility gives (t_jt_kequiv1pmod p), so (a_ja_kequiv b_jb_kpmod p), and (pmidDelta_i^-).
- If (v_p(t_i)<0), compatibility gives (t_j+t_kequiv0pmod p), so (t_jt_kequiv-1pmod p), and (pmidDelta_i^+).

At (p=2), all four numerator/denominator entries for the two unit coordinates are odd, so both (Delta_i^-) and (Delta_i^+) are even; the sign-sensitive conclusion is only needed for odd primes.

Consequently the full-(N) divisibility already proved in `TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md`,
[
Nmidprod_{i=1}^3Delta_i^-Delta_i^+,
]
has a sharper *labelled witness*: every odd prime (pmid N) divides the factor (Delta_{iota(p)}^-) or (Delta_{iota(p)}^+), with the sign determined by the sign of the unique nonzero valuation. This does not assert that no other (Delta)-factor is divisible by (p).

This is useful because it refines a six-factor product divisibility to a prime-by-prime map
[
plongmapsto (iota(p),operatorname{sgn}v_p(t_{iota(p)})).
]
It still does not bound the size of any (Delta_i^pm).

## 3. Pullback to the six physical gcd atoms

The physical support atoms are
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,G),quad q_B=gcd(B,F),quad q_C=gcd(C,E).
]
They are pairwise coprime. Their support incidence is
[
egin{array}{c|c}
	ext{atom}&	ext{physical lengths it divides}\hline
u&A,C\
v&A,B\
e&B,C\
q_A&A,D\
q_B&B,D\
q_C&C,D
end{array}
]
where the divisibility of (D) by a (q)-atom follows from the Pythagorean identities.

For an odd prime (p), put
[
alpha=v_p(A),quadeta=v_p(B),quad
gamma=v_p(C),quaddelta=v_p(D).
]
Then
[
pmid NquadLongleftrightarrowquad
alpha+eta+gamma+deltaequiv1pmod2.
]
The atom labels record minima of selected pairs of these valuations (or the corresponding face-diagonal gcds); they do not record the parity of the residual excesses. For example, if (pmid u), then
[
v_p(u)=min(alpha,gamma),qquad
alpha+gamma=2v_p(u)+|alpha-gamma|.
]
Thus, on this support stratum, (pmid N) is equivalent to (|alpha-gamma|) being odd, provided (p) does not divide the other two physical edges (B,D). The pairwise-coprime atom theorem excludes (pmid B) when (pmid u), and the cuboid equations exclude (pmid D) in that case. The analogous statement holds for (v) (using (A,B)) and (e) (using (B,C)).

For (q_A,q_B,q_C), the same principle applies to the two physical lengths in their incidence row: the prime contributes an even baseline (2min) plus a residual valuation difference. The exact relation to the other two physical lengths must be retained when computing (v_p(ABCD)); do not infer a parity rule from the atom exponent alone.

A useful immediate filter is
[
3
mid q_Aq_Bq_C,
]
because every prime in a (q)-atom is (1mod4). Therefore if (3mid N), the physical prime 3 is either in one of (u,v,e) or in none of the six atoms. The local T-branch theorem then assigns it to exactly one (t_i), and the 3-adic asymmetry note further says that the two unit coordinates have unequal positive odd valuations of (1-t_j^2), one exactly the absolute value of the nonzero (v_3(t_i)). This gives a concrete local test for any proposed map from ({u,v,e}) to the half-angle index (iota(3)).

### The still-open incidence problem

There are six physical atoms and six signed half-angle pair factors (Delta_i^pm). The equal cardinalities are suggestive but do not prove a bijection. The missing theorem is an explicit prime-by-prime rule connecting:
1. the atom containing (p), or the fact that (p) is in no atom;
2. the parity of the residual physical length valuations;
3. the unique half-angle index (iota(p));
4. the sign (operatorname{sgn}v_p(t_{iota(p)})), hence the selected (Delta_i^pm).

This should be attacked by substituting the exact half-angle formulas into the six atom strata and doing (p)-adic expansions. A table inferred from numerical examples is not enough.

## 4. Exact bridge to the six Euclid factors

For each derived triangle, divide by its leg gcd (K_i) and choose primitive Euclid parameters ((m_i,n_i)), with
[
m_i>n_i>0,quad gcd(m_i,n_i)=1,quad m_i+n_i	ext{ odd}.
]
Exactly one of the three numerator legs (AD/K_A,BD/K_B,CD/K_C) is even, by the strict 2-adic gap in the physical edges.

For a triangle whose numerator leg is odd,
[
t_i=rac{m_i-n_i}{m_i+n_i}.
]
For the unique triangle whose numerator leg is even,
[
t_k=rac{n_k}{m_k}.
]
These two cases are important: treating all three (t_i) as ((m_i-n_i)/(m_i+n_i)) would lose the single factor of 2 in the product square class.

After relabelling so the even-numerator triangle is (k=3), the reduced fractions are
[
(a_1,b_1)=(m_1-n_1,m_1+n_1),quad
(a_2,b_2)=(m_2-n_2,m_2+n_2),quad
(a_3,b_3)=(n_3,m_3).
]
The all-odd T denominator theorem gives the exact integer-square identity
[
oxed{
(m_1^2-n_1^2)(m_2^2-n_2^2)m_3n_3=Nell^2
}
]
for some (ellinmathbb Z_{>0}). This is simply
(H a_1a_2a_3=Nell^2) with (H=b_1b_2b_3), now expressed in primitive triangle parameters.

Independently, the physical diagonal-sum identity M-15 gives
[
oxed{prod_{i=1}^3m_i(m_i+n_i)=w^2}
]
for an integer (w=ABCmathcal Z/(2K_0)), where (mathcal Z) is the rational hyperbola coordinate and the divisibility (2K_0mid ABCmathcal Z) is already proved in the M-15 note.

Multiplying the two squareclass identities and removing square factors yields the complementary-factor relation
[
oxed{
[N]=
[m_1(m_1-n_1),m_2(m_2-n_2),n_3(m_3+n_3)].
}
]
The formula is invariant under permuting the three triangles, provided (k) denotes the unique even-numerator triangle and (i,j) the other two.

This is a new coordinate-level way to combine the (N)-allocation identity with the residual all-odd T square condition. It is not an additional obstruction: it is algebraically equivalent to those two existing squareclass/integer-square identities. Its value is that it puts (N) on three complementary Euclid factors, which can now be compared with the cross-triangle parity law
[
v_p(m_1(m_1+n_1))+v_p(m_2(m_2+n_2))
+v_p(m_3(m_3+n_3))equiv0pmod2.
]

### New question: can the complementary factors be atom-labelled?

For odd (pmid N), the unique nonunit (t_i) forces (p) into exactly one of the two coprime factors representing its numerator or denominator:
- (m_i-n_i) or (m_i+n_i), if the numerator leg is odd;
- (n_i) or (m_i), if the numerator leg is even.

The square identity (prod m_i(m_i+n_i)=w^2) forces any odd valuation in one of its six factors to be matched in another triangle. The question is whether the physical atom and the sign allocation determine where that compensating valuation must occur. No cross-triangle gcd theorem of this strength is currently proved.

## 5. Connection to the 5-adic E1 trident

At (p=5), the physical six-atom theorem says exactly one atom contains 5 for every primitive Euler brick. The E1 normalization gcds (h_A=gq_A,h_B=gq_B,h_C=gq_C) therefore have only the four support patterns
[
000,quad010,quad001,quad111.
]
Plick's modulo-125 theorem further says that the 5-adic valuation budget across the seven physical lengths totals at least four, with one length divisible by 25 and a second 25-divisible length or two additional 5-divisible lengths among the remaining six.

The torsion-T allocation theorem gives a different coordinate description if (5mid N): exactly one (t_i) has odd nonzero 5-adic valuation, selecting one (Delta_i^pm). The new joint question is whether the unique physical 5-atom, its E1 signature, and Plick's exponent budget determine the selected half-angle index and sign. Since all three statements are exact but presently expressed in different coordinates, this is a finite, sharply formulated bridge problem.

## 6. The 3-adic refinement as a model case

If (3mid N) in the all-odd T branch, write (e=v_3(t_i)
e0) for the unique nonzero valuation. The other two coordinates are units and
[
{v_3(1-t_j^2),v_3(1-t_k^2)}={|e|,f},qquad f>|e|,quad f	ext{ odd}.
]
For a unit (t=a/b), this is
[
v_3((b-a)(b+a))=v_3(1-t^2).
]
Thus exactly one of the two unit coordinates has 3-adic distance to (+1) or (-1) of the same order as the exceptional coordinate's valuation; the other is strictly closer to one of these signs. The sign pattern is same-sign for (e>0) and opposite-sign for (e<0).

This is a model for what a full atom-to-half-angle incidence theorem might look like: not just “the prime is in one coordinate,” but a valuation equality and strict inequality among the other two coordinates.

## 7. Research questions and priority

1. Prove the full six-atom to six-(Delta_i^pm) local incidence table for odd primes, including primes in no gcd atom.
2. Derive exact (p)-adic expansions for (t_1,t_2,t_3) in each atom stratum (u,v,e,q_A,q_B,q_C); distinguish the prime's residual valuation from the atom's gcd exponent.
3. Combine the atom-labelled (Delta)-factor with the complementary Euclid-factor identity to force a cross-triangle gcd or valuation constraint.
4. Specialize first to (p=3) and (p=5), where independent local theorems already supply extra asymmetry or exponent budget.
5. Determine whether the all-odd T exact-one allocation and two-odd T exact-one allocation can be packaged as one theorem on the rank-two Kummer target and odd-index set. Do not extend it to O-target or rank-three configurations without proof.
6. Use the full denominator identities (H a_1a_2a_3=Nell^2), (Nmidprod_iDelta_i^-Delta_i^+), and (prod_i m_i(m_i+n_i)=w^2) to seek a height or radical inequality. The current bounds (H^2>3sqrt3N) and (N<H^4) are lower bounds on denominator height, not contradictions.

## 8. Status and source crosswalk

Existing inputs:
- `M-06/M-09/M-12`: six physical gcd atoms, E1 cross-gcd trident, and derived-triangle gcd product.
- `M-13`: ([t_1t_2t_3]=[N]).
- `M-15`: all-odd T diagonal-sum and six-Euclid-factor square identity.
- `K-02`: two-odd T exact-one allocation.
- `TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md`: all-odd T exact-one allocation and full denominator identities.
- `TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md`: strict 3-adic asymmetry.
- `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md`: four E1 normalization support patterns and Plick crosswalk.

The new exact complementary-factor identity is recorded as M-17. The atom-to-(Delta) incidence table remains open. The perfect-cuboid problem remains open.
