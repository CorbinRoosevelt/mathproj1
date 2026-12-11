# 18. Survey of the surviving region: unconditional finiteness and height methods

Dec 6, 2026, ~5:30 PM MST. This was required by the stall trigger (docs/17, R1).
Ledger row 10.
- Prediction (70%): every method needs π₁, 1-forms, or a boundary with a fixed set S of bad primes.
- **Outcome:** confirmed, and sharpened. Every method fails at **one and the same point**, stated at
  the end.

| Method | What it needs | What X has | Verdict |
|---|---|---|---|
| Faltings / Vojta / Faltings product theorem (subvarieties of abelian varieties) | X embedded in an abelian variety | q = 0: no Albanese | F5 |
| Chabauty–Coleman; Chabauty–Kim (non-abelian) | 1-forms; a nontrivial (unipotent) π₁ | q = 0, π₁ = 1 | F5 |
| Mumford gap; uniform Mordell (Dimitrov–Gao–Habegger, Kühne) | a curve of genus ≥ 2; bounds grow with the rank | only fibers of fibrations, infinitely many, ranks unbounded | F3 |
| Corvaja–Zannier / Subspace theorem | *integral* points, boundary with ≥ 4 components, fixed S | rational points; cuboids meet the boundary at unbounded primes | F3 (LS12) |
| **Lawrence–Venkatesh** (p-adic period maps; Lawrence–Sawin; Baldi–Klingler–Ullmo) | S-integral points (S fixed); a family over the base with big monodromy | X proper, so X(Q) = X(Z[1/S₀]) and S is fixed. **But π₁(X) = 1**, so every family over all of X is isotrivial. A family must live on an open U = X − ∂, and cuboid points hit ∂ at unbounded primes. | F5 + F3; see the analysis below |
| Determinant method (Bombieri–Pila, Heath-Brown, Salberger) | nothing: it is uniform and unconditional | gives N(X, H) ≪ H^{θ+ε} with θ > 0 | **new mode F7**: counting bounds never reach 0 |
| Bogomolov / Miyaoka–Yau (c₁² > c₂) | geometric (bounded families of curves) | only constrains curves, not points | F6-like |
| Bombieri–Lang / Vojta | — | conjectural | not unconditional |

## The analysis that unifies them (orbifold Lawrence–Venkatesh)
- A period-map or Galois-finiteness argument (Lawrence–Venkatesh, or Faltings' finiteness of Galois
  representations) needs the fiber representations ρ_P to be **unramified outside a fixed S**.
- Since π₁(X) = 1, every local system on X has trivial topological monodromy. **This alone does not imply that every period or classifying map is constant.** To rule out a non-isotrivial family over all of X, one needs an additional rigidity theorem appropriate to that family (for example, a bounded-period-domain or curvature argument). For the natural Legendre and Kummer families considered here, the relevant non-isotrivial families are defined on an open U = X − ∂, and their local monodromy around ∂ must be tracked.
  - Infinite local monodromy: ρ_P ramifies at every p where P meets ∂.
  - Finite local monodromy of order m: ρ_P is unramified at p iff the intersection multiplicity
    v_p(P · ∂) ≡ 0 (mod m).
- For the natural families (the Legendre curves E_s and the Kummer covers √s, √(s² ± 1)), m = 2, and
  the multiplicities are v_p(s) and v_p(s² ± 1).
- **The primes where they are odd are exactly the support of the twist class c** (docs/08).
- Thus the direct fixed-S implementation for these natural families has bad primes contained in S₀ ∪ supp(c). A uniform application of the standard fixed-S finiteness theorems therefore requires a bound on supp(c). This diagnoses these implementations; it is not a theorem that every possible period-map or Galois method must require SC. With supp(c) bounded there are finitely many twists D_c, each of genus 5 and hence with finitely many rational points by Faltings; the problem becomes a finite union of finite sets.

**Central statement.** *Correction (Dec 7): SC is **equivalent** to the finiteness of perfect cuboids: SC ⇒ finite (above), and finite ⇒ SC trivially. It is a reformulation, not a reduction. The real content of this section is the mechanism: order-2 boundary monodromy makes the period and Galois methods see the twist class.*
> **(SC) Shafarevich-type bound for cuboids.** There is a finite set S₀ such that every cuboid's twist
> class c is supported in S₀.

- SC implies finiteness. To turn that into an effective decision procedure, one additionally needs an explicit bound/set S₀ and effective algorithms for the rational points on the finitely many twists D_c. SC as a bare existence statement does not itself provide those algorithms.
- The unconditional methods surveyed here give routes to finiteness *given* SC, but this survey does not prove that no other method can establish SC. The facts π₁(X) = 1 and q = 0 explain why several familiar tools lack their usual inputs; they are not an impossibility theorem for all future methods.
- B1 ("the twist class is unbounded") is therefore not one barrier among eight. **It is the only
  barrier.** The others (F1, F4, F5) explain why particular tools cannot supply SC.

## What a proof of SC would have to look like (filter applied)
- **F1.** SC is false over quadratic fields: near-cuboids give unbounded supports. So a proof of SC must
  use Q's arithmetic size.
- **F3.** It must be uniform. It is a bound on *which primes* can occur, the same shape as Shafarevich's
  conjecture, which Faltings proved using heights (Faltings height + isogeny estimates).
- **Analogy that passes F1 and F3, not yet F5.** Faltings proved Shafarevich from *height bounds for
  abelian varieties with good reduction outside S*. SC would need the reverse: show that a cuboid's
  abelian surface A = Res E_s (fixed level-8 structure, primitive) **cannot** have arbitrarily many bad
  primes. That would be a lower bound on the Faltings height in terms of the bad primes, balanced by an
  upper bound coming from the cuboid structure.
  - The upper-bound side is plausible: h(A) ≪ log H(s), and the cuboid makes H(s) a function of the
    edges.
  - The lower-bound side has the form h_F(A) ≥ c · Σ_{p ∈ supp c} log p, which is a Szpiro-type
    inequality.
  - **Szpiro is open, and equivalent to abc-type statements.** So this route needs abc, which fails F7
    (conditional). The natural route to SC is therefore conditional on abc/Szpiro.
- **Next check (ledger row 11).** Does abc (or Szpiro for abelian surfaces) actually imply SC, and hence
  decidability? If so, the problem is "decidable under abc". A literature check is needed first.
  This is a uniform statement and a real candidate result.

## Outcome of the abc check (ledger row 11, Dec 7)
- abc does **not** give SC. It bounds |c₁c₂c₃| from **below** (≫ H^{2−ε}), which random points
  satisfy (≈ H⁶).
- SC needs an *upper* bound on supp(c), and the cuboid condition is that c is *rational*. Both are
  invisible to radical sizes.
- Elkies' abc ⇒ effective Mordell does not help either: it gives height bounds per curve D_c that grow
  with c (F3).
- **Refined target.** A route to SC must see the *Galois* nature of c, i.e. that a non-rational class
  is excluded. That is exactly what the descent and Kummer machinery does locally (B1). So the open core
  is: a *global* reason why rational Kummer classes with non-mirror points must have bounded support.
