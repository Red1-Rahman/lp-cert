"""Seeded random LP / transportation generators and the cross-check experiment.

Used by tests/ and by demos/random_experiment.py. The solver under test is certs.tableau;
SciPy/HiGHS is used ONLY as an independent sanity check of the status and optimal value.
Every certificate is verified exactly, independently of SciPy.
"""
from __future__ import annotations

import random
from collections import Counter
from fractions import Fraction
from typing import Dict, List

from .farkas import check_farkas_le
from .optimality import check_max_le_optimality, check_optimality
from .tableau import solve_max_le
from .transport import check_transport_optimal, solve_transportation, total_cost
from .unbounded import check_unbounded_max_le


def random_max_le(rng: random.Random):
    m, n = rng.randint(1, 4), rng.randint(1, 4)
    G = [[rng.randint(-3, 6) for _ in range(n)] for _ in range(m)]
    h = [rng.randint(-4, 14) for _ in range(m)]
    c = [rng.randint(-3, 7) for _ in range(n)]
    return c, G, h


def random_transport(rng: random.Random):
    m, n = rng.randint(2, 4), rng.randint(2, 4)
    supply = [rng.randint(1, 12) for _ in range(m)]
    total = sum(supply)
    cuts = sorted(rng.randint(0, total) for _ in range(n - 1))
    demand = [b - a for a, b in zip([0] + cuts, cuts + [total])]
    cost = [[rng.randint(1, 15) for _ in range(n)] for _ in range(m)]
    return cost, supply, demand


def run_lp_experiment(trials: int = 500, seed: int = 717) -> Dict:
    """Solve random LPs, verify every certificate exactly, compare with HiGHS."""
    import numpy as np
    from scipy.optimize import linprog

    rng = random.Random(seed)
    counts: Counter = Counter()
    mismatches: List = []
    highs_default_wrong: List = []
    invalid: List = []
    skipped = 0
    for t in range(trials):
        c, G, h = random_max_le(rng)
        r = solve_max_le(c, G, h)
        counts[r.status] += 1
        if r.status == "optimal":
            ok = check_max_le_optimality(c, G, h, r.x, r.dual).valid
            A, b, cs = r.std
            ok = ok and check_optimality(A, b, cs, r.x_std, r.y_std).valid
        elif r.status == "infeasible":
            ok = check_farkas_le(G, h, r.farkas).valid
        else:
            ok = check_unbounded_max_le(c, G, h, r.x0, r.ray).valid
        if not ok:
            invalid.append((t, c, G, h, r.status))
        def reference(opts):
            ref = linprog(-np.array(c, float), A_ub=np.array(G, float), b_ub=np.array(h, float),
                          bounds=[(0, None)] * len(c), method="highs", options=opts)
            return {0: "optimal", 2: "infeasible", 3: "unbounded"}.get(ref.status), ref

        def agrees(status, ref):
            if status != r.status:
                return False
            return status != "optimal" or abs(-ref.fun - float(r.objective)) <= 1e-7 * max(1.0, abs(float(r.objective)))

        ref_status, ref = reference({})
        if ref_status is None:
            skipped += 1
            continue
        if not agrees(ref_status, ref):
            # Float solvers can be wrong. Re-run HiGHS without presolve; the exact certificate above
            # is the actual ground truth and was already verified.
            alt_status, alt = reference({"presolve": False})
            record = (t, c, G, h, "exact:" + r.status, "highs_default:" + str(ref_status),
                      "highs_no_presolve:" + str(alt_status))
            if alt_status is not None and agrees(alt_status, alt):
                highs_default_wrong.append(record)
            else:
                mismatches.append(record)
    return {"trials": trials, "counts": dict(counts), "invalid_certificates": invalid,
            "status_or_value_mismatches": mismatches,
            "highs_default_presolve_wrong_but_exact_certificate_valid": highs_default_wrong,
            "scipy_inconclusive_skipped": skipped}


def run_transport_experiment(trials: int = 300, seed: int = 717) -> Dict:
    import numpy as np
    from scipy.optimize import linprog

    rng = random.Random(seed)
    invalid, mismatches = [], []
    pivots = Counter()
    for t in range(trials):
        cost, supply, demand = random_transport(rng)
        m, n = len(supply), len(demand)
        for init in ("northwest", "least_cost"):
            sol = solve_transportation(cost, supply, demand, init)
            pivots[init] += len(sol.iterations)
            if not check_transport_optimal(cost, supply, demand, sol.flow, sol.u, sol.v).valid:
                invalid.append((t, init))
            c = np.array(cost, float).ravel()
            Aeq = np.zeros((m + n, m * n))
            for i in range(m):
                Aeq[i, i * n:(i + 1) * n] = 1
            for j in range(n):
                Aeq[m + j, j::n] = 1
            ref = linprog(c, A_eq=Aeq, b_eq=np.array(supply + demand, float), bounds=(0, None), method="highs")
            if ref.status != 0 or abs(ref.fun - float(sol.cost)) > 1e-7:
                mismatches.append((t, init, float(sol.cost), ref.fun))
    return {"trials": trials, "invalid_certificates": invalid, "mismatches": mismatches,
            "total_modi_pivots": dict(pivots)}
