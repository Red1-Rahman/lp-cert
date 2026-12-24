"""Failure demo 3: an LP dual does not certify INTEGER optimality.

max x + y  s.t. 2x + 2y <= 3,  x, y >= 0.
LP relaxation optimum 3/2 (valid dual certificate); integer optimum is only 1.
Run:  python -m demos.failure_integer_gap
"""
from itertools import product

from certs import check_max_le_optimality, solve_max_le

C, G, H = [1, 1], [[2, 2]], [3]


def main(verbose: bool = True) -> dict:
    say = print if verbose else (lambda *a, **k: None)
    r = solve_max_le(C, G, H)
    cert = check_max_le_optimality(C, G, H, r.x, r.dual)
    say(f"LP relaxation: objective={r.objective}, x={[str(v) for v in r.x]}, dual={[str(v) for v in r.dual]}")
    say(cert.report())
    best = max(x + y for x, y in product(range(0, 3), repeat=2) if 2 * x + 2 * y <= 3)
    say(f"\nBest INTEGER solution (brute force over a small box): {best}")
    say("The dual bound 3/2 is valid but not attained by any integer point: integer optimality needs more "
        "(branch-and-bound proofs such as VIPR).")
    return {"lp_objective": r.objective, "lp_certificate_valid": cert.valid, "integer_optimum": best}


if __name__ == "__main__":
    main()
