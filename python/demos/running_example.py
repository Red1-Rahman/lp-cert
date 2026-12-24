"""Running example: one LP and one 2x3 transportation problem taken through every layer.

Run:  python -m demos.running_example
"""
from fractions import Fraction as F

from certs import (check_max_le_optimality, check_optimality, check_transport_optimal, format_tableau,
                   solve_max_le, solve_transportation)
from certs.transport import format_matrix

C, G, H = [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]
COST, SUPPLY, DEMAND = [[8, 6, 10], [9, 12, 13]], [30, 40], [20, 25, 25]


def main(verbose: bool = True) -> dict:
    out = {}
    say = print if verbose else (lambda *a, **k: None)

    say("=== LAYER 1: textbook simplex tableau ===")
    say("max 3x1 + 5x2  s.t.  x1 <= 4,  2 x2 <= 12,  3 x1 + 2 x2 <= 18,  x >= 0\n")
    r = solve_max_le(C, G, H, trace=True)
    for snap in r.history:
        say(snap["label"])
        say(format_tableau(snap["T"], snap["basis"], snap["cost"], r.col_names, cols=range(5)))
        say()
    say(f"status={r.status}  objective={r.objective}  x={[str(v) for v in r.x]}")
    say(f"dual w (= reduced costs under the slack columns) = {[str(v) for v in r.dual]}\n")
    out["lp_objective"], out["lp_x"], out["lp_dual"] = r.objective, r.x, r.dual

    say("=== LAYER 2: independent exact checker (the solver above is NOT trusted) ===")
    res = check_max_le_optimality(C, G, H, r.x, r.dual)
    say(res.report())
    A, b, c = r.std
    say(check_optimality(A, b, c, r.x_std, r.y_std).report())
    out["lp_certificate_valid"] = res.valid
    say("\nWhat this proves: x is optimal FOR THIS MODEL. It does not prove the model matches the real problem.\n")

    say("=== TRANSPORTATION: initial solution, MODI improvement, u-v optimality test ===")
    say("cost =", COST, " supply =", SUPPLY, " demand =", DEMAND)
    for init in ("northwest", "least_cost"):
        sol = solve_transportation(COST, SUPPLY, DEMAND, init)
        say(f"\ninitial = {init}: {len(sol.iterations)} MODI pivot(s), optimal cost = {sol.cost}")
        for k, it in enumerate(sol.iterations, 1):
            say(f"  pivot {k}: enter {it['entering']} (reduced cost {it['reduced_cost']}), "
                f"leave {it['leaving']}, theta={it['theta']}, cost -> {it['cost_after']}")
        say(format_matrix(sol.flow, SUPPLY, DEMAND, sol.u, sol.v))
        chk = check_transport_optimal(COST, SUPPLY, DEMAND, sol.flow, sol.u, sol.v)
        say(chk.report())
        out[f"transport_{init}"] = (sol.cost, chk.valid)
    return out


if __name__ == "__main__":
    main()
