# Independent check: orders at the cusp over x=0 of the actual rho-invariant differentials
# (built explicitly in hyper.py), vs the formula gaps = {p - max(O)}.
import sys, runpy
p=int(sys.argv[1])
sys.argv=['hyper.py',str(p)]
ns=runpy.run_path('hyper.py')
uniq=ns['uniq']; r=ns['r']
orders=[]
for w in uniq:
    # monomial x^A (1-x)^B y^C dx at the point over x=0: x~t^p, y~t^r, dx~t^(p-1)
    orders.append(min(p*A + r*C + (p-1) for (A,B,C) in w))
print("explicit gaps at P0:",sorted(o+1 for o in orders))
w=r
H=[m for m in range(1,p) if (w*m%p)+m+(w*w*m%p)==2*p]
orbs={tuple(sorted({m,w*m%p,w*w*m%p})) for m in H}
print("formula  gaps at P0:",sorted(p-max(O) for O in orbs))
