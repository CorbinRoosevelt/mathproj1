import random, itertools
from cuboid.gauss import *
from cuboid.local import locally_solvable, infinity_chart, _value

def brute(P, F, N):
    # search s over representatives of O / pi^N and t = 1/s over pi*O/pi^N
    pis = [P.pipow(k) for k in range(N)]
    def reps(N0):
        out=[ZERO]
        for k in range(N0):
            out=[gadd(x, gmul(pis[k], r)) for x in out for r in P.reps]
        return out
    R=reps(N)
    def cands(F0, inf):
        roots=set(r for _,rs in F0 for r in rs)|{ZERO}
        for x in R:
            if not inf or P.val(x)>=1: yield x
        for rho in roots:
            for e in range(1, 12):
                for x in R:
                    yield gadd(rho, gmul(P.pipow(e), x))
    for s in cands(F, False):
        vals=[_value(k,r,s) for k,r in F]
        if all(v!=ZERO and P.is_square(v) for v in vals): return True
    Finf=infinity_chart(F)
    for t in cands(Finf, True):
        if P.val(t) < 1: continue
        vals=[_value(k,r,t) for k,r in Finf]
        if all(v!=ZERO and P.is_square(v) for v in vals): return True
    return False

def test_squares():
    random.seed(1)
    for p in [2,3,5,7,13,11]:
        for P in primes_above(p):
            for _ in range(300):
                x=(random.randint(-50,50),random.randint(-50,50))
                if x==ZERO: continue
                assert P.is_square(gmul(x,x))
            # index of squares
            classes=set()
            for a in range(-40,41):
                for b in range(-40,41):
                    if (a,b)!=ZERO: classes.add(P.square_class((a,b)))
            assert len(classes)==(16 if p==2 else 4), (P,len(classes))

def test_vs_brute():
    random.seed(2)
    cusps=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
    gens=[(1,0),(0,1),(1,1),(2,1),(2,-1),(3,0),(3,2),(5,0),(7,0)]
    n=0
    global bad
    bad=[]
    for P,N in [(primes_above(2)[0],7),(primes_above(5)[0],3),(primes_above(5)[1],3),(primes_above(3)[0],2),(primes_above(13)[0],2)]:
        for _ in range(60):
            F=[]
            rs=cusps[:]
            random.shuffle(rs)
            k=random.randint(2,4)
            # partition some cusps into factors
            cut=sorted(random.sample(range(1,5),k-1))
            parts=[rs[i:j] for i,j in zip([0]+cut,cut+[5])]
            for part in parts:
                kap=gprod(random.choice(gens) for _ in range(random.randint(0,3)))
                F.append((kap,tuple(part)))
            a=locally_solvable(P,F)
            b=brute(P,F,N)
            if b: assert a,(P,F)
            if a and not b: print("MISMATCH",P,F); bad.append(1)
            n+=1
    print("compared",n,"mismatches",len(bad)); assert not bad

test_squares(); test_vs_brute(); print("ok")
