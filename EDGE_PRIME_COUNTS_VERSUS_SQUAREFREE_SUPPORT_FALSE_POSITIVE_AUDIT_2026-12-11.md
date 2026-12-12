# Edge prime counts versus the squarefree support invariant: a false-positive crosswalk

**Date:** 2026-12-11  
**Type:** cross-era theorem audit; no new M-number.  
**Status:** exact hand-proved logical separation of two existing invariants. The apparent implication is false at the level of the repository's prime-valuation rules; no global cuboid counterexample is asserted.

## 1. Question found by scanning early and late theorem families

The early theorem sequence contains two statements that can look stronger together than they are:

- **M-11:** every edge of a hypothetical perfect cuboid has at least three distinct prime factors; every edge has at least two odd prime factors; the odd edge has at least three odd prime factors. This is an external Lean theorem reported in the repository, with its attribution and scope recorded in the original source.
- **M-18:** for an odd prime in a physical two-coordinate gcd atom, the prime divides
  (N=\operatorname{sf}(ABCD/2)) exactly when the two endpoint valuations have different parity. A prime supported on just one of (A,B,C,D) enters (N) exactly when its lone valuation is odd.
- **M-25:** in the all-odd rank-two Kummer-(T) branch, the odd part of (N) is supported on the edges and partitions as (N_1N_2N_3), with (N_1\mid A,N_2\mid B,N_3\mid C).
- **M-173:** the later six-leg/eighteen-triangle quotient has squareclass ([NP]), and its odd-prime valuation parity on an atom is the parity of the *larger* endpoint valuation.

This suggested the question:

> **Does the early lower bound on the number of distinct prime factors of each edge force a corresponding lower bound on the number of prime factors of (N), or on the later M-173 quotient?**

## 2. Answer: no; equal-parity atom primes are invisible to (N)

Let (p) be an odd prime in an ordinary physical atom
\(\lambda=\gcd(X,Y)\), with
\[
r=v_p(X)>0,\qquad s=v_p(Y)>0.
\]
By M-18,
\[
p\mid N\quad\Longleftrightarrow\quad r\not\equiv s\pmod 2.
\]
Consequently, if (r\equiv s\pmod2), then (p) is still a prime divisor of **both** edges (X,Y), so it contributes to the M-11 distinct-prime counts, but it contributes nothing to (N).

This is not a marginal case: it includes both (r=s) and unequal valuations of the same parity. The simplest valuation profile is (r=s=1). Such a prime is present in the two edge factorizations and the shared gcd atom, but its contribution to (v_p(XY)) is (2), so it disappears from the squarefree part. M-18 is exactly the rule that makes this distinction.

For a singleton-supported prime, the same separation occurs when its lone endpoint valuation is even: it counts as an edge prime but is absent from (N).

M-25's edge-support statement does not repair the gap. It says where primes of (N) may occur; it does not say that every prime divisor of an edge occurs in (N), nor does it give a lower bound for any (N_i). M-173 records the parity of the larger endpoint valuation, not merely the M-18 mismatch bit. Thus an equal-odd atom prime can still appear in the M-173 quotient through the P-factor, even though it is absent from N. But an equal-even atom prime is absent from both N and the M-173 quotient.

Thus:
\[
\boxed{\text{M-11 prime counts do not imply a lower bound for }\omega(N)
\text{ or for the prime support of the M-173 quotient.}}
\]
Here \(\omega\) denotes the number of distinct prime divisors. This is a non-implication between the recorded invariants, not a claim that a perfect cuboid realizing any prescribed valuation pattern exists.

## 3. Why the pattern initially looked plausible

M-11 gives a strong global lower bound on edge prime support. M-18 and M-25 then reorganize odd primes into physical gcd atoms and edge-indexed (N_i)-support. M-173 later reads a valuation leader from a quotient. Because all three layers use the same physical endpoints, it is tempting to treat them as three descriptions of one prime set.

They are not. There are at least three distinct prime populations:

1. all primes dividing an edge (M-11);
2. primes in gcd atoms with endpoint valuation parity mismatch, together with odd singleton valuations (M-18's (N));
3. primes with a nonzero valuation parity in a particular derived quotient (M-173's leader readout).

A prime can belong to the first population and not the second. Therefore it cannot be expected to appear in the third through the (N)-factor.

## 4. Literature check

The inspected literature supports the edge-prime lower-bound side, not the proposed transfer to (N):

- The repository's M-11 source reports the Lean result that every edge has at least three distinct prime factors, removing side conditions from the earlier two-prime exclusion. The Lean project's public summary identifies the result and its attribution: <https://github.com/yachi/lean-playground>.
- Korec, *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582, proves in Theorem 5.1 that the body diagonal is neither a prime power nor a product of two primes. This is a body-diagonal result, not an edge-to-(N) support theorem: <https://dml.cz/handle/10338.dmlcz/132903>.
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), gives mandatory divisibility constraints for edge/diagonal lengths and notes the known edge divisibility results; it does not identify all edge prime divisors with the squarefree support of (ABCD/2): <https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf>.

Targeted searches found no theorem in these sources transferring a lower bound on the number of edge prime divisors to \(\omega(N)\), or to the M-173 quotient. This is a targeted negative literature finding, not an exhaustive priority claim.

## 5. Repository conclusion

**Classification: false-positive bridge.** The shared physical support language is real, but the proposed implication fails because squarefree support forgets equal-parity endpoint valuations. The correct future question is not whether M-11 forces many primes into (N), but whether additional cuboid equations constrain how many of the M-11 edge primes can lie in equal-parity atoms.

No new theorem number is assigned. No actual perfect cuboid or counterexample is constructed. No E1 conclusion or nonexistence result follows.

**Dependencies:** M-11, M-18, M-25, M-173.  
**Evidence:** exact hand argument from the stated valuation criterion; targeted literature inspection/search; no computation or Lean verification claimed.
