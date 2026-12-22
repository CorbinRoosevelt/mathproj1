# Finite constructional correspondence: executable seed

**Status:** prototype and exact finite checks; not a general solution to mathematical analogy or open-ended discovery.

## Question tested

When does substitution between mathematical objects preserve their participation in a construction, rather than merely preserve notation or exploit a permissive context?

This prototype makes one narrow case executable: finite algebras with a shared operation signature. A candidate map is tested against every operation and every input tuple. A term-context is separately evaluated on every assignment in a finite carrier. Failed preservation returns explicit witness equations.

## Formal core

For finite algebras A and B with the same signature and a map h:A→B, operation preservation requires, for each n-ary operation f and tuple a:

\[
h(f_A(a_1,\\ldots,a_n))=f_B(h(a_1),\\ldots,h(a_n)).
\]

For a term-context t(x₁,…,xₖ), this entails:

\[
h(t_A(a_1,\\ldots,a_k))=t_B(h(a_1),\\ldots,h(a_k)).
\]

The code checks these equations exhaustively for finite instances. This is a certificate relative to the supplied finite tables; it does not prove those tables model an intended real-world structure.

## Implemented

- Validated finite carriers and nullary, unary, and binary operation tables.
- Typed term syntax and evaluation.
- Exhaustive homomorphism verification with counterexample witnesses.
- Exhaustive context-transfer verification over all assignments.
- Exhaustive enumeration of homomorphisms for small finite structures.
- Cyclic groups represented by addition, inverse, and zero.

## Exact seed results

Tests use Z/4Z and Z/2Z.

1. Identity on Z/4Z preserves all operations and all tested term contexts.
2. Reduction modulo 2 from Z/4Z to Z/2Z is a homomorphism; context transfer holds for every assignment.
3. A deliberately irregular map Z/4Z→Z/4Z fails, and the verifier returns concrete failed operation equations.
4. Exhaustive enumeration finds exactly four endomorphisms of Z/4Z (multiplication by 0, 1, 2, or 3).
5. Different signatures are rejected rather than coerced.

For Z/4Z, the verifier checks 21 operation equations per candidate: 16 addition inputs, 4 inverse inputs, and one nullary zero operation.

## Limitations and next falsification layer

Homomorphism is established mathematics, not a new notion; it is sometimes too weak for interestingness. Maps to a one-element algebra can preserve broad signatures. Finite exhaustive verification also does not establish a universal theorem about an infinite structure.

The next layer must add degenerate-target and constant-map controls, held-out transfer consequences, comparisons with isomorphisms/embeddings/quotients and weaker relations, search-cost accounting, and generation of candidate structures and maps rather than verification alone.

## Reproduction

Run: python -m unittest research.tests.test_constructional_correspondence

No third-party dependencies are required.
