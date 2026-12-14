# The edge/body-diagonal ratio 2/3 is impossible

**Date:** 2026-12-13  
**Scope:** a fixed-ratio theorem.

## Theorem

No perfect cuboid has an edge \(a\) and space diagonal \(d\) with
\[
\frac ad=\frac23.
\]

## Proof

By the reduced ratio, there is a positive integer \(k\) such that
\[
a=2k,\qquad d=3k.
\]
Let \(f\) be the face diagonal of the face opposite the edge \(a\). By the
definition of a perfect cuboid, \(f\) is an integer, and the Pythagorean
identity for the space diagonal gives
\[
f^2=b^2+c^2=d^2-a^2
=(3k)^2-(2k)^2=5k^2.
\]
This is impossible for positive integers \(f,k\): taking the 5-adic
valuation yields
\[
2v_5(f)=1+2v_5(k),
\]
whose left side is even and right side is odd. Equivalently, the exponent
of the prime 5 in a square must be even, whereas the exponent of 5 in
\(5k^2\) is odd.

Therefore no perfect cuboid can have \(a/d=2/3\). Since \(4/6=2/3\),
the requested ratio \(4/6\) is excluded as well. \(\square\)

## Scope note

This elementary argument excludes only the fixed ratio \(2/3\). It makes
no claim about other ratios or about the unrestricted perfect-cuboid
problem.
