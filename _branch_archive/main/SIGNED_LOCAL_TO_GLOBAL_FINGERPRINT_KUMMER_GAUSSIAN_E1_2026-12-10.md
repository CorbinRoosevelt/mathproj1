# Signed local-to-global fingerprint: Kummer recovery, Gaussian orientation, and E1 square sides

**Date:** 2026-12-10  
**Claim:** M-47  
**Status:** exact synthesis of M-22, M-28–M-35, M-39–M-46, with a new prime-by-prime consequence of the M-41/M-42/M-44 channel identities. The complete interface is proved for odd q_A-primes in the all-odd rank-two Kummer-T branch. The E1 residual-parity condition is exact; it is not an obstruction by itself.

## 1. The consolidation question

Several repository results describe different features of the same prime:

- M-22 reconstructs the six physical gcd-atom parity coordinates from six independent observations.
- M-24/M-25 select the unique nonunit torsion index from the physical support.
- M-32 determines the absolute torsion valuation.
- M-28–M-31 encode the parity of six second-K4 sums in four elliptic quotient Kummer maps.
- M-35 expresses the remaining sign of the torsion valuation as a product of two normalized orientation characters.
- M-41/M-42 identify that sign, on q_A, with one of Peschmann's two Gaussian gcd channels.
- M-44 identifies those Gaussian channels with the two coprime factors of the E1 norm.

These are not all the same map: M-22 is a physical-atom decoder; M-46 is a sparse-image decoder for the second-K4 sum parities; the Gaussian sign is an additional coordinate, not recoverable from the Kummer parity data. The consolidation is a *layered fingerprint* with exact interfaces between these different coordinate systems.

## 2. The q_A prime fingerprint

Assume the standard primitive opposite-parity master-tuple domain and the all-odd rank-two Kummer-T branch. Let p be an odd prime dividing q_A=(A,D). Write
\[
\alpha=v_p(A),\quad \delta=v_p(D),\quad \mu=v_p(E)=v_p(B),\quad \nu=v_p(F)=v_p(C).
\]
The earlier support and torsion theorems give:

1. **Physical support and torsion index (M-25):** p lies in the q_A atom and the unique nonunit is t_1.
2. **Torsion weight (M-32):**
   \[
   |v_p(t_1)|=\alpha+\delta.
   \]
3. **Second-K4 parity (M-28/M-34):** in edge order (BE,BG,BD,EG,ED,GD),
   \[
   s_p=(0,0,0,0,0,\epsilon),\qquad
   \epsilon=\min(\alpha,\delta)\bmod2.
   \]
   The four-quotient Kummer observations are K(s_p). By M-46, they recover s_p uniquely among the seven admissible states. If epsilon=0 the Kummer output is zero; if epsilon=1 it is the unique GD one-edge state.
4. **Signed orientation (M-35):**
   \[
   \rho_1(p)=\overline{E/B}\,\overline{F/C}\in\{+1,-1\},
   \quad
   v_p(t_1)=
   \begin{cases}
   +(\alpha+\delta),&\rho_1=+1,\\
   -(\alpha+\delta),&\rho_1=-1.
   \end{cases}
   \]
5. **Gaussian channel (M-41/M-42):**
   \[
   \rho_1=+1\iff p\mid G_-,
   \qquad
   \rho_1=-1\iff p\mid G_+,
   \]
   where
   \[
   G_+=\gcd(am+bn,an+bm),\quad
   G_-=\gcd(am-bn,an-bm)
   \]
   with a,b,m,n now denoting the master-tuple parameters (not the local valuations above). In sign-bit notation, \(\sigma_1=1_{\{p\mid G_+\}}\), so \(\sigma_1=0\) for positive torsion sign and 1 for negative torsion sign.

This is the combined local fingerprint:
\[
\boxed{(q_A,\ t_1,\ \alpha+\delta,\ K(s_p),\ \sigma_1).}
\]
The Kummer coordinate and signed Gaussian coordinate are genuinely complementary: M-36/M-37 give local branches with identical physical valuations and Kummer parity observations but opposite \(\sigma_1\).

## 3. New exact consequence: the sign selects the E1 square side

Use M-44:
\[
f_1=RL,\quad
R=(am+bn)^2+(an+bm)^2,\quad
L=(am-bn)^2+(an-bm)^2,
\]
and
\[
H=\gcd(R,L)=q_Bq_C,\qquad R_0=R/H,\quad L_0=L/H.
\]
Then \(\gcd(R_0,L_0)=1\), and E1 is equivalent to both R_0 and L_0 being squares.

The physical atoms q_A,q_B,q_C are pairwise coprime, so p|q_A implies p∤H. M-41 gives G_+ and G_- coprime, and Peschmann's square-extraction divisibilities give
\[
G_+^2\mid R,\qquad G_-^2\mid L.
\]
Combining with M-42:
- If \(\rho_1=-1\), then p|G_+; hence p|R_0 and p∤L_0.
- If \(\rho_1=+1\), then p|G_-; hence p|L_0 and p∤R_0.

The nondivisibility of the opposite factor follows from \(\gcd(R_0,L_0)=1\). Therefore the sign does more than label a Gaussian gcd: it uniquely chooses the one normalized E1 factor in which p occurs.

This also explains why q_A is currently the distinguished atom in this interface. The two other diagonal atoms q_B and q_C are exactly the common content H=q_Bq_C removed from R and L. A prime on either of those atoms is, by definition, in the shared gcd layer before the coprime square split; it cannot be assigned to exactly one of R_0,L_0 by the same argument. Any extension of the torsion-sign/Gaussian map to q_B or q_C must therefore first describe how its contribution is distributed inside H and how the two unnormalized factors R,L retain that common prime-power content. It would be incorrect simply to copy the q_A side-selection statement to q_B or q_C.


Define the nonnegative residual exponents
\[
\kappa_p^- = v_p(R)-2v_p(G_+)\quad(\rho_1=-1),
\]
\[
\kappa_p^+ = v_p(L)-2v_p(G_-)\quad(\rho_1=+1).
\]
They are nonnegative because of Peschmann's square-extraction divisibilities. Since p∤H, these are also the residual exponents after the common factor H is removed.

**M-47 (signed E1-side and residual-parity theorem).** For every odd p|q_A in the stated branch:
\[
\begin{array}{c|c|c|c}
\rho_1 & \text{Gaussian channel} & \text{normalized E1 side containing }p & \text{E1 requirement}\\
\hline
-1 & G_+ & R_0 & \kappa_p^-\equiv0\pmod2\\
+1 & G_- & L_0 & \kappa_p^+\equiv0\pmod2
\end{array}
\]
In particular, the signed torsion character determines the side, while E1 imposes even parity on the *unexplained residual exponent* after the known Gaussian square has been removed.

### Proof

If \(\rho_1=-1\), M-42 gives p|G_+, hence p|R; because p∤H, p|R_0. Coprimality of R_0,L_0 then gives p∤L_0. Write
\[
v_p(R_0)=2v_p(G_+)+\kappa_p^-.
\]
E1 requires R_0 to be a square, so its p-adic valuation is even; the first term on the right is even, hence \(\kappa_p^-\) is even. The \(\rho_1=+1\) case is identical with L_0 and G_-. Conversely, even residual parity is exactly the local p-adic square condition on the selected factor at this p. This proves the theorem. \(\square\)

The condition is local and necessary (and locally sufficient at this p); it is not sufficient for E1 globally, since every prime in both R_0 and L_0 must have even valuation.

### The two M-38 Master-Hits as controls

The two positive-integer Master-Hits from M-38 test both sign branches at p=5. In both examples H=q_Bq_C=1.

| Master-Hit | rho_1(5) | Selected channel | Selected factor | v_5(selected factor) | 2v_5(G_selected) | residual kappa_5 |
|---|---:|---|---|---:|---:|---:|
| (13,2,32,13) | +1 | G_-=15 | L | 4 | 2 | 2 |
| (72,23,94,39) | -1 | G_+=35 | R | 6 | 2 | 4 |

Both residual exponents are even, as the local E1 test requires. Neither Master-Hit satisfies E1: the other prime factors of the two normalized factors prevent both from being squares. Thus these controls confirm the side-allocation formula without suggesting that the q_A-prime condition alone decides E1.

## 4. Why this is a real consolidation, not one giant matrix

| Layer | Object | What it reconstructs or records | Information it does not contain |
|---|---|---|---|
| Physical decoder | six gcd atoms; M-22 | six physical atom parity coordinates | full prime valuations and signs |
| Sparse Kummer decoder | six sum edges; M-46 | admissible six-bit sum parity, including common-twist recovery | torsion sign and valuation magnitude |
| Weighted torsion layer | t_i; M-24/M-25/M-32 | unique index and absolute valuation | sign |
| Oriented Gaussian layer | rho_i/G_±; M-35/M-41/M-42 | q_A torsion sign | residual E1 exponent parity |
| E1 square layer | R_0,L_0; M-44/M-47 | two independent global square tests and the q_A side allocation | whether all residual exponents are even |

Thus the deeper unifying principle is not that every theorem is a corollary of one binary matrix. It is that the repository has identified a sequence of *lossy projections* and the exact extra coordinate needed at each stage. The rank-five Kummer map loses the common twist; M-28's sparse arithmetic image repairs that loss. The parity Kummer data then loses orientation; the Gaussian character restores it on q_A. The Gaussian square divisibility removes a known even contribution; E1 asks for the remaining exponent parity.

M-22 and M-46 should not be conflated: they decode different six-dimensional objects. Nor should the q_A Gaussian identification be generalized to q_B,q_C,u,v,e without a proof of corresponding channel maps.

## 5. What remains open

1. **Extend the signed Gaussian interface beyond q_A.** M-35 gives orientation products for t_1,t_2,t_3, but M-41/M-42 identify the Gaussian gcd channel only for q_A. Derive or rule out analogous exact channel descriptions for q_B and q_C, and determine what replaces them for u,v,e.
2. **Compute the residual exponent from master coordinates.** The new obstruction target is not p|G_± (already known), but the parity of v_p(R/G_+^2) or v_p(L/G_-^2) on the selected q_A channel. Search for a relation with the shared Gaussian-prime factors omitted by the two gcds.
3. **Couple the two coprime square conditions.** M-39/M-40/M-45 give nested Gaussian squares and three-triangle side gluing; M-44 gives R_0=X^2 and L_0=Y^2. The unresolved global problem is their simultaneous compatibility in the same positive primitive Euclid parameters.
4. **Keep zero-Kummer states.** When min(a,d) is even, M-46 returns zero and does not identify q_A. The signed Gaussian bit still exists; the two channels show that the oriented coordinate can distinguish cases that the parity map cannot.
5. **Literature boundary.** Peschmann's G_± square divisibility and master tuple framework are prior art. M-47 is the repository-specific composition with q_A torsion orientation, the exact R/L gcd H=q_Bq_C, and the residual exponent-parity formulation. No absolute novelty claim is made.

No perfect cuboid, global E1 obstruction, or universal sign selection is proved.

## 6. Crosslinks

- M-22: MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md
- M-28–M-34: GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md and UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md
- M-35: TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md
- M-39/M-40: NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md and THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md
- M-41/M-42: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md
- M-44/M-45: BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md and E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md
- M-46: LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md


## M-48 support-stratification crosslink

The q_A-exclusive channel must be distinguished from q_B/q_C common content: M-48 proves every odd q_B/q_C prime divides neither G_+ nor G_- and instead lies in H=gcd(R,L)=q_Bq_C. E1 tests the residual exponents after removing H on both normalized sides; rho_2 and rho_3 are explicit but not yet shown to select a residual side. See SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md.


## M-49 extension: all primes in g, not just q_A

M-49 proves that the M-35 rho_1/G_± correspondence extends from q_A to every odd prime p|g=gcd(U_1,U_2), because each such prime lies in exactly one signed d-channel and the same normalized ratio rho_1=(W_1/V_1)(W_2/V_2) gives the channel sign. Since g is coprime to H=q_Bq_C, the same E1 exclusive-side and residual-parity conclusion applies to all g-primes. In physical support these include q_A and the g-internal parts of u and v, plus singleton-A support. See FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.
