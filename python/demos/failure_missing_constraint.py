"""Failure demo 2: a valid optimality certificate for the WRONG model.

True problem  :  max 3x+5y  s.t. x<=4, 2y<=12, 3x+2y<=18      optimum 36 at (2,6)
Faulty model  :  the third constraint was forgotten (e.g. by an LLM formulating the problem)
The faulty model has its own perfectly valid certificate, but the answer violates the real problem.
Run:  python -m demos.failure_missing_constraint
"""
from certs import check_max_le_optimality, solve_max_le
from certs.core import matvec, vec, mat

C = [3, 5]
G_TRUE, H_TRUE = [[1, 0], [0, 2], [3, 2]], [4, 12, 18]
G_FAULTY, H_FAULTY = [[1, 0], [0, 2]], [4, 12]


def faithful(G, h, x) -> bool:
    """Does x satisfy the REAL constraints? (needs the real problem, which a certificate never sees)"""
    return all(l <= r for l, r in zip(matvec(mat(G), vec(x)), vec(h))) and all(v >= 0 for v in vec(x))


def main(verbose: bool = True) -> dict:
    say = print if verbose else (lambda *a, **k: None)
    r = solve_max_le(C, G_FAULTY, H_FAULTY)
    say(f"Faulty model solved: status={r.status}, objective={r.objective}, x={[str(v) for v in r.x]}, "
        f"dual={[str(v) for v in r.dual]}")
    cert = check_max_le_optimality(C, G_FAULTY, H_FAULTY, r.x, r.dual)
    say(cert.report())
    ok_true = faithful(G_TRUE, H_TRUE, r.x)
    say(f"\nIs x feasible for the TRUE problem? {ok_true}  (3x+2y = {3*r.x[0] + 2*r.x[1]} > 18)")
    say("The true optimum is 36, the faulty model's 'certified optimum' is", r.objective)
    say("\nMoral: a certificate proves optimality for the model as written. "
        "Faithfulness to the real problem is outside what it can check.")
    return {"faulty_objective": r.objective, "certificate_valid": cert.valid, "feasible_for_true_problem": ok_true}


if __name__ == "__main__":
    main()
