# The q_A signed-gcd character and the E1 blocker layer

**Date:** 2026-12-10  
**Claim:** M-38  
**Status:** exact local algebraic theorem for odd primes in q_A, plus two exact positive-integer Master-Hit examples. The examples demonstrate both signs with the same q_A 5-adic E1-gcd signature and satisfy the displayed exponent-one blocker condition. They are Euler bricks, not perfect cuboids.

## 1. The signed-gcd character

Use the standard master parameters
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2.
\]
The four pairwise-coprime signed gcd channels are
\[
d_{++}=\gcd(a+b,m+n),\quad d_{--}=\gcd(a-b,m-n),
\]
\[
d_{+-}=\gcd(a+b,m-n),\quad d_{-+}=\gcd(a-b,m+n),
\]
and the established master-tuple identity is
\[
g=\gcd(U_1,U_2)=d_{++}d_{--}d_{+-}d_{-+}.
\]

For an odd prime p dividing q_A, the trident theorem gives q_A|g. Hence p divides exactly one of the four d-channels. In the q_A orientation the signed residue character is
\[
\rho_1=\overline{\frac{W_1}{V_1}}\,
       \overline{\frac{W_2}{V_2}}\pmod p.
\]
If p divides a+b then a≡−b and W_1/V_1≡−1; if p divides a−b then W_1/V_1≡+1. The same rule applies to W_2/V_2. Therefore
\[
\boxed{
\begin{array}{c|c|c|c}
\text{channel}&W_1/V_1&W_2/V_2&\rho_1\\ \hline
d_{++}&-1&-1&+1\\
d_{--}&+1&+1&+1\\
d_{+-}&-1&+1&-1\\
d_{-+}&+1&-1&-1
\end{array}}
\]
This is an exact identity for every odd p|q_A, not a numerical pattern.

For a hypothetical perfect cuboid, the already-proved product-only gcd argument excludes p|q_A and p|d_{--}: such a prime would divide all three product-only coordinates x=E−B, y=F−C, z=D−G, contradicting gcd(x,y,z)=1. Thus the only remaining channels are d_{++}, d_{+-}, d_{-+}. Crucially, **these still realize both signs**: d_{++} gives +1, while d_{+-} and d_{-+} give −1. The perfect-cuboid gcd exclusion removes one positive-sign channel, not the negative-sign channels.

## 2. Two positive integer examples with the same E1 5-signature

The following two primitive Euler bricks give genuine positive coprime Euclid master pairs, satisfy the master-square condition, have q_A=5 and q_B=q_C=1, and have the same three E1 gcd valuations
\[
(v_5(h_A),v_5(h_B),v_5(h_C))=(2,1,1),
\qquad (h_A,h_B,h_C)=(gq_A,gq_B,gq_C).
\]
Yet their torsion residue characters are opposite.

### Example P: positive character, d_{++} channel

Master pair:
\[
(a,b,m,n)=(13,2,32,13).
\]
Euclid triples:
\[
(U_1,V_1,W_1)=(165,52,173),\qquad
(U_2,V_2,W_2)=(855,832,1193).
\]
Primitive Euler-brick data:
\[
(A,B,C)=(9405,2964,9152),
\]
\[
(E,F,G)=(9861,13123,9620).
\]
The six atoms are
\[
(u,v,e,q_A,q_B,q_C)=(11,57,52,5,1,1),
\quad g=15.
\]
The signed gcds in order \((d_{++},d_{--},d_{+-},d_{-+})\) are
\[
(15,1,1,1),
\]
so the 5-part lies in d_{++}. The E1 gcds are
\[
(h_A,h_B,h_C)=(75,15,15),
\]
and
\[
\rho_1=\overline{EF/(BC)}=+1\pmod5.
\]
The master norm is a square with root 144300. The space-diagonal norm factors exactly as
\[
f_1=3^2\,5^4\,29\,421\,593.
\]
The three exponent-one primes 29, 421, 593 are each coprime to every one of Peschmann's 29 canonical expressions.

### Example N: negative character, d_{+-} channel

Master pair:
\[
(a,b,m,n)=(72,23,94,39).
\]
Euclid triples:
\[
(U_1,V_1,W_1)=(4655,3312,5713),\qquad
(U_2,V_2,W_2)=(7315,7332,10357).
\]
Primitive Euler-brick data:
\[
(A,B,C)=(51205,36432,51324),
\]
\[
(E,F,G)=(62843,72499,62940).
\]
The six atoms are
\[
(u,v,e,q_A,q_B,q_C)=(7,11,12,5,1,1),
\quad g=665.
\]
The signed gcds are
\[
(19,1,5,7),
\]
so the 5-part lies in d_{+-}. The E1 gcds are
\[
(h_A,h_B,h_C)=(3325,665,665),
\]
again with
\[
(v_5(h_A),v_5(h_B),v_5(h_C))=(2,1,1).
\]
But now
\[
\rho_1=\overline{EF/(BC)}=-1\pmod5.
\]
The master norm is a square with root 41855100. The space-diagonal norm factors exactly as
\[
f_1=5^6\,7^2\,19^2\,41\,109\,2357.
\]
The three exponent-one primes 41, 109, 2357 are each coprime to every one of Peschmann's 29 canonical expressions.

The exact checks, including all 29 canonical values as printed in Peschmann's §2, are in `qA_signed_gcd_torsion_character_audit.py`.

## 3. What this establishes about the E1 layer

The two examples share:
- positive coprime opposite-parity Euclid pairs;
- a genuine integer master square (so they are Master-Hits);
- the unique 5-atom q_A;
- q_B=q_C=1;
- the same E1 normalization valuation signature (2,1,1);
- at least one exponent-one prime divisor of f_1 coprime to the full 29-entry canonical list.

They differ in the signed gcd channel carrying 5 and consequently in rho_1. Thus the following data, even taken together, do **not** force the torsion sign:
1. positivity and coprimality of both Euclid pairs;
2. the master-square condition;
3. q_A support and the unique-5-atom theorem;
4. the complete 5-adic signature of (h_A,h_B,h_C);
5. the four signed gcd factors and their pairwise-coprime product decomposition;
6. the existence of an exponent-one blocker outside Peschmann's 29 canonical expressions, as checked on these two examples.

The d_{--} channel is not needed for the positive-sign example: Example P places 5 in d_{++}, which is not excluded by the perfect-cuboid product-only gcd lemma. Example N places it in d_{+-}, also not excluded. Hence the known d_{--} exclusion still leaves both signs.

## 4. The precise remaining gap

Neither example is a perfect cuboid: its f_1 is nonsquare. Peschmann's universal exponent-one blocker statement is Conjecture 4.1, empirically verified on the fully factored database, not a proved theorem; the exact 29-entry canonical list and its role are nevertheless used here for the two finite checks. The paper itself explicitly leaves Conjecture 4.1 open and treats it as a working hypothesis (arXiv:2605.00573, §§2 and 4).

Therefore M-38 does not show that either sign occurs on a perfect cuboid, and it does not disprove a stronger implication that might use the *absence* of blockers (equivalently f_1 square). What it does show is that the signed-gcd allocation, q_A valuation pattern, and observed blocker property do not themselves select a sign. Any further sign obstruction must use additional global information specific to the simultaneous condition f_1=□, not merely the gcd decomposition or the existence of a blocker prime.

## 5. Sources and crosslinks

- Peschmann, arXiv:2605.00573, §2 (the 29 canonical expressions), §4 (Conjecture 4.1 and empirical verification), and §4.5 (the E1 primitive-pair decomposition).
- Repository: `CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md` (q_A|g, signed-channel support and d_{--} exclusion).
- Repository: `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md` (the (2,1,1) q_A normalization signature).
- Repository: `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md` (Q_5-local involution; no claim of rational lifting).
- Audit: `qA_signed_gcd_torsion_character_audit.py`.


## M-39 E1-square refinement

The remaining possible discriminator is now expressed as a nested Gaussian-square condition: f1−M=(U1U2)^2, so simultaneous square conditions force (T,U1U2,S) to be a Pythagorean triple, and both normalized master/E1 Gaussian integers must be squares up to units. This condition is independent of the signed q_A character formula and has not yet been combined with the signed-channel allocation. See `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`.


## M-40 triangle-gluing interpretation

The E1 gcd (g_0) is (gq_C), while the master gcd is (ge) and the difference-triangle gcd is (gq_A). Thus the nested Gaussian-square equations are the three primitive cuboid triangles with physical gcd atoms (e,q_C,q_A). The exact shared-side parameter equations are in `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`; they have not yet yielded a contradiction.


## M-41 Gaussian gcd / signed-channel crosslink (2026-12-10)

The two Gaussian gcds in Peschmann's §4.5 are exactly the complementary pairings of the four signed master-gcd channels:
\[
\gcd(am+bn,an+bm)=d_{+-}d_{-+},\qquad
\gcd(am-bn,an-bm)=d_{++}d_{--}.
\]
For p|q_A, this means the M-38 torsion residue is +1 exactly on the second Gaussian gcd channel and −1 on the first. In the perfect-cuboid setting d_{--} is excluded, but d_{++} and d_{+-}/d_{-+} still realize opposite signs. Since Peschmann's Remark 4.20 says the square of either Gaussian gcd divides f1, every q_A prime has v_p(f1)>=2 and cannot be an exponent-one blocker; it also divides canonical entries U1,U2, so it cannot be an outside-parameter blocker. This does not exclude exponent 3 or higher. Exact proof and bounded audit: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and gaussian_gcd_signed_channel_audit.py (M-41).
