# Round 5: why Mihăilescu's Catalan proof does not transfer to FLT

Source: Bilu, "Catalan's conjecture (after Mihăilescu)", Sém. Bourbaki 909 (2002/03),
Astérisque 294, read from Numdam. Supporting expositions: Bilu, JTNB 17 (2005) 69–85, and
arXiv:math/0502350. None of these discuss the transfer to FLT explicitly; the analysis below
is mine.

## Structure of the Catalan proof (x^p − y^q = 1, p > q ≥ 7)
1. **Step 1 (Theorem 6.3.2).** For every Θ ∈ (1+ι)(N)^⊥ I₁I₃ ⊂ F_q[G], (x − ζ)^Θ is a
   q-th power. The ingredients:
   - Cassels' relations;
   - Thaine's theorem, which needs q ∤ [K⁺:ℚ];
   - q-primary cyclotomic units C_q, which uses q unramified in K;
   - the double-Wieferich condition q² | x.
2. **Step 2* (Theorem 6.3.3, a Runge argument).** For even Θ with w(Θ) ≤ q(p−1)/2, if
   (x − ζ)^Θ is a q-th power then q | Θ.
   - It expands x^m(1 − ζ/x)^{Θ/q} as Mihăilescu's power series and truncates to P(x).
   - It then shows that β = q^{E(m)}·(…) − P(x) has every conjugate of size < 1, so β = 0.
   - **This needs |x| > A, with A ≈ q^{m·q/(q−1)}·2.05^m and m ≤ (p−1)/2.** It is
     supplied by Cassels/Hyyrö: |x| ≥ q^{p−1}.
3. **Step 3 (Theorem 6.3.4).** C_q ≠ C when p > q. If all cyclotomic units were
   q-primary, f(T) = ((1+T)^q − 1 − T^q)/q would have p−1 distinct roots mod a prime above
   q, while deg f = q−1.

## FLT analogue (q = p, element z − yζ with (z − yζ) = 𝔞^p, first case)
| Step | Needs | FLT status |
|---|---|---|
| Group ring F_q[G] semisimple | q ∤ p−1 | OK: q = p does not divide p−1 |
| Thaine for the q-part of Cl(K⁺) | q ∤ [K⁺:ℚ] = (p−1)/2 | **OK** |
| Roots of unity are q-th powers | μ_q ⊄ K | Fails (μ_p ⊂ K), but **even Θ kill ζ**, so harmless |
| q-primary units; Prop. 7.5 | q unramified; q² \| x | **Fails.** p is totally ramified; "p-primary" is Kummer's lemma territory, and the q² \| x analogue is a Wieferich criterion |
| Step 3: C_q ≠ C | p−1 distinct roots of f mod a prime above q, deg f = q−1 < p−1 | **Fails.** With q = p, deg f = p−1 (equality), and ζ^σ ≡ 1 mod (1−ζ) for all σ. C_p ≠ C is equivalent to Bernoulli/irregularity data (barrier 5a) |
| Step 2*: Runge | element = (large)·(1 − ζt) with \|t\| < 1/A ≈ (2.05p)^{−p/2}·p^{−p/2} | **Fails in general.** FLT supplies only u − vζ with {u, v} ⊂ {x, y, z}, so t = ratio of solution coordinates |

**The archimedean point (test v of the brief).** The Runge step is exactly where Catalan
uses its single archimedean place: ζ/x is tiny.
- In FLT, t = y/z ∈ (2^{−1/p}, 1) is never small.
- Any other choice is small only for *extremely unbalanced* solutions with
  x/y < (c·p)^{−p/2}.
- Abel's relations allow such solutions (x/y ≥ (p/y)^{1/p}), but nothing forces them.
- Even then, steps 1 and 3 fail at p for the ramification reasons above.

## Verdict
Catalan works because it is **tame** (q ≠ p: unramified, and Step 3 counts roots) and
**archimedean-small** (|x| ≥ q^{p−1}). FLT is wild, and balanced solutions give no small
parameter. Every failing step reduces to barrier 5a (wild ramification gives Kummer/Bernoulli
data) or lacks a small parameter.

The (p,p,q) "Strong Fermat–Catalan" variant restores tameness but not smallness. That is
consistent with Mihăilescu's 2025 attempt avoiding Runge and relying on Lemma 5 instead,
which has the gap reviewed in fermat-desert-review.md. **Closed.**
