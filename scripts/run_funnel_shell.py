"""Extend the funnel to the shell LO < max(c) <= HI, using 4 recycled processes and one class per relabelling orbit.

    PYTHONPATH=. python3 scripts/run_funnel_shell.py 100 150 results/funnel_shell_100_150.json

A class is skipped when its relabelling orbit already contains a class with all entries <= LO
(those are in the earlier runs). The layer is invariant under relabelling (checked on funnel100.json),
so each orbit is computed only once, at its smallest member with all entries <= HI.
Each line of the output JSON-lines file is one finished orbit, so an interrupted run can be resumed.
"""
import json
import os
import sys
import time
import multiprocessing as mp

from cuboid.gauss import is_squarefree
from cuboid.model import D_locally_solvable, relabel_orbit, Y_factors
from cuboid.fermat import fermat_kill
from cuboid.descent import selmer_set
from cuboid.mirror import certify_selmer_element


def representatives(lo, hi):
    sf = [n for n in range(1, hi + 1) if is_squarefree(n)]
    reps = []
    for a in sf:
        for b in sf:
            for c in sf:
                t = (a, b, c)
                if max(t) <= lo:
                    continue
                orb = relabel_orbit(t)
                if any(max(o) <= lo for o in orb):
                    continue
                if t == min(o for o in orb if max(o) <= hi):
                    reps.append(t)
    return reps


def classify(c):
    try:
        return _classify(c)
    except Exception as exc:  # record and move on; such classes are re-run after the fix
        return {"key": "%d,%d,%d" % c, "layer": "error", "error": repr(exc)[:500]}


def _classify(c):
    key = "%d,%d,%d" % c
    orbit = sorted("%d,%d,%d" % o for o in relabel_orbit(c))
    if not D_locally_solvable(c)[0]:
        return {"key": key, "layer": "not-locally-solvable", "orbit": orbit}
    fk = fermat_kill(c)
    if isinstance(fk, tuple):
        return {"key": key, "layer": "fermat", "piece": fk[0], "d": fk[1], "rank0_by": fk[2],
                "orbit": orbit}
    S = selmer_set(c)
    if not S:
        return {"key": key, "layer": "descent", "selmer_size": 0, "orbit": orbit}
    certs, ok = [], True
    for bits, u1, ui in S:
        cert = certify_selmer_element(Y_factors(c, u1, ui))
        ok = ok and cert is not None
        certs.append({"u1": list(u1), "ui": list(ui),
                      "certificate": None if cert is None else
                      {"piece": list(cert[0]), "mirror": cert[1][0], "rank0_form": cert[1][2],
                       "rank0_by": cert[1][3]}})
    return {"key": key, "layer": "mirror" if ok else "open", "selmer_size": len(S),
            "elements": certs, "orbit": orbit}


def main(lo, hi, out):
    t0 = time.time()
    done = set()
    if os.path.exists(out):
        with open(out) as f:
            done = {json.loads(l)["key"] for l in f if l.strip()}
    reps = [r for r in representatives(lo, hi) if "%d,%d,%d" % r not in done]
    print("orbits to do:", len(reps), "already done:", len(done), flush=True)
    # Workers are recycled as a precaution (the old 3.6 GB-per-worker blow-up was the prime-table bug fixed in gauss.py).
    # 'spawn', not fork: forked children inherit PARI's stack and segfault at start.
    with mp.get_context("spawn").Pool(int(os.environ.get("FUNNEL_WORKERS", "4")), maxtasksperchild=200) as pool, open(out, "a") as f:
        for i, res in enumerate(pool.imap_unordered(classify, reps, chunksize=8)):
            f.write(json.dumps(res, sort_keys=True) + "\n")
            f.flush()
            if res["layer"] in ("mirror", "open", "error") or i % 2000 == 0:
                print(i, res["key"], res["layer"], round(time.time() - t0), flush=True)
    print("finished", round(time.time() - t0))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
