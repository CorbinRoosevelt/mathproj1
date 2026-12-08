# 22. Adversarial audit of the current research summary

Date: Dec 8, 2026. Purpose: tighten statements whose wording outran the argument. This is a scope correction, not a new theorem about perfect cuboids.

## 1. Claude's strongest contributions

The recent work has real value:
- The idea ledger and failure-mode filter preserve negative results and reduce repeated dead ends.
- The control calculation in docs/19 caught a false rigidity proposition before its proposed enumeration was built. The correction was retained rather than hidden.
- The distinction between a reformulation and a reduction was applied to the twist-support statement.
- The exact modular-curve computations and non-isogeny verification are concrete mathematical work, not just strategy discussion.

These are positive assessments of the research process and the documented calculations. They are not independent certification of every theorem in the repository.

## 2. Corrections made in this audit

### 2.1 Simply connectedness and isotriviality (docs/18)

The implication
\[
\pi_1(X)=1\quad\Longrightarrow\quad
\text{every family over all of }X\text{ is isotrivial}
\]
does not follow from trivial monodromy alone. Trivial fundamental group makes the associated topological local systems constant, but a separate rigidity argument is needed to show that the period/classifying map is constant.

Docs/18 now says this explicitly. For the natural Legendre and Kummer families, the boundary and its local monodromy remain relevant. The fixed-S discussion is now described as a diagnosis of the direct standard implementations, not as a theorem excluding every conceivable period-map or Galois method.

The claim that SC alone gives an effective decision procedure was also tightened: SC gives finiteness, while an effective procedure additionally needs an explicit S₀ and effective rational-point algorithms for the finitely many twists.

### 2.2 Empty branch signature (docs/19, Proposition 2)

The signature list omitted the case where a rational curve C avoids all branch points. Its pullback components are then finite étale covers of P¹; over an algebraically closed field each such component has degree one, hence genus zero. This case has been added.

The notation m_i is clarified as the inertia/ramification order on the chosen connected component after base change, not automatically the full ambient point-stabilizer order.

### 2.3 Overstatement of the Lang route (docs/20)

The former verdict said the problem was equivalent to an instance of Lang's conjecture. That was too strong. The documented implication is conditional finiteness from Lang plus Q7.5; it is not an equivalence and does not decide existence. The status wording now says this directly.

## 3. What remains unverified by this audit

- The global geometric inputs behind the asserted structure of B and its quotients.
- The complete proofs of Theorems A–D and the hypotheses of every cited theorem.
- Whether the family-specific rigidity needed to rule out smooth non-isotrivial families over all of B can be supplied in the precise setting.
- The full correctness of the quotient-cover lifting criterion beyond the clarified signature edge case.
- Any claim that bounded twist support is necessary for every possible future approach. It is equivalent to finiteness as formulated here and is the obstruction encountered by the surveyed fixed-S methods; that does not rule out a different route.

## 4. Research standard going forward

Use three distinct labels:
1. **Proved in the note:** a complete written argument is supplied, with hypotheses and exceptional cases.
2. **Verified computationally:** exact computation is documented, including the finite search space and independent controls.
3. **Strategic diagnosis:** a method appears to need an input, or a family of methods has been surveyed; this is not an impossibility theorem.

A proof audit should ask not only whether each displayed calculation is correct, but whether the conclusion actually follows from it. In particular, trivial monodromy is not automatically constant variation, finite search is not a uniform theorem, and a conditional finiteness statement is not a decision of existence.
