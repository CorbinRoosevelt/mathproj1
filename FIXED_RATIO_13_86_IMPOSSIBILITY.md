# Fixed ratio 13/86 is impossible

**Status: complete elementary proof.** This is distinct from the exceptional ratio 13/85.

Assume a perfect cuboid has a chosen edge-to-space-diagonal ratio
\[
\frac{a}{d}=\frac{13}{86}.
\]
Since \(13\) and \(86\) are coprime, there is a positive integer \(k\) with
\[
a=13k,\qquad d=86k.
\]
Let \(f\) be the face diagonal on the face opposite the edge \(a\). The cuboid identity gives
\[
f^2=d^2-a^2=(86^2-13^2)k^2=7227k^2
=3^2\cdot11\cdot73\,k^2.
\]
Taking the 11-adic valuation,
\[
2v_{11}(f)=v_{11}(f^2)=1+2v_{11}(k),
\]
which is odd on the right and even on the left. This is impossible.

Therefore no perfect cuboid can have a chosen edge-to-space-diagonal ratio of \(13/86\). The contradiction uses only the integrality of the opposite-face diagonal; no assumptions about the other two face diagonals are needed.

## Exact arithmetic audit

Run:

```sh
python3 scripts/fixed_ratio_13_86_audit.py
```

The script checks the factorization \(86^2-13^2=3^2\cdot11\cdot73\), verifies the odd 11-adic valuation for arbitrary integer scale exponents symbolically, and checks a finite range of scales as a regression test. The proof itself is the valuation identity above, not the finite test.
