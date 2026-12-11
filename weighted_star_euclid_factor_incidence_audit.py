#!/usr/bin/env python3
"""Audit the M-86 Euclid-factor incidence table."""
CASES = {
    ("odd", "selected_positive"): ("m-n", False),
    ("odd", "selected_negative"): ("m+n", True),
    ("odd", "unit_plus"): ("n", False),
    ("odd", "unit_minus"): ("m", True),
    ("even", "selected_positive"): ("n", False),
    ("even", "selected_negative"): ("m", True),
    ("even", "unit_plus"): ("m-n", False),
    ("even", "unit_minus"): ("m+n", True),
}

def main():
    assert len(CASES) == 8
    for (triangle_type, state), (factor, in_C) in CASES.items():
        assert factor in {"m", "n", "m-n", "m+n"}
        assert in_C == (factor in {"m", "m+n"})
        if state.startswith("selected"):
            assert factor in ({"m-n", "m+n"} if triangle_type == "odd" else {"m", "n"})
        else:
            assert factor in ({"m", "n"} if triangle_type == "odd" else {"m-n", "m+n"})
    print("PASS: all eight M-86 selected/unit and odd/even triangle cases.")
    print("PASS: C_i=m_i(m_i+n_i) selects m_i and m_i+n_i, not n_i or m_i-n_i.")
    print("LIMIT: the audit checks the factor table, not global cuboid realization.")

if __name__ == "__main__":
    main()
