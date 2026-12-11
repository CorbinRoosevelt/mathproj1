"""Re-run the whole funnel for twist classes with entries <= BOUND and write a JSON report.

    PYTHONPATH=. python3 scripts/run_funnel.py 60 results/funnel60.json

Layers, in order:
  0. local solvability of D_c at all places of Q(i)   (cuboid/model.py, cuboid/local.py)
  1. Fermat layer: a j=1728 quotient of D_c with rank 0 (cuboid/fermat.py)
  2. level-2 descent: empty Selmer set of the genus-17 covers Y_k (cuboid/descent.py)
  3. mirror certificate on every Selmer element (cuboid/mirror.py)
"""
import json
import sys
import time

from cuboid.gauss import is_squarefree
from cuboid.model import D_locally_solvable, relabel_orbit, Y_factors
from cuboid.fermat import fermat_kill
from cuboid.descent import selmer_set
from cuboid.mirror import certify_selmer_element


def main(bound, out):
    t0 = time.time()
    sf = [n for n in range(1, bound + 1) if is_squarefree(n)]
    report = {"bound": bound, "classes": {}}
    solv = [(a, b, c) for a in sf for b in sf for c in sf if D_locally_solvable((a, b, c))[0]]
    print("locally solvable:", len(solv), flush=True)
    counts = {"locally_solvable": len(solv), "fermat": 0, "descent": 0, "mirror": 0, "open": 0}
    for c in solv:
        key = "%d,%d,%d" % c
        fk = fermat_kill(c)
        if isinstance(fk, tuple):
            counts["fermat"] += 1
            report["classes"][key] = {"layer": "fermat", "piece": fk[0], "d": fk[1], "rank0_by": fk[2],
                                      "torsion_K": fk[3]}
            continue
        if fk is not None:
            report["classes"][key] = {"layer": "fermat-anomaly", "info": repr(fk)}
        S = selmer_set(c)
        if not S:
            counts["descent"] += 1
            report["classes"][key] = {"layer": "descent", "selmer_size": 0}
            continue
        certs = []
        all_ok = True
        for bits, u1, ui in S:
            cert = certify_selmer_element(Y_factors(c, u1, ui))
            if cert is None:
                all_ok = False
            certs.append({"u1": list(u1), "ui": list(ui),
                          "certificate": None if cert is None else
                          {"piece": list(cert[0]), "mirror": cert[1][0], "fixed_loci": cert[1][1],
                           "rank0_form": cert[1][2], "rank0_by": cert[1][3]}})
        layer = "mirror" if all_ok else "open"
        counts[layer] += 1
        report["classes"][key] = {"layer": layer, "selmer_size": len(S), "elements": certs,
                                  "orbit": sorted("%d,%d,%d" % o for o in relabel_orbit(c))}
        print(key, layer, len(S), round(time.time() - t0), flush=True)
    report["counts"] = counts
    report["seconds"] = round(time.time() - t0)
    with open(out, "w") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    print(counts)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
