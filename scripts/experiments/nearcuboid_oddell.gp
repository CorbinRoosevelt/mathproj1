\ Odd-ell trace congruence rates of near-cuboid pairs vs control (docs/15 addendum). Run from repo root.
read("scripts/experiments/nearcuboid_depth.gp");
oddtest(A, B, C2, pmax) = {
  my(D = A^2 + B^2 + C2, L = [3,5,7], hit = vector(3), n = 0, eq = 0);
  forprime(p = 5, pmax, if (p % 4 != 1 || (A*B*C2*D) % p == 0, next);
    if (!issquare(Mod(D, p)) || !issquare(Mod(C2, p)), next);
    my(r = sqrt(Mod(-1, p)), d = sqrt(Mod(D, p)), c = sqrt(Mod(C2, p)), den = B^2 + C2);
    if (Mod(den,p) == 0, next);
    my(l = (A + d)/den, s = l*(B + c*r), t = l*(B - c*r));
    if (s == 0 || t == 0 || s^4 == 1 || t^4 == 1, next);
    my(a = ap(s, p), b = ap(t, p)); if (a == oo || b == oo, next); n++; eq += (a == b);
    for (j = 1, 3, hit[j] += ((a - b) % L[j] == 0 || (a + b) % L[j] == 0)));
  [n, eq, vector(3, j, round(1000.*hit[j]/n)/1000.)];
}
ctrl(pmax, s0, t0) = { my(L = [3,5,7], hit = vector(3), n = 0);
  forprime(p = 5, pmax, if (p % 4 != 1, next); my(r = sqrt(Mod(-1, p)), s = subst(s0, x, r), t = subst(t0, x, r));
    if (s == 0 || t == 0 || s^4 == 1 || t^4 == 1, next); my(a = ap(s, p), b = ap(t, p)); if (a == oo || b == oo, next); n++;
    for (j = 1, 3, hit[j] += ((a - b) % L[j] == 0 || (a + b) % L[j] == 0)));
  [n, vector(3, j, round(1000.*hit[j]/n)/1000.)]; }
print("Colman ", oddtest(63, 60, -3344, 20000));
print("brick44 ", oddtest(44, 117, 240^2, 20000));
print("brick85 ", oddtest(85, 132, 720^2, 20000));
print("ctrl ", ctrl(20000, 2+3*x, 5+x));
\q
