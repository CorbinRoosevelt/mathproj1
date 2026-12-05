# Sweep 1: cross-field similarities forced by a Fermat solution

Method: list structural features a solution `aᵖ + bᵖ = cᵖ` forces, pair each with fields
where that feature carries weight, check the pairing against the literature, and only
then investigate. A pairing counts as *unexplained* only if no source covers it **and** a
short derivation does not reduce it to known theory.

| Feature | Paired field | Literature | Own check | Verdict |
|---|---|---|---|---|
| F1: `X`, `1-X` both p-th powers | Thue–Siegel hypergeometric approximation of `(1-z)^{1/p}` | method well known; no direct FLT use found | needs a *fixed* algebraic number and small `z`; `(b/c)ᵖ ≥ 1/2` | explained (inapplicable) |
| F2: mod `p²` Witt-carry condition (case I) | Cauchy–Mirimanoff polynomials | Mirimanoff, Helou, Tzermias 2007, Filaseta, Irick, Nanninga | forced roots `x²-x+1 = 0` = ρ-fixed points: the anharmonic `S₃` symmetry | known |
| F3: case II point `p`-adically near a cusp | G-functions, André's Hasse principle, Daw–Orr `v`-adic values | no FLT link found | closeness is an artifact of `x`; in the cusp's local parameter it is only `|c|_p`, which is generic for height `≈ c` | explained (no signal) |
| F4: rational point gives a `π₁` section | section conjecture, Galois on the lower central series of the Fermat curve | Anderson; Davis–Pries–Stojanoska–Wickelgren (2016–2023) | — | known, active |
| F5: uniformity in `p` / function-field proof by derivatives | Buium p-derivations `δx = (φ(x) - xᵖ)/p` | no FLT link found | `δ(xᵖ) ≡ 0 (mod p)`, so applying `δ` to the equation gives `C_p(aᵖ,bᵖ) ≡ 0 (mod p)`: exactly the case-I Cauchy–Mirimanoff/Wieferich criteria. Stalls because `δ` sees one prime; Mason's proof needs a global derivation (the abc gap) | explained (reduces to Kummer–Mirimanoff–Wieferich) |

Mihăilescu's cyclotomic Catalan method applied to Fermat case II gives only lower bounds
(Mihăilescu–Rassias 2021, double-exponential). Known stall.

**Outcome:** no unexplained similarity survived sweep 1. Every surface analogy is either
active literature or collapses, by a few lines of computation, onto classical criteria whose
limits are known.

**Next method (not yet run):** a data-driven coincidence hunt. Compute integer invariants
attached to each `p` (e.g. the forced Selmer count `N_p`, nontrivial Cauchy–Mirimanoff roots
mod `p`, irregularity index, cusp gap sequences on each Fermat quotient). Test them against
invariants from unrelated domains with multiple-comparison control. Moonshine-type links
were found this way, by numbers rather than by analogy.
