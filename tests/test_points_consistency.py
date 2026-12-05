"""End-to-end consistency: every K-point we can find must be compatible with every layer."""
import pickle, sys
from math import isqrt, gcd
from cuboid.gauss import *
from cuboid.model import Y_factors
import json
R=json.load(open('results/funnel60.json'))['classes']
key=lambda k: tuple(int(x) for x in k.split(','))
sol={key(k) for k in R}
killed={key(k) for k,v in R.items() if v['layer']=='fermat'}
selmer={key(k):[(None,tuple(e['u1']),tuple(e['ui'])) for e in v.get('elements',[])] for k,v in R.items()}
mirror={key(k):[((tuple(e['u1']),tuple(e['ui'])), None if e['certificate'] is None else (None,(None,e['certificate']['fixed_loci'])))
               for e in v['elements']] for k,v in R.items() if 'elements' in v}
from fractions import Fraction as Fr

def rat_class(z):
    n2=gnorm(z); n=isqrt(n2)
    if n*n!=n2: return None
    w=gadd(z,(n,0))
    if w==ZERO: return squarefree_part(n)   # z=-n
    return squarefree_part(n*gnorm(w))
def same_class(x,y): return is_square_in_K(gmul(x,y))
# mirror tests on s=(x,y) rational coords
def on_mirror(name,x,y):
    n=x*x+y*y
    return {'Im=0':y==0,'Re=0':x==0,'|s|=1':n==1,'Re=Im':x==y,'Re=-Im':x==-y,
            '|s-1|^2=2':(x-1)**2+y*y==2,'|s+1|^2=2':(x+1)**2+y*y==2,
            '|s-i|^2=2':x*x+(y-1)**2==2,'|s+i|^2=2':x*x+(y+1)**2==2}[name]
CUSPS={(0,0),(1,0),(-1,0),(0,1),(0,-1)}
stats=dict(points=0,checked_selmer=0,checked_mirror=0,fermat_cusp=0)
B=int(sys.argv[1]) if len(sys.argv)>1 else 30
for d in range(1,B+1):
    for a in range(-B,B+1):
        for b in range(-B,B+1):
            if gcd(gcd(a,b),d)!=1 or (a,b)==(0,0): continue
            # s=(a+bi)/d ; classes of s, s^2+1, s^2-1 via integer reps
            S=(a,b); D2=d*d
            s2=gmul(S,S)
            z1=gmul(S,(d,0)); z2=gadd(s2,(D2,0)); z3=gsub(s2,(D2,0))
            if z2==ZERO or z3==ZERO: continue
            c=tuple(rat_class(z) for z in (z1,z2,z3))
            if None in c or max(c)>60: continue
            stats['points']+=1; stats.setdefault('by_class',{}).setdefault(c,0); stats['by_class'][c]+=1
            x,y=Fr(a,d),Fr(b,d)
            assert c in sol, ('not locally solvable!',c,a,b,d)
            if c in killed:
                assert (a%d==0 and b%d==0 and (a//d,b//d) in CUSPS), ('fermat-killed class has non-cusp point',c,a,b,d)
                stats['fermat_cusp']+=1; continue
            assert selmer[c], ('descent-killed class has a point',c,a,b,d)
            u1=gmul(gsub(S,(d,0)),(d,0)); ui=gmul(gsub(S,(0,d)),(d,0))
            match=[e for e in selmer[c] if same_class(u1,e[1]) and same_class(ui,e[2])]
            assert len(match)==1, ('Selmer element missing',c,a,b,d)
            stats['checked_selmer']+=1
            if c in mirror:
                for (k,cert) in mirror[c]:
                    if same_class(u1,k[0]) and same_class(ui,k[1]) and cert is not None:
                        names=cert[1][1]
                        assert any(on_mirror(nm,x,y) for nm in names), ('point off certified mirrors',c,a,b,d,cert)
                        stats['checked_mirror']+=1
print(stats)
