import re,itertools,sys
p=5
# parse hits: evaluate s,t at many points of F_{5}? use rational function eval at x in F_25 not needed: compare as functions on F_5 values is too weak; use sympy over GF(5)
from sympy import symbols, Poly, GF, cancel, sympify
x=symbols('x')
def parse(e): return sympify(re.sub(r'Mod\((\d+), 5\)',r'\1',e))
tot=mob=0; gs=set()
for line in open(sys.argv[1]):
    if not line.startswith('HIT'): continue
    s_,t_=line.split('s =')[1].split('t =')
    s=parse(s_); t=parse(t_); tot+=1
    found=None
    for a,b,c,d in itertools.product(range(p),repeat=4):
        if (a*d-b*c)%p==0: continue
        num=Poly(cancel(t*(c*s+d)-(a*s+b)).as_numer_denom()[0],x,modulus=p)
        if num.is_zero: found=(a,b,c,d);break
    if found: mob+=1; gs.add(found)
print(tot,"hits;",mob,"are graphs t=g(s), g in PGL2(F_5)")
