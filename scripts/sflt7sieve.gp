\\ Local sieve for the descent of Strong Fermat at p = 7:
\\   x + y*z = mu * (1-z)^d * gamma^7   in Z[zeta_7]   (class number 1),
\\ mu = zeta^a * e1^b * e2^c, (a,b,c) in (Z/7)^3, d in {0,1}.
\\ For each prime q != 7 and every (x,y) mod q (not both 0) compute the 7th-power residue
\\ symbols of x + y z at all primes Q | q.  Pairs where some Q | x + y z are skipped and the
\\ prime is then treated as giving no constraint (conservative).  A twist survives q if its
\\ symbol vector equals that of some admissible pair.
K = bnfinit(polcyclo(7,z),1);
U = K.fu;
tu = K.tu[2];
\\ symbol vector; entry 0 marks a prime Q dividing a (its symbol is then unconstrained,
\\ since a genuine solution has v_Q(x+yz) = 0 mod 7 but an unknown unit part)
symvec(q, a) = {my(P = idealprimedec(K, q), v = vector(#P)); for(i=1,#P, my(pr=P[i], mp = nfmodprinit(K, pr), r = nfmodpr(K, a, mp)); v[i] = if(r == 0, 0, r^((q^pr.f-1)/7))); v}
compat(w, v) = for(i=1,#v, if(w[i] != 0 && w[i] != v[i], return(0))); 1
twist(t) = Mod(lift(tu^t[1] * U[1]^t[2] * U[2]^t[3] * (1-z)^t[4]), polcyclo(7,z));
alive = List(); for(a=0,6, for(b=0,6, for(c=0,6, for(d=0,1, listput(alive,[a,b,c,d])))));
{
forprime(q = 2, 200, if(q == 7, next);
  my(img = Map(), nw = List(), v, ok, ks);
  for(x=0,q-1, for(y=0,q-1, if(x==0 && y==0, next);
      mapput(img, symvec(q, Mod(x + y*z, polcyclo(7,z))), 1)));
  ks = Mat(img)[,1];
  for(i=1,#alive, v = symvec(q, twist(alive[i])); ok = 0;
      for(j=1,#ks, if(compat(ks[j], v), ok = 1; break)); if(ok, listput(nw, alive[i])));
  alive = nw; print("q=",q," survivors=",#alive));
}
print(Vec(alive));
print("trivial points: (1,0) -> ", [symvec(29, Mod(1,polcyclo(7,z)))], "  (1+z) is a unit; (1-z) has d=1");
