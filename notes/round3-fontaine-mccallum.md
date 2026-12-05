# Round 3: discriminant bounds (Fontaine–Schoof) and Chabauty (McCallum)

## A. Fontaine–Schoof / Odlyzko: closed (barrier, uniform in p)
Any Galois object that a Fermat solution of exponent p produces, and that is unramified at the
primes dividing xyz, comes from **p**-torsion. Torsion for a small ℓ is ramified at every
prime of bad reduction, so it cannot be used.

The determinant of such a representation is the mod-p cyclotomic character (Weil pairing), so
its field K contains ℚ(ζ_p). Two bounds then collide:
- rd(K) ≥ rd(ℚ(ζ_p)) = p^{(p−2)/(p−1)}, which grows with p. Fontaine's upper bound,
  rd < p^{1+1/(p−1)}, is of the same size.
- Odlyzko's lower bounds stay bounded: about 22.4 unconditionally, 44.8 under GRH.

So discriminant-bound nonexistence (Tate, Serre, Fontaine, Brueggeman, Schoof) can only work
for p below a small constant. No extra structure (RM, ordinarity) removes ℚ(ζ_p) ⊂ K.
**Closed.**

## B. McCallum, "On the method of Coleman and Chabauty", Math. Ann. 299 (1994) 565–596
I read it via GDZ OCR (PPN235181684_0299).

**Setting.** A = Jac(F_{a,b,c}), the curve y^p = (−1)^c x^a (1−x)^b, which has CM by ℤ[ζ];
π = 1 − ζ.

**Theorem 1.** Suppose there are classes d_n ∈ H¹(K, A)[π^n] such that
- (H1) d_n is locally trivial away from p, and
- (H2) at p, d_n pairs nontrivially with A(K_p)/πA(K_p).

Then #F(ℚ) ≤ p: at most one point in each second-case residue class and at most two in each
first-case class. In particular, the second case of FLT holds.

**What regularity is used for.**
- **d_1 exists for every p.** It is the image of ζ ∈ K*/K*^p under A[π] ≅ μ_p. It is a
  unit, so (H1) holds. (H2) is Lemma 10: the Hilbert symbol (ζ, 1+p) is nontrivial.
  Nothing about class groups enters.
- **Regularity enters only once.** Either one lifts d_1 to d_n via H²(U, A[π]) = 0 (needs
  Pic(O_K)/p = 0), or, by Remark 1, one shows that A(ℚ) is **saturated** in A(ℚ_p). In the
  second version, a point P ∈ A(ℚ) \ pA(ℚ) with P ∈ pA(ℚ_p) would give an *unramified*
  degree-p extension K(π^{−(m+1)}P)/K. Here m < p−1 is the exact π-divisibility of P in
  A(K).

**Consequence (my reading).** McCallum's method proves the second case of FLT_p for any p
for which no such unramified extension exists.
- The extension is cut out by a ℚ-rational CM point, so Gal(K/ℚ) acts on it through one
  eigencharacter ω^{j(a,b,c,m)}.
- Hence the obstruction lies in the eigenspace e_{ω^j} Cl(K)[p]. By Herbrand–Ribet its
  minus part is nonzero only if p | B_{p−j}; the plus part is Vandiver territory.
- Since m is unknown (0 ≤ m ≤ p−2), every eigenspace of one parity can occur. Choosing
  (a, b, c) does not obviously help.

**Limits.**
- For first-case classes the method only gives ≤ 2 points per class, which is barrier 2.
- The second-case obstruction is exactly cyclotomic class-group data, which is barrier 5a.
- Partial routes closed. One concrete open question is kept: does j(a,b,c,m) avoid an
  eigenspace for parity reasons? See loop-plan.
