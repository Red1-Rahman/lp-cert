import pytest
from fractions import Fraction as F

from certs import (solve_transportation, check_transport_optimal, northwest_corner, least_cost)
from certs.randomlp import run_transport_experiment

COST, SUPPLY, DEMAND = [[8, 6, 10], [9, 12, 13]], [30, 40], [20, 25, 25]


def test_known_optimum_and_potentials():
    for init in ("northwest", "least_cost"):
        sol = solve_transportation(COST, SUPPLY, DEMAND, init)
        assert sol.cost == 640
        assert check_transport_optimal(COST, SUPPLY, DEMAND, sol.flow, sol.u, sol.v)


def test_hand_certificate_matches_lean_instance():
    flow = [[0, 25, 5], [20, 0, 20]]
    assert check_transport_optimal(COST, SUPPLY, DEMAND, flow, [0, 3], [6, 6, 10])


def test_nonoptimal_flow_rejected():
    flow = [[20, 10, 0], [0, 15, 25]]                       # feasible, cost 160+60+180+325 = 725
    r = check_transport_optimal(COST, SUPPLY, DEMAND, flow, [0, 3], [6, 6, 10])
    assert not r


def test_infeasible_flow_rejected():
    flow = [[0, 25, 5], [20, 0, 19]]                        # column 3 sums to 24 != 25
    assert not check_transport_optimal(COST, SUPPLY, DEMAND, flow, [0, 3], [6, 6, 10])


def test_initial_solutions_are_feasible_spanning_trees():
    for fn in (lambda: northwest_corner(SUPPLY, DEMAND), lambda: least_cost(COST, SUPPLY, DEMAND)):
        flow, basis = fn()
        assert len(basis) == 2 + 3 - 1
        assert [sum(r) for r in flow] == SUPPLY
        assert [sum(flow[i][j] for i in range(2)) for j in range(3)] == DEMAND


def test_unbalanced_is_refused():
    with pytest.raises(ValueError):
        northwest_corner([5, 5], [4, 5])


def test_300_random_transportation_problems_vs_highs():
    out = run_transport_experiment(trials=300, seed=717)
    assert out["invalid_certificates"] == []
    assert out["mismatches"] == []
