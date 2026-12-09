#!/usr/bin/env sage-python
"""Exact C+-/C--quartic geometry and rank-zero torsion audit (six targets).

This lane is deliberately separate from the baseline ledger.  It consumes the
frozen raw/minimal model inventory and the two independent Magma rank-bound
replays, then checks the common-parameter quartic map and enumerates the exact
torsion subgroup of each raw split cubic.  It does not claim fiber closure or
the sign/infinity bridge.
"""

from sage.all import *
from sage.version import version as SAGE_VERSION
import hashlib
import json
from collections import Counter
from pathlib import Path

proof.all(True)
pari.default("factor_proven", 1)

SCHEMA = "PC_CPM_SIX_GEOMETRY_CERTIFICATE_V1_2026-09-08"
CASES = [
    ((57, 56), +1),
    ((42, 41), -1),
    ((73, 24), +1),
    ((88, 83), -1),
    ((73, 50), +1),
    ((97, 66), -1),
]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def relpath(path, root):
    return str(Path(path).resolve().relative_to(Path(root).resolve())).replace("\\", "/")


def point_data(P):
    return [str(P[0]), str(P[1]), str(P[2])]


def uvw(m, n):
    m, n = ZZ(m), ZZ(n)
    require(m > n > 0 and gcd(m, n) == 1 and (m - n) % 2 == 1,
            f"inadmissible pair {(m, n)}")
    U, V, W = m * m - n * n, 2 * m * n, m * m + n * n
    require(U * U + V * V == W * W, "Pythagorean identity failed")
    return U, V, W


def quartic_identity(A, B):
    """Check the normalized CPM inverse map modulo the raw cubic equation.

    Generic quartic variables are t=W*s and q_raw=W^2*q.  Thus the exact
    normalized inverse map is

      s = 2*B*Y/(X^2-(2*A*B)^2),
      q = B*(X-2*A^2)*(X-2*B^2)/(A*(X^2-(2*A*B)^2)).
    """
    P = PolynomialRing(QQ, names=("X", "Y"), order="lex")
    X, Y = P.gens()
    a = 2 * A * B
    c = A * A + B * B
    den = X * X - a * a
    relation = Y * Y - den * (X - c)
    snum = 2 * B * Y
    qnum = B * (X - 2 * A * A) * (X - 2 * B * B) / A
    b2 = B * B / (A * A)
    # Clear den^4 from q^2-(s^2-1)(s^2-b^2).
    numerator = qnum * qnum * den * den - (snum * snum - den * den) * (snum * snum - b2 * den * den)
    remainder = numerator.reduce([relation])
    require(remainder == 0, f"quartic identity remainder is nonzero: {remainder}")
    return {
        "raw_cubic_relation": "Y^2=(X-2AB)(X+2AB)(X-(A^2+B^2))",
        "normalization": "t=W*s, q_raw=W^2*q with A=W and B=R",
        "s_map": "2*R*Y/(X^2-(2*W*R)^2)",
        "q_map": "R*(X-2*W^2)*(X-2*R^2)/(W*(X^2-(2*W*R)^2))",
        "quartic": "q^2=(s^2-1)*(s^2-(R/W)^2)",
        "exact_polynomial_identity_verified": True,
    }


def rank_source(root, base, stem):
    """Read and hash one frozen Magma replay metadata row."""
    meta_path = Path(root) / base / f"{stem}.json"
    require(meta_path.exists(), f"missing rank metadata {meta_path}")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    require(meta.get("target") == stem,
            f"rank metadata target mismatch in {meta_path}: {meta.get('target')} != {stem}")
    require(str(meta.get("rankbound")) == "0", f"rank bound is not zero in {meta_path}")
    require(meta.get("no_grh_setting_in_input") is True,
            f"GRH setting was not explicitly absent in {meta_path}")
    require(meta.get("no_analytic_rank_call") is True,
            f"analytic rank call was not excluded in {meta_path}")
    require(meta.get("no_ledger_change") is True,
            f"ledger mutation flag failed in {meta_path}")
    if "error" in meta:
        require(meta["error"] in (None, ""), f"Magma replay error in {meta_path}: {meta['error']}")

    rec = {
        "metadata": relpath(meta_path, root),
        "metadata_sha256": sha256(meta_path),
        "target": meta.get("target"),
        "software_version": meta.get("software_version"),
        "calculator_url": meta.get("calculator_url"),
        "endpoint": meta.get("endpoint"),
        "service_seed": meta.get("service_seed"),
        "local_script_seed": meta.get("local_script_seed"),
        "rankbound": str(meta.get("rankbound")),
        "image_dims_phi": meta.get("image_dims_phi"),
        "image_dims_dual": meta.get("image_dims_dual"),
        "no_grh_setting_in_input": bool(meta.get("no_grh_setting_in_input")),
        "no_analytic_rank_call": bool(meta.get("no_analytic_rank_call")),
        "captured_utc": meta.get("captured_utc"),
    }
    # Bind every raw request/output file named by the metadata row.
    for key in ("input_file", "raw_output_file", "raw_xml_file"):
        value = meta.get(key)
        if value:
            p = Path(root) / base / value
            require(p.exists(), f"missing replay file {p}")
            rec[f"{key}_path"] = relpath(p, root)
            rec[f"{key}_sha256"] = sha256(p)
    if meta.get("response_xml_sha256"):
        require(rec.get("raw_xml_file_sha256") == meta["response_xml_sha256"],
                f"response XML digest mismatch in {meta_path}")
    return rec


def inverse_catalog(E, A, B):
    """Enumerate all exact torsion points and their projective s-values."""
    a, c = 2 * A * B, A * A + B * B
    b = B / A
    # Evaluate the two projective limits directly from q/s^2 after clearing
    # the common denominator; this proves the recorded infinity branch signs.
    ratio_at_a = B * (a - 2 * A * A) * (a - 2 * B * B) / (4 * A * B * B * (a - c))
    ratio_at_minus_a = B * (-a - 2 * A * A) * (-a - 2 * B * B) / (4 * A * B * B * (-a - c))
    require(ratio_at_a == 1 and ratio_at_minus_a == -1,
            f"q/s^2 projective limits failed: {ratio_at_a}, {ratio_at_minus_a}")
    tors = E.torsion_subgroup()
    points = list(E.torsion_points())
    require(len(points) == int(tors.order()), "torsion_points() cardinality mismatch")
    require(set(points) == set(E.torsion_points()), "torsion point set is unstable")

    # The finite subgroup generators are an exact Sage torsion computation,
    # not a bounded point search.  Check that they generate every listed point.
    # Sage wraps these in an EllipticCurveTorsionSubgroup element class;
    # coercion to E gives ordinary projective curve points for serialization.
    gens = [E(G) for G in tors.gens()]
    require(len(gens) == len(tors.invariants()), "generator/invariant count mismatch")
    generated = {E(0)}
    for G in gens:
        generated = {Q + j * G for Q in generated for j in range(int(G.order()))}
    require(generated == set(points), "torsion generators do not exhaust torsion_points()")

    # Independent exact upper bound: torsion injects into E(F_p) at every
    # good prime, so gcd of these cardinalities bounds rational torsion.  Stop
    # only when the bound reaches the exact subgroup order; no point search is
    # used here.
    reduction_rows = []
    reduction_gcd = ZZ(0)
    for p in prime_range(3, 200):
        if E.discriminant() % p == 0:
            continue
        Ep = EllipticCurve(GF(p), [GF(p)(v) for v in E.a_invariants()])
        nfp = ZZ(Ep.cardinality())
        reduction_rows.append({"p": int(p), "cardinality": int(nfp)})
        reduction_gcd = gcd(reduction_gcd, nfp)
        if reduction_gcd == tors.order():
            break
    require(reduction_gcd == tors.order(),
            f"good-prime torsion upper bound {reduction_gcd} != exact order {tors.order()}")

    rows = []
    for P in sorted(points, key=str):
        order = int(P.order())
        if P.is_zero():
            # At O, X has a double pole and the displayed rational function
            # extends to s=0, q=B/A by its Laurent expansion.
            sval, qval, chart, qratio = "0", str(b), "projective_infinity_O", None
        else:
            x, y = QQ(P[0]), QQ(P[1])
            den = x * x - a * a
            if x == a:
                # The divisor of s has a pole at (a,0); q/s^2 -> +1.
                sval, qval, chart, qratio = "infinity", "infinity", "branch_at_infinity_plus", "1"
            elif x == -a:
                # The divisor of s has a pole at (-a,0); q/s^2 -> -1.
                sval, qval, chart, qratio = "infinity", "infinity", "branch_at_infinity_minus", "-1"
            elif x == c and y == 0:
                sval, qval, chart, qratio = "0", str(-b), "affine_s_zero", None
            else:
                require(den != 0, f"unexpected denominator zero at {P}")
                sval_q = (2 * B * y) / den
                qval_q = B * (x - 2 * A * A) * (x - 2 * B * B) / (A * den)
                sval, qval, chart, qratio = str(sval_q), str(qval_q), "affine", None
                require(sval_q in (QQ(-1), QQ(1), b, -b),
                        f"unexpected inverse s value {sval_q} at {P}")
                require(qval_q == 0, f"branch point did not have q=0 at {P}")
        rows.append({
            "point": point_data(P),
            "order": order,
            "s": sval,
            "q": qval,
            "chart": chart,
            "q_over_s2_at_infinity": qratio,
        })

    expected = {"0", "infinity", "1", "-1", str(b), str(-b)}
    observed = {row["s"] for row in rows}
    require(observed == expected, f"inverse s support mismatch: {observed} != {expected}")
    counts = dict(Counter(row["s"] for row in rows))
    require(counts.get("0") == 2 and counts.get("infinity") == 2,
            f"exception multiplicities wrong: {counts}")
    require(counts.get("1") == counts.get("-1") == 1,
            f"unit branch multiplicities wrong: {counts}")
    require(counts.get(str(b)) == counts.get(str(-b)) == 1,
            f"R/W branch multiplicities wrong: {counts}")

    return {
        "torsion_order": int(tors.order()),
        "torsion_invariants": [int(v) for v in tors.invariants()],
        "torsion_exponent": max(order for order in (int(P.order()) for P in points)),
        "torsion_generators": [
            {"point": point_data(G), "order": int(G.order())} for G in gens
        ],
        "torsion_points": rows,
        "torsion_points_complete": True,
        "torsion_generation_check": True,
        "torsion_reduction_upper_bound": {
            "method": "gcd(#E(F_p)) over listed good primes; torsion reduction injectivity",
            "rows": reduction_rows,
            "gcd": int(reduction_gcd),
            "equals_exact_torsion_order": True,
        },
        "inverse_s_values": sorted(observed),
        "inverse_s_multiplicities": counts,
        "exception_divisor": "(s)=(O)+(c,0)-(a,0)-(-a,0), a=2WR, c=W^2+R^2",
        "exception_values": {
            "O": "0",
            "(c,0)": "0",
            "(a,0)": "infinity",
            "(-a,0)": "infinity",
        },
        "infinity_branch_q_over_s2": {"(a,0)": "1", "(-a,0)": "-1"},
        "no_finite_point_search": True,
    }


def one_case(root, ledger, m, n, sign):
    U, V, W = uvw(m, n)
    family = "Cplus" if sign == 1 else "Cminus"
    R = U + sign * V
    A, B = QQ(W), QQ(R)
    a, c = 2 * W * R, W * W + R * R
    raw = EllipticCurve(QQ, [0, -c, 0, -a * a, a * a * c])
    minimal = raw.global_minimal_model()
    iso = raw.isomorphism_to(minimal)
    inv_iso = ~iso

    row = next((r for r in ledger if int(r["m"]) == m and int(r["n"]) == n and r["family"] == family), None)
    require(row is not None, f"missing ledger row for {(m, n, family)}")
    require([str(v) for v in raw.a_invariants()] == list(row["raw_ainvs"]),
            f"raw model mismatch for {(m, n, family)}")
    require([str(v) for v in minimal.a_invariants()] == list(row["minimal_ainvs"]),
            f"minimal model mismatch for {(m, n, family)}")
    require(bool(minimal.is_global_minimal_model()), "minimal model is not certified globally minimal")

    torsion = inverse_catalog(raw, A, B)
    require(torsion["torsion_order"] == int(row["torsion_order"]), "ledger torsion order mismatch")
    require(torsion["torsion_invariants"] == [int(v) for v in row["torsion_invariants"]],
            "ledger torsion invariants mismatch")

    # Check that the exact raw/minimal map and its inverse agree on every raw
    # torsion point.  This binds both models without relying on a finite search.
    roundtrip = all(inv_iso(iso(P)) == P for P in raw.torsion_points())
    require(roundtrip, "raw/minimal isomorphism roundtrip failed on torsion")
    reverse_roundtrip = all(iso(inv_iso(Q)) == Q for Q in minimal.torsion_points())
    require(reverse_roundtrip, "minimal/raw isomorphism roundtrip failed on torsion")

    # Ensure exact identities for this row, not only the generic symbolic form.
    identity = quartic_identity(A, B)
    stem = f"{family}_{m}_{n}_U{U}_V{V}"
    priority = rank_source(root, "work/v1/agents/magma_priority_runs", stem)
    replay = rank_source(root, "work/v1/agents/lvalue_adversary/magma_six_replay", stem)

    return {
        "fiber": [m, n],
        "family": family,
        "sign": sign,
        "UVW": [int(U), int(V), int(W)],
        "R": int(R),
        "ratio_R_over_W": str(QQ(R) / W),
        "quartic_equation": "q^2=(s^2-1)*(s^2-(R/W)^2)",
        "raw_model": {
            "ainvs": [str(v) for v in raw.a_invariants()],
            "equation": "Y^2=(X-2WR)(X+2WR)(X-(W^2+R^2))",
            "roots": [str(-a), str(a), str(c)],
            "discriminant_nonzero": bool(raw.discriminant() != 0),
        },
        "minimal_model": {
            "ainvs": [str(v) for v in minimal.a_invariants()],
            "global_minimal": bool(minimal.is_global_minimal_model()),
        },
        "raw_to_minimal_isomorphism": {
            "tuple_u_r_s_t": [str(v) for v in iso.tuple()],
            "rational_maps": [str(v) for v in iso.rational_maps()],
            "inverse_tuple_u_r_s_t": [str(v) for v in inv_iso.tuple()],
            "inverse_rational_maps": [str(v) for v in inv_iso.rational_maps()],
            "torsion_roundtrip": roundtrip,
            "reverse_torsion_roundtrip": reverse_roundtrip,
        },
        "quartic_map": identity,
        "torsion_and_inverse_catalog": torsion,
        "rank_zero_provenance": {
            "rank_statement": "rank(E(Q))=0 from two independent rank-bound-zero replays",
            "proof_sources": [priority, replay],
            "complete_rational_group": "E(Q)=E(Q)_tors because both independent rank bounds are 0",
        },
        "scope_flags": {
            "fiber_closure_claimed": False,
            "sign_infinity_bridge_claimed": False,
            "closure_status": "NOT_CLAIMED",
            "sign_infinity_bridge_status": "PENDING_EXTERNAL_PROOF",
        },
    }


def main():
    root = Path(__file__).resolve().parents[4]
    ledger_path = root / "work/v1/agents/baseline_ledger/grh_curve_models.json"
    output_path = root / "work/v1/agents/cpm6_geometry/cpm6_geometry_certificate.json"
    require(ledger_path.exists(), f"missing ledger {ledger_path}")
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))

    records = [one_case(root, ledger, pair[0], pair[1], sign) for pair, sign in CASES]
    result = {
        "schema": SCHEMA,
        "status": "PASS_EXACT_CPM_SIX_GEOMETRY",
        "proof_all": True,
        "sage_version": str(SAGE_VERSION),
        "pari_version": ".".join(str(a) for a in pari.version()),
        "pari_factor_proven": int(pari.default("factor_proven")),
        "target_count": len(records),
        "targets": [[int(m), int(n), "Cplus" if sign == 1 else "Cminus"] for (m, n), sign in CASES],
        "source_ledger": {
            "path": relpath(ledger_path, root),
            "sha256": sha256(ledger_path),
        },
        "geometry_scope": {
            "raw_quartic": "q^2=(s^2-1)*(s^2-(R/W)^2)",
            "raw_cubic": "Y^2=(X-2WR)(X+2WR)(X-(W^2+R^2))",
            "inverse_s_support": "{0, infinity, +/-1, +/-R/W} on the complete E(Q)=torsion group",
            "method": "exact symbolic identity, exact projective divisor exceptions, and Sage proof-gated torsion subgroup",
            "finite_search_used": False,
            "fiber_closure_claimed": False,
            "sign_infinity_bridge_claimed": False,
        },
        "records": records,
        "source_script": {
            "path": relpath(Path(__file__), root),
            "sha256": sha256(Path(__file__)),
        },
    }
    output_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "target_count": result["target_count"],
        "output": str(output_path),
        "source_sha256": result["source_script"]["sha256"],
        "ledger_sha256": result["source_ledger"]["sha256"],
    }, indent=2, sort_keys=True))


main()
