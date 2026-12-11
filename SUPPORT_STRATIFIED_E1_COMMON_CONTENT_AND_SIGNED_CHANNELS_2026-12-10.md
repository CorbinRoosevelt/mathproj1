# Support-stratified E1 prime roles: exclusive q_A channel versus common q_B q_C content

**Date:** 2026-12-10  
**Claim:** M-48  
**Status:** hand proof in the standard primitive opposite-parity master-tuple domain. This is an exact support classification for the three diagonal atoms in the E1 Brahmagupta factorization. It complements M-47; it does not extend the signed channel theorem to q_B or q_C and does not give a global obstruction.

## 1. The three diagonal atoms occupy two different E1 layers

Use
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
with the standard primitive opposite-parity hypotheses. Put
\[
P_+=am+bn,\quad Q_+=an+bm,\quad
P_-=am-bn,\quad Q_-=an-bm,
\]
\[
R=P_+^2+Q_+^2=W_1W_2+V_1V_2,\qquad
L=P_-^2+Q_-^2=W_1W_2-V_1V_2.
\]
M-44 proves
\[
\gcd(R,L)=H=q_Bq_C,\qquad
R_0=R/H,\quad L_0=L/H,\quad \gcd(R_0,L_0)=1.
\]
M-41 proves
\[
G_+=\gcd(P_+,Q_+)=d_{+-}d_{-+},\qquad
G_-=\gcd(P_-,Q_-)=d_{++}d_{--},
\]
with \(\gcd(G_+,G_-)=1\) and \(G_+^2\mid R,\ G_-^2\mid L\).

The key support distinction is:
- \(q_A\) is outside the common content \(H\), and its torsion sign selects one of the two exclusive Gaussian square-extraction channels \(G_+\) or \(G_-\) (M-41/M-47).
- \(q_B,q_C\) are exactly the common content \(H\). Their primes divide both \(R\) and \(L\), and, as proved below, divide neither \(G_+\) nor \(G_-\).

So the three diagonal atoms do not play symmetric roles in the E1 split.

## 2. Exact master-coordinate formulas for the common atoms

The physical/master dictionary gives
\[
q_B=\gcd(F,B)=\gcd(W_2,V_1),\qquad
q_C=\gcd(E,C)=\gcd(W_1,V_2).
\]
These identities are exact, including prime-power valuations (M-44 and the master/E1 gcd split).

**Lemma 1.** If \(p\) is an odd prime dividing \(q_Bq_C\), then
\[
p\nmid G_+G_-.
\]

### Proof for \(p\mid q_B\)

Here \(p\mid W_2=m^2+n^2\) and \(p\mid V_1=2ab\). Since p is odd and \(\gcd(a,b)=1\), exactly one of a,b is divisible by p. Also \(p\nmid m n\), since \(\gcd(m,n)=1\) and \(p\mid m^2+n^2\).

If \(p\mid a\), then modulo p
\[
(P_+,Q_+,P_-,Q_-)\equiv(bn,bm,-bn,-bm),
\]
whose four entries are units. If \(p\mid b\), then
\[
(P_+,Q_+,P_-,Q_-)\equiv(am,an,am,an),
\]
again all units. Thus p divides none of \(P_+,Q_+,P_-,Q_-\), so p divides neither G_+ nor G_-.

### Proof for \(p\mid q_C\)

Here \(p\mid W_1=a^2+b^2\) and \(p\mid V_2=2mn\). The relation \(p\mid a^2+b^2\), together with \(\gcd(a,b)=1\), implies \(p\nmid ab\). Exactly one of m,n is divisible by p.

If \(p\mid m\), then
\[
(P_+,Q_+,P_-,Q_-)\equiv(bn,an,-bn,-an)\pmod p,
\]
and if \(p\mid n\), then
\[
(P_+,Q_+,P_-,Q_-)\equiv(am,bm,am,bm)\pmod p.
\]
Again all four entries are units. This proves the lemma. \(\square\)

In particular, the two q_A channels from M-41/M-42 cannot simply be recycled for q_B or q_C. The common atoms are invisible to both of those gcds.

## 3. Exact E1 valuation condition on the common-content atoms

For any prime p, write
\[
h_p=v_p(H)=\min\{v_p(R),v_p(L)\}.
\]
Since \(R_0,L_0\) are coprime, at most one of
\[
r_p=v_p(R)-h_p=v_p(R_0),\qquad
\ell_p=v_p(L)-h_p=v_p(L_0)
\]
is positive.

**Theorem M-48 (common-content residual parity).** For every odd \(p\mid q_Bq_C\), E1 is equivalent at p to
\[
\boxed{r_p\equiv \ell_p\equiv0\pmod2.}
\]
Equivalently,
\[
\boxed{v_p(R)\equiv v_p(L)\equiv v_p(q_Bq_C)\pmod2.}
\]
The prime is present in both unnormalized Brahmagupta factors, but its *excess above the exact common content* can occur in at most one normalized factor. E1 requires that excess to be even.

### Proof

M-44 gives \(R=H R_0,\ L=H L_0\), with \(\gcd(R_0,L_0)=1\). Thus
\[
v_p(R)=h_p+r_p,\qquad v_p(L)=h_p+\ell_p.
\]
E1 is equivalent to \(R_0,L_0\) both being squares. At p this is exactly the evenness of \(r_p,\ell_p\). Since \(p\mid q_Bq_C\), \(h_p=v_p(q_B)\) or \(v_p(q_C)\), and the equivalent parity statement follows. \(\square\)

This is a distinct local test from M-47. For q_A, the sign chooses a known Gaussian square-extraction side and one tests the residual exponent after subtracting \(2v_p(G_\pm)\). For q_B/q_C, neither \(G_+\) nor \(G_-\) contains p; instead p is already in the common gcd H, and one tests the two excess exponents after subtracting \(v_p(H)\).

## 4. The torsion signs on q_B and q_C: explicit, but not yet E1 selectors

M-35 gives, on the corresponding unique-nonunit strata,
\[
\rho_2(p)=\overline{E/A}\,\overline{G/C}\in\{\pm1\}
\quad(p\mid q_B),
\]
\[
\rho_3(p)=\overline{F/A}\,\overline{G/B}\in\{\pm1\}
\quad(p\mid q_C).
\]
In master coordinates these become
\[
\rho_2(p)=\overline{W_1/U_1}\,
          \overline{T/(U_1V_2)},\qquad
\rho_3(p)=\overline{W_2/U_2}\,
          \overline{T/(V_1U_2)},
\]
where \(T^2=(V_1U_2)^2+(U_1V_2)^2\), and each quotient is interpreted after its common p-adic valuation is normalized, as in M-35.

Lemma 1 shows that neither sign is the indicator of p dividing \(G_+\) or \(G_-\): both indicators are zero on q_B and q_C. The sign may still correlate with which normalized E1 factor receives excess p-adic valuation, but no such identity has been proved. In particular, it would be unjustified to claim that \(\rho_2\) or \(\rho_3\) selects \(R_0\) versus \(L_0\).

A precise candidate for the missing interface is available. Put
\[
X=W_1W_2,\qquad Y=V_1V_2,\qquad h=v_p(H).
\]
If \(v_p(X)=v_p(Y)=h\), compare the normalized leading units
\[
\lambda_p=\overline{(X/p^h)/(Y/p^h)}.
\]
Then \(\lambda_p=+1\) means \(L=X-Y\) has extra p-adic cancellation, while \(\lambda_p=-1\) means \(R=X+Y\) has extra cancellation. If \(\lambda_p\notin\{\pm1\}\), neither factor has extra p-adic cancellation at the first residual level. If \(v_p(X)\ne v_p(Y)\), both R and L have valuation h and there is no residual-side choice at p. The open arithmetic question is whether \(\lambda_p\), when it is a sign, is constrained by \(\rho_2\) or \(\rho_3\) through the coupled master-square equation. M-48 does not assume such a relation.

## 5. The current three-role classification

For odd primes in the stated domain, the diagonal support atoms now have the following exact E1 roles:

| Physical atom | E1 location | Gaussian gcd status | Signed torsion information |
|---|---|---|---|
| \(q_A\) | exactly one of \(R_0,L_0\) | exactly one of \(G_+,G_-\) contains p | \(\rho_1\) selects the side (M-41/M-47) |
| \(q_B\) | common content \(H\), then possibly one normalized residual side | p divides neither \(G_+\) nor \(G_-\) | \(\rho_2\) explicit; no side-selector theorem yet |
| \(q_C\) | common content \(H\), then possibly one normalized residual side | p divides neither \(G_+\) nor \(G_-\) | \(\rho_3\) explicit; no side-selector theorem yet |

The distinction between “common content” and “exclusive side” is exact. It comes from the factorization
\[
\gcd(R,L)=q_Bq_C
\]
and the disjoint Gaussian gcd channels, not from a heuristic symmetry argument.

This also tells us what a genuine all-six-atom theorem would have to do. It must combine:
1. M-22's physical atom support decoder;
2. M-24/M-25/M-32's unique torsion index and valuation weight;
3. M-28–M-34/M-46's sparse half-Kummer parity decoder;
4. M-35's local orientation signs;
5. M-41/M-47's q_A exclusive Gaussian-side selector;
6. M-48's q_B/q_C common-content residual parity.

The ordinary atoms \(u,v,e\) are not classified by this E1 factorization merely because they are in the same physical K4: their exact master-coordinate placement and their divisibility in R,L must be checked separately. No extrapolation is made here.

## 6. Proof boundary and next targets

- Lemma 1 is a direct modular proof from \(q_B=\gcd(W_2,V_1)\) and \(q_C=\gcd(W_1,V_2)\).
- The residual-parity theorem is an exact consequence of M-44's coprime factorization.
- The displayed \(\rho_2,\rho_3\) formulas are M-35 translated into master coordinates; they do not imply a residual-side selection.
- Peschmann's \(G_\pm\) square divisibilities are prior art. The new point is the support separation: q_A primes lie in one signed channel, while q_B/q_C primes lie in the common E1 gcd and are absent from both signed channels.
- No perfect cuboid, E1 obstruction, or universal sign selection is proved.

Next research questions:
1. Determine whether the normalized residual selector \(\lambda_p\) equals \(\rho_2\), \(\rho_3\), or a fixed product of master-parameter orientation signs on q_B/q_C.
2. Translate ordinary atoms \(u,v,e\) into the four signed \(d\)-channels and the two Brahmagupta factors; establish whether they are outside R,L, inside the common normalization, or in a distinct master-square layer.
3. Build the full prime-support incidence table across the physical K4, the four \(d\)-channels, \(G_\pm\), H, and the three Gaussian triangles of M-39/M-40.

## 7. Crosslinks

- M-35: TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md
- M-40: THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md
- M-41/M-42: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md, GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md
- M-43: CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md
- M-44: BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md
- M-47: SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md


## 8. Bounded regression audit

The companion script support_stratified_e1_common_content_audit.py checks the exact gcd identity, the modular exclusion from both G_±, and the leading-unit cancellation cases for every admissible primitive opposite-parity pair of Euclid parameters with all four parameters below 28. It passed on 23,104 admissible parameter quadruples and 6,542 common-content prime incidences. This is a finite regression check only; the proofs above are the universal arguments.


### Crosslink: all three diagonal atoms are Gaussian-split (prior repository result)

The earlier CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md already proves that every odd prime in all three q-atoms is 1 modulo 4 and that q_Aq_Bq_C divides D. M-43 independently records the q_A/q_C cases from crossed triangle gluing. The q_B proof below is included to put the entire diagonal trident into the same master-coordinate frame as M-48, not to claim a new split-prime theorem. Physically, p|q_B means p|F and p∤A C, because the six gcd atoms are pairwise coprime; from F^2=A^2+C^2 we get (A/C)^2≡-1 mod p. In master coordinates, q_B=gcd(W_2,V_1), so p|W_2=m^2+n^2 and gcd(m,n)=1, giving the same conclusion. Hence
\[
p\mid q_Aq_Bq_C,\ p\text{ odd}\quad\Longrightarrow\quad p\equiv1\pmod4.
\]
Thus the full diagonal-atom trident is supported on primes split in \(\mathbb Z[i]\), even though only q_A is assigned to one of the two particular Peschmann gcd channels G_±. Splitting in \(\mathbb Z[i]\) is therefore strictly weaker than membership in G_+G_-: q_B/q_C primes split but lie in neither channel.


## M-50 six-triangle network crosslink

M-50 shows that q_A,q_B,q_C normalize the three body-diagonal Gaussian representations of the same E1 norm, while u,v,e normalize the three face triangles. The q_B body-triangle representation is the missing companion in the earlier display. See SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.


## M-51 crosslink: residual orientation factorization

On the equal-valuation q_B/q_C strata, the residual selector is not simply the torsion sign. M-51 proves the exact decompositions \(\lambda_p=\rho_2\theta_B(K/T)\) and \(\lambda_p=\rho_3\theta_C(K/T)\), with \(\theta_B=F/B\), \(\theta_C=E/C\) interpreted after normalization. The face Gaussian square contributes the \(G/C\) and \(G/B\) face-orientation factors to the torsion characters, but the remaining body/master factor is open. See `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md`.


## Crosslink to the genus-five sum-K4

The common-content exponents on q_B and q_C are exactly the parity coordinates on the BD and ED edges, respectively:
[
v_p(H)=v_p(q_B)=min(v_p(B),v_p(D))equiv s_{BD}(p)pmod2
]
on q_B support, and
[
v_p(H)=v_p(q_C)=min(v_p(C),v_p(D))equiv s_{ED}(p)pmod2
]
on q_C support. Thus the E1 requirement that both R/H and L/H be squares synchronizes the parities of R and L with the corresponding genus-five Kummer edge. See `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md` for the defect form and full crosswalk. The Gaussian composition orientation remains a separate coordinate: q_B selects Z_B and q_C selects Z_C, but neither selects the residual R-versus-L unit.


## M-82 closure of the q_B/q_C residual-parity test

The residual-parity requirement in Section 3 is automatic. For p|q_Bq_C, (EF-BC)(EF+BC)=(AD)^2 and the exact master rescaling EF=u_0v_0X, BC=u_0v_0Y imply {v_p(R/H),v_p(L/H)}={0,2(v_p(D)-v_p(q_i))} on equal-valuation strata; on unequal strata both valuations are zero. Hence neither q_B nor q_C can be an odd-exponent E1 blocker. The side remains selected by lambda_p and is not determined by rho_2/rho_3. Full proof: QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
