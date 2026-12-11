import importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location('m', '/home/user/mathproj1/scripts/mw_sieve.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
with_points = [(7,2,3),(6,37,35),(5,26,6),(2,5,3),(14,3,2),(22,5,13),(14,53,5),(10,29,21),(38,17,33),(29,42,5),
               (3,1,7),(10,1,6),(26,22,10),(13,10,3),(1,14,6),(1,17,15),(3,35,37),(87,83,13),(14,33,65),(15,11,61),
               (1,82,5),(1,97,65),(15,91,109),(11,13,5),(21,58,10),(42,10,58),(19,33,17),(1,3,5),(5,6,1),(3,10,2)]
descent_killed = [(59,17,47),(38,2,42),(38,31,58),(47,21,11),(31,37,19),(59,57,7)]
def run(c):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = m.sieve(c, pmax=600, steps=(2, 2))
    return ('EMPTY' if r else 'survives'), buf.getvalue().strip().splitlines()[-1]
bad = 0
for c in with_points:
    r, last = run(c)
    bad += r == 'EMPTY'
    print('has points  ', c, r, '|', last.strip(), flush=True)
for c in descent_killed:
    r, last = run(c)
    print('descent-kill', c, r, '|', last.strip(), flush=True)
print('point classes wrongly emptied:', bad)
