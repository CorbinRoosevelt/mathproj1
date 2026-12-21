"""Exact audit of the R1-R5 mixed epistemic-regime seed fixtures."""

from fractions import Fraction as F


def r1_entailed_derivation():
    a, b = 17, 25
    return {"status": "ENTAILED", "value": a + b, "cost": F(1, 10)}


def r2_underdetermined_query():
    worlds = {"w0": 0, "w1": 1}
    initial_values = set(worlds.values())
    status_before = "ENTAILED" if len(initial_values) == 1 else "UNDERDETERMINED"
    observed = worlds["w1"]  # one admissible hidden realization
    surviving = {name: value for name, value in worlds.items() if value == observed}
    status_after = "ENTAILED" if len({*surviving.values()}) == 1 else "UNDERDETERMINED"
    return {
        "status_before": status_before,
        "observed": observed,
        "surviving_worlds": tuple(surviving),
        "status_after": status_after,
        "cost": F(1, 2),
    }


def r3_simulation_vs_measurement():
    models = {
        "M0": lambda x: x,
        "M1": lambda x: 2 * x,
    }
    candidates = {"M0", "M1"}  # both fit the initial x=0,y=0 observation
    simulation_result = models["M0"](3)
    after_simulation = set(candidates)  # simulation is not world evidence
    measurement = models["M1"](3)  # one possible hidden-world outcome
    after_measurement = {
        name for name in candidates if models[name](3) == measurement
    }
    return {
        "simulation_result": simulation_result,
        "candidates_after_simulation": tuple(sorted(after_simulation)),
        "measurement_result": measurement,
        "candidates_after_measurement": tuple(sorted(after_measurement)),
        "simulation_cost": F(1, 10),
        "measurement_cost": F(1, 2),
    }


def r4_source_posterior():
    prior_true = F(1, 2)
    prior_false = F(1, 2)
    likelihood_report_given_true = F(4, 5)
    likelihood_report_given_false = F(1, 5)
    numerator = likelihood_report_given_true * prior_true
    denominator = numerator + likelihood_report_given_false * prior_false
    posterior = numerator / denominator
    return {"posterior": posterior, "cost": F(1, 5)}


def _components(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for edge in edges:
        a, b = tuple(edge)
        adjacency[a].add(b)
        adjacency[b].add(a)
    unseen = set(vertices)
    components = []
    while unseen:
        start = next(iter(unseen))
        stack = [start]
        component = set()
        while stack:
            vertex = stack.pop()
            if vertex in component:
                continue
            component.add(vertex)
            stack.extend(adjacency[vertex] - component)
        unseen -= component
        components.append(frozenset(component))
    return tuple(components)


def r5_graph_representation():
    g1_edges = {
        frozenset(edge)
        for edge in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1))
    }
    relabel = {1: "a", 2: "c", 3: "e", 4: "b", 5: "d", 6: "f"}
    g2_edges = {
        frozenset(edge)
        for edge in (("a", "c"), ("c", "e"), ("e", "b"),
                     ("b", "d"), ("d", "f"), ("f", "a"))
    }
    mapped_edges = {
        frozenset((relabel[a], relabel[b]))
        for edge in g1_edges
        for a, b in (tuple(edge),)
    }
    positive_isomorphic = mapped_edges == g2_edges

    cycle_vertices = set(range(1, 7))
    two_triangles_vertices = set(range(6))
    cycle_components = _components(
        cycle_vertices,
        g1_edges,
    )
    two_triangles_edges = {
        frozenset((0, 1)), frozenset((1, 2)), frozenset((2, 0)),
        frozenset((3, 4)), frozenset((4, 5)), frozenset((5, 3)),
    }
    triangles_components = _components(two_triangles_vertices, two_triangles_edges)
    negative_nonisomorphic = len(cycle_components) != len(triangles_components)
    return {
        "positive_isomorphic": positive_isomorphic,
        "mapped_edge_count": len(mapped_edges),
        "negative_nonisomorphic": negative_nonisomorphic,
        "cycle_component_count": len(cycle_components),
        "two_triangles_component_count": len(triangles_components),
    }


def audit_all():
    r1, r2, r3, r4, r5 = (
        r1_entailed_derivation(),
        r2_underdetermined_query(),
        r3_simulation_vs_measurement(),
        r4_source_posterior(),
        r5_graph_representation(),
    )
    assert r1["value"] == 42
    assert r2["status_before"] == "UNDERDETERMINED"
    assert r2["status_after"] == "ENTAILED"
    assert r3["candidates_after_simulation"] == ("M0", "M1")
    assert r3["candidates_after_measurement"] == ("M1",)
    assert r4["posterior"] == F(4, 5) and r4["posterior"] != 1
    assert r5["positive_isomorphic"] and r5["mapped_edge_count"] == 6
    assert r5["negative_nonisomorphic"]
    return {"R1": r1, "R2": r2, "R3": r3, "R4": r4, "R5": r5}


if __name__ == "__main__":
    for regime, result in audit_all().items():
        print(regime, result)
