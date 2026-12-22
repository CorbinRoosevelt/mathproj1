# Cyclic correspondence generation and degeneracy audit

**Status:** executable finite experiment; exact within the enumerated family. This is a test harness for the research programme, not a general theory of interesting mathematical connections.

## Why this layer exists

A homomorphism certificate establishes operation preservation, but does not by itself establish that the correspondence is informative, selective, explanatory, or surprising. In particular, maps into a one-element algebra are constant and preserve every operation in the signature. A verifier that reports only "valid" would therefore reward a vacuous case.

The audit now reports structural properties alongside validity:

- image size;
- injectivity, surjectivity, and bijectivity;
- constancy;
- singleton-target status;
- number of operation equations checked;
- explicit warning labels for information-collapsing maps.

These labels do not declare a map mathematically worthless. Quotients and constant maps can be exactly the right mathematical objects. They prevent a narrow preservation result from being overinterpreted.

## Generation rather than verification alone

The generator enumerates all homomorphisms between cyclic groups C_m and C_n for 1 ≤ m,n ≤ N, using the finite algebra verifier for each candidate. For this family, the independently known exact count is:

\[
|\operatorname{Hom}(C_m,C_n)|=\gcd(m,n).
\]

The implementation checks its enumeration against this count for every pair. The formula is an oracle for completeness of this bounded family, not a quality score and not evidence that the generator can discover arbitrary mathematical structures.

## Reproducible checks

Run:

\`\`\`bash
python -m unittest research.tests.test_constructional_correspondence
python -m unittest research.tests.test_constructional_correspondence_audit
\`\`\`

The tests include:
1. A map C_4 → C_1 that is a valid homomorphism but is explicitly flagged as singleton-target, constant, and non-injective.
2. The quotient C_4 → C_2, which is surjective and non-injective.
3. Exhaustive small-family enumeration for orders through six, checked against gcd(m,n).
4. A summary count check and invalid-bound rejection.

## Interpretation

The experiment separates three questions:

1. **Validity:** does the map preserve the specified operations?
2. **Information retained:** which distinctions survive (image, kernel/fibres, injectivity, surjectivity)?
3. **Research value:** does the correspondence enable nontrivial transfer, explain a pattern, compress independent facts, or generate new consequences?

Only the first two are measured here. The third requires task- and context-relative evaluation, and cannot be inferred from map cardinalities.

## Limits and next tests

- Cyclic groups form a highly structured, narrow family.
- The gcd formula is specific to this family and signature.
- Exhaustive finite verification is exact for supplied tables, not a theorem about an intended infinite object.
- A high image size is not automatically interesting; an injective map may preserve little beyond a chosen signature.
- A low image size is not automatically uninteresting; quotient maps can reveal meaningful invariants.

Next: add a typed context grammar and compare operation preservation with held-out consequence transfer; introduce structure mutations (change an operation table or signature), then test whether the generator can recover maps and distinguish genuine relations from accidental finite coincidences.
