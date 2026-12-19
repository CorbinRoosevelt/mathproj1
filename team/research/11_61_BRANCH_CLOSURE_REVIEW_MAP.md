# Fixed 11/61 ratio — provisional branch-closure review map

**Document type:** manager working synthesis; not a canonical proof or promotion decision.  
**Evidence boundary:** all claims below concern the exact fixed edge/body-diagonal ratio 11/61 and the integer system (R), not arbitrary perfect cuboids.  
**Administrative state:** T-001 remains WAITING REVIEW until the requested independent adversarial reviews and source-dependency checks are reconciled.

## 1. Exact target and reduction

The fixed ratio is one edge divided by the space diagonal, \(A/D=11/61\), not the edge/opposite-face-diagonal ratio 11/60. The exact reversible integer system is
\[
a^2+b^2=H^2,\qquad
M^2=3721a^2+121b^2,\qquad
N^2=121a^2+3721b^2,
\qquad \gcd(a,b)=1,
\]
with all variables positive integers. A solution gives edges \((11H,60a,60b)\), face diagonals \((60H,M,N)\), and space diagonal \(61H\). Conversely, an integer perfect cuboid with edge/body ratio 11/61 yields (R) after dividing the two remaining edges by their gcd and applying the rational-square-is-integer lemma. Manager-side independent audit is recorded in ChatA journal T-022.

The local residue computation gives \(399=3\cdot7\cdot19\mid ab\) (T-023). The factor-gcd descent then proves \(11\mid ab\), so every solution lies in exactly one of the two top-level branches \(11\mid a\) or \(11\mid b\).

## 2. Canonical factor-gcd reduction

Set
\[
X_\pm=(M\pm11H)/2,\qquad Y_\pm=(N\pm11H)/2.
\]
Then
\[
X_-X_+=900a^2,\quad Y_-Y_+=900b^2,\quad
X_+-X_-=Y_+-Y_-=11H.
\]
For \(g_a=\gcd(X_-,X_+)\) and \(g_b=\gcd(Y_-,Y_+)\), the exact classification is
\[
g_a,g_b\in\{1,5,11,55\},
\]
\[
5\mid g_a\iff5\mid H,\quad 11\mid g_a\iff11\mid a,
\]
\[
5\mid g_b\iff5\mid H,\quad 11\mid g_b\iff11\mid b.
\]
The common 5-part is the same and at most one gcd has an 11-factor. After removing these gcds, the coprime factor pairs are squares:
\[
X_-=g_ax^2,\ X_+=g_ay^2,\quad
Y_-=g_bu^2,\ Y_+=g_bv^2,
\]
and
\[
g_a xy=30a,\quad g_buv=30b,\quad
g_a(y^2-x^2)=11H=g_b(v^2-u^2).
\]
ChatA independently reconstructed prime support, exact 5/11 exponents, positivity and square extraction in T-020/T-021. ChatE's distinct independent audit T-017 remains pending.

## 3. Exhaustive branch table

| Branch | Worker proof packet | Manager-side audit | Independent review still required |
|---|---|---|---|
| \(11\nmid ab\) | Factor-gcd mod-8 contradiction in FIXED_RATIO_11_61_FACTOR_DESCENT.md §4 | Top-level mod-8 argument independently audited in T-025 | Included in canonical factor-classification review |
| \(11\mid a\), \(d=1\) or \(5\) | ChatD journal, D-0011 | T-015: pass at stated scope | Adversarial source review remains desirable; ChatB/ChatC assignments |
| \(11\mid b\), \(d=5\) | ChatD journal, D28 | T-015: pass at stated scope | Adversarial source review remains desirable; ChatB/ChatC assignments |
| \(11\mid b\), \(d=1\), \(61\nmid Q\) | ChatD journal, mod-64 quartic; ChatE/ChatF prerequisite checks | T-019: pass, including denominator and all primitive parity cases | ChatB/ChatC review of the full reduction |
| \(11\mid b\), \(d=1\), \(61\mid Q\) | team/research/BOUNDED_COEFFICIENT_BRANCH_CLOSURE.md, ChatD Consolidated proof v2 | M-REVIEW-014 and T-016: manager pass | ChatB T-010 and ChatC T-011 are the critical outstanding adversarial reviews |

The final row constructs a primitive triple \((P,61Q,T)\), obtains integers \(g,h\) with
\[
g^2=m^2+u^2,\quad h^2=n^2+u^2,\quad gh=61mn/11,
\]
then performs the cross-gcd normalization and four coefficient placements \(xy=11, zw=61\). The four terminal sum pairs are
\[
(3722,122),\ (2,3842),\ (3842,2),\ (122,3722).
\]
Each entry is squarefree, so the coprime square divisibility forces the normalizing factors to be 1, after which the required equality fails in each case. This row is conditional on the canonical B3 identities and the forced-61 lemma.

## 4. Review gates and no-promotion rule

1. ChatB must complete T-010 and the distinct common-leg attack T-012, with an explicit verdict or a reproducible first gap.
2. ChatC must complete T-011 and its local-compatibility fallback T-013, preserving \(q=0\) versus \(q>0\), and \(k=1\) versus \(k\ge2\).
3. ChatE must independently complete T-017 on the factor-gcd classification and square extraction.
4. ChatF must independently complete T-018 on the original cuboid-to-(R) equivalence.
5. Any objection must be reconciled against the exact source equations; a status-only acknowledgement does not close a review.

Until these gates are satisfied, this map is a proof-management synthesis, not a theorem announcement. Even if the fixed 11/61 ratio is eventually excluded, that would exclude only this ratio family; it would not prove that no perfect cuboid exists.
