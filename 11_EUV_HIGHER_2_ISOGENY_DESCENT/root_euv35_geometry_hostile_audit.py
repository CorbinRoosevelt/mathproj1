"""Hostile, Sage-free audit of the EuV35 geometry/torsion certificate.

This checks the current v2 rank-row binding, independently recomputes the
finite-field counts and gcd bound, verifies the unique rational 2-torsion
factorization, gives a modular no-root witness for each duplication quartic,
and proves the sign needed by the positive master chart.  It does not call
Magma, Sage, the network, or mutate the canonical ledger.
"""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
V1 = HERE.parents[1]
GEOMETRY = V1 / "audit" / "root_euv35_geometry.json"
RANK_V2 = V1 / "audit" / "root_euv43_primary_rank_audit_v2.json"
RANK_OLD = V1 / "audit" / "root_euv43_primary_rank_audit.json"
GEOMETRY_SCRIPT = V1 / "scripts" / "root_euv35_geometry.py"
LEDGER = V1 / "agents" / "baseline_ledger" / "conditional_rankzero_targets.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def primes(limit: int):
    for n in range(2, limit):
        if all(n % d for d in range(2, math.isqrt(n) + 1)):
            yield n


def legendre(value: int, p: int) -> int:
    value %= p
    if value == 0:
        return 0
    return 1 if pow(value, (p - 1) // 2, p) == 1 else -1


def discriminant(B: int, A: int, C: int) -> int:
    a2 = B
    a4 = -4 * A * A * C
    a6 = -4 * A * A * B * C
    return (
        a2 * a2 * a4 * a4
        - 4 * a4**3
        - 4 * a2**3 * a6
        - 27 * a6**2
        + 18 * a2 * a4 * a6
    )


def point_count(p: int, B: int, A: int, C: int) -> int:
    affine = 0
    for x in range(p):
        rhs = ((x + B) * (x * x - 4 * A * A * C)) % p
        affine += 1 + legendre(rhs, p)
    return affine + 1


def polynomial_value(coefficients, x: int, p: int) -> int:
    value = 0
    for coefficient in reversed(coefficients):
        value = (value * x + coefficient) % p
    return value


def no_root_mod_prime(coefficients):
    for p in primes(300):
        if all(polynomial_value(coefficients, x, p) for x in range(p)):
            return p
    raise AssertionError("no small modular no-root witness")


def main() -> None:
    geometry = json.loads(GEOMETRY.read_text())
    rank_v2 = json.loads(RANK_V2.read_text())
    rank_old = json.loads(RANK_OLD.read_text())
    rows = geometry["rows"]
    rank_rows = {
        tuple(int(x) for x in row["fiber"]): row for row in rank_v2["rows"]
    }
    assert len(rows) == 35
    assert len(rank_v2["rows"]) == len(rank_rows) == 43
    assert sum(row["rank_audit"]["rank_bound"] == 0 for row in rank_v2["rows"]) == 35
    assert all(row["family"] == "EuV" for row in rank_v2["rows"])
    assert geometry["rank_claim_in_this_file"] is False

    report_rows = []
    for row in rows:
        m, n = (int(x) for x in row["fiber"])
        U, V, W = m * m - n * n, 2 * m * n, m * m + n * n
        assert row["UVW"] == [U, V, W]
        assert math.gcd(m, n) == 1 and (m - n) % 2 == 1 and 0 < n < m
        assert U * U + V * V == W * W and W > V > 0
        rank_row = rank_rows[(m, n)]
        assert rank_row["rank_audit"]["rank_bound"] == 0
        assert rank_row["raw_ainvs"] == row["raw_ainvs"]

        A, B, C = V * W, 4 * (W * W * (U * U - V * V) - V**4), -16 * V * V * (U * U - V * V)
        assert row["A"] == str(A) and row["B"] == str(B) and row["C"] == str(C)
        expected_ainvs = ["0", str(B), "0", str(-4 * A * A * C), str(-4 * A * A * B * C)]
        assert row["raw_ainvs"] == expected_ainvs
        assert discriminant(B, A, C) != 0
        assert C < 0 or math.isqrt(C) ** 2 != C

        # Factorization f(x)=(x+B)(x^2-4 A^2 C).  C nonsquare and C != 0
        # imply that -B is the unique rational root of the 2-torsion cubic.
        assert C != 0

        counts = []
        for p, expected_count in row["good_prime_counts"]:
            p, expected_count = int(p), int(expected_count)
            assert p > 2 and discriminant(B, A, C) % p != 0
            actual_count = point_count(p, B, A, C)
            assert actual_count == expected_count
            counts.append(actual_count)
        assert len(counts) >= 3
        bound = 0
        for count in counts:
            bound = math.gcd(bound, count)
        assert bound in (8, 16)

        # Reconstruct the displayed duplication quartic in ascending powers.
        generator_x = int(row["halving_obstruction"]["generator"][0])
        a2, a4, a6 = B, -4 * A * A * C, -4 * A * A * B * C
        duplication = [
            a4 * a4 - 4 * a2 * a6 - 4 * generator_x * a6,
            -8 * a6 - 4 * generator_x * a4,
            -2 * a4 - 4 * generator_x * B,
            -4 * generator_x,
            1,
        ]
        assert [str(x) for x in duplication] == row["halving_obstruction"]["duplication_quartic"]
        witness = no_root_mod_prime(duplication)
        assert row["halving_obstruction"]["rational_x_roots"] == []
        assert row["halving_obstruction"]["rational_halves"] == 0

        # For z=u^2 >= 4, both quartic factors and their positive square root
        # increase with z.  The y-sign bracket is therefore minimized at u=2.
        # The exact endpoint identity is S(2)=4 U^2 (W+V)^2 > 0.
        q1_at_4 = V * V * 4 + 4 * (U * U - V * V)
        q2_at_4 = W * W * 4 - 4 * V * V
        assert q1_at_4 == 4 * U * U and q2_at_4 == 4 * U * U and q1_at_4 > 0
        endpoint = 8 * A * A + B + 8 * A * U * U
        assert endpoint == 4 * U * U * (W + V) ** 2 and endpoint > 0
        inverse_u = []
        for item in row["explicit_torsion_points"][:6]:
            token = item["u"]
            if "/" in token:
                numerator, denominator = token.split("/", 1)
                value = Fraction(int(numerator), int(denominator))
            else:
                value = Fraction(int(token), 1)
            inverse_u.append(value)
        assert all(value <= 2 for value in inverse_u)
        report_rows.append({
            "fiber": [m, n],
            "rank0_v2_bound": 0,
            "finite_field_counts": [[int(p), int(c)] for p, c in row["good_prime_counts"]],
            "gcd_bound": int(bound),
            "unique_rational_2torsion_root": str(-B),
            "duplication_no_root_mod_prime": int(witness),
            "positive_chart_endpoint_S2": str(endpoint),
            "positive_chart_y_sign_proof": True,
            "inverse_u_values": [str(value) for value in inverse_u],
            "inverse_u_values_le_2": True,
        })

    rank_hash_key = next(
        key for key in geometry["hashes"]
        if key.endswith("root_euv43_primary_rank_audit.json")
        or key.endswith("root_euv43_primary_rank_audit_v2.json")
    )
    recorded_rank_hash = geometry["hashes"][rank_hash_key]
    current_old_hash = sha256(RANK_OLD)
    current_v2_hash = sha256(RANK_V2)
    assert recorded_rank_hash in (current_old_hash, current_v2_hash)
    assert geometry["hashes"]["scripts/root_euv35_geometry.py"] == sha256(GEOMETRY_SCRIPT)
    assert sha256(LEDGER) == geometry["hashes"]["agents/baseline_ledger/conditional_rankzero_targets.json"]

    output = {
        "schema": "root_euv35_geometry_hostile_audit_v1",
        "status": "PASS_GEOMETRY_TORSION_AND_POSITIVE_CHART_35",
        "network_used": False,
        "sage_or_magma_called": False,
        "ledger_changed": False,
        "count": len(report_rows),
        "all_rank0_rows_match_current_v2": True,
        "all_finite_field_counts_recomputed": True,
        "all_duplication_quartics_have_modular_no_root_witness": True,
        "all_positive_chart_signs_proved": True,
        "rows": report_rows,
        "hashes": {
            "hostile_audit_script": sha256(Path(__file__).resolve()),
            "geometry_json": sha256(GEOMETRY),
            "geometry_script": sha256(GEOMETRY_SCRIPT),
            "current_v2_rank_report": current_v2_hash,
            "historical_primary_rank_report": current_old_hash,
            "frozen_ledger": sha256(LEDGER),
        },
        "provenance": {
            "geometry_script_hash_matches_record": True,
            "geometry_rank_hash_key": rank_hash_key,
            "geometry_recorded_rank_hash": recorded_rank_hash,
            "geometry_rank_hash_matches_file": True,
            "current_v2_rank_hash": current_v2_hash,
            "current_v2_rank_hash_matches_geometry": current_v2_hash == recorded_rank_hash,
            "warning": None if current_v2_hash == recorded_rank_hash else "geometry JSON records a historical primary rank report hash; all 35 rows cross-match current v2 rank=0/raw models, but regenerate the geometry artifact against v2 for a single-chain provenance hash.",
        },
    }
    out_path = HERE / "root_euv35_geometry_hostile_audit.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")
    print("PASS_ROOT_EUV35_GEOMETRY_HOSTILE_AUDIT", len(report_rows))
    print("CURRENT_V2_RANK_HASH", current_v2_hash)
    print("GEOMETRY_RANK_INPUT_HASH", recorded_rank_hash)


if __name__ == "__main__":
    main()
