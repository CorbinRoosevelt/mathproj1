\\ 2-adic trace depth of near-cuboid conjugate pairs (docs/15).
\\ Edges (A,B,C) with D = A^2+B^2+C^2 (C^2 may be negative: pass C2 = C^2).
\\ s = l(B + C i), s' = l(B - C i), l = (A + sqrt D)/(B^2+C^2); F = Q(i, sqrt D, C).
\\ At primes p = 1 mod 4 where every needed root exists, map to F_p and compare a_p(E_s), a_p(E_s').
\\ Prediction (Frobenius = I + 4N): a compatible 8-congruence forces a = a' mod 32; 16-congruence forces mod 64.
lam(s) = -(s^2-1)^2/(4*s^2);
ap(s, p) = my(l = lam(s)); if (l == 0 || l == 1, return(oo)); ellap(ellinit([0, -(1+l), 0, l, 0], p));
v2c(x) = if (x == 0, 99, valuation(x, 2));
depth(A, B, C2, pmax) =
{
  my(D = A^2 + B^2 + C2, n = 0, m = 99, hist = vector(8), mm = 99);
  forprime(p = 5, pmax,
    if (p % 4 != 1 || (A*B*C2*D) % p == 0, next);
    if (!issquare(Mod(D, p)) || !issquare(Mod(C2, p)), next);
    my(r = sqrt(Mod(-1, p)), d = sqrt(Mod(D, p)), c = sqrt(Mod(C2, p)));
    for (sd = 0, 1,
      my(dd = if (sd, -d, d), den = B^2 + C2);
      if (Mod(den, p) == 0, next);
      my(l = (A + dd)/den, s = l*(B + c*r), t = l*(B - c*r));
      if (s == 0 || t == 0 || s^4 == 1 || t^4 == 1, next);
      my(a = ap(s, p), b = ap(t, p)); if (a == oo || b == oo, next);
      my(k = v2c(a - b), k2 = max(k, v2c(a + b)));
      n++; m = min(m, k); mm = min(mm, k2); hist[min(k, 7) + 1]++));
  [n, m, mm, hist];
}
\\ control: random s,t in Q(i) (both full 4-torsion, unrelated)
control(pmax, s0, t0) =
{
  my(m = 99, n = 0);
  forprime(p = 5, pmax, if (p % 4 != 1, next); my(r = sqrt(Mod(-1, p)));
    my(s = subst(s0, x, r), t = subst(t0, x, r));
    if (s == 0 || t == 0 || s^4 == 1 || t^4 == 1, next);
    my(a = ap(s, p), b = ap(t, p)); if (a == oo || b == oo, next);
    n++; m = min(m, v2c(a - b)));
  [n, m];
}
