# Optimality Certificates in Linear Programming

Course project for CSE717 Mathematical Programming, Brac University.
Author: Redwan Rahman, Student ID 1000065137.
Repository: https://github.com/Red1-Rahman/lp-cert

Core idea: an LP answer can be checked without redoing the search. A solver (untrusted)
produces an answer together with a certificate; a small exact checker verifies it.

| Outcome | Certificate | Checker verifies |
|---|---|---|
| Optimal | primal x and dual y | x feasible, y feasible, c.x = b.y (and complementary slackness) |
| Infeasible | Farkas vector y | A^T y >= 0 and b.y < 0 |
| Unbounded | feasible x0 and ray d | d >= 0, A d = 0, c.d < 0 |
| Transportation optimal | flow x and potentials u, v | feasible flow, c_ij - u_i - v_j >= 0, = 0 on used cells |

A valid certificate proves optimality FOR THE MODEL AS WRITTEN. It does not prove that the
model matches the real problem (see the failure demos).

## Layout

    python/certs/       exact checkers + exact simplex + MODI (standard library only)
    python/demos/       running example, three failure demos, random experiment
    python/tests/       34 pytest tests
    lean/Certs/         Lean 4 proofs (core Lean only, no Mathlib)
    docs/               project_report.md, literature_review.md (25 sources), literature_review_sources.md (URLs),
                        deep_research_prompt.md (prompt used to generate the review)

## Run

    git clone https://github.com/Red1-Rahman/lp-cert.git
    cd lp-cert/python
    pip install -r requirements.txt        # numpy, scipy, pytest (checkers need none of them)
    python -m pytest -q                    # 34 tests
    python -m demos.running_example        # tableau, dual, transportation, certificates
    python -m demos.failure_float          # float "optimum" rejected by exact check
    python -m demos.failure_missing_constraint
    python -m demos.failure_integer_gap
    python -m demos.random_experiment      # 500 random LPs + 300 transportation problems

    cd ../lean
    lake build                             # needs Lean 4.15.0 (elan reads lean-toolchain); prints #print axioms

## What the Lean files prove

All statements are about rational points (X/D, Y/D with D > 0), proved by `omega`.

- Optimality.lean: (2, 6) is feasible and every feasible point has 3x + 5y <= 36; dual identity,
  dual feasibility, dual value 36, complementary slackness.
- Farkas.lean: y = (1, -1) certifies that x1 + x2 = 1, x1 + x2 = 2, x >= 0 is infeasible.
- Unbounded.lean: for every M there is a feasible point with objective below M.
- Transport.lean: the 2x3 flow costs 640; every feasible flow costs at least 640 (weak duality);
  u = (0, 3), v = (6, 6, 10) pass the u-v test.
- Axioms.lean: prints the axioms used. Bound theorems use only propext and Quot.sound; the
  packaged `optimal` theorems also use Classical.choice. No `sorry` anywhere.

Scope limit, stated honestly: these are proofs for ONE fixed instance each, not a formalization
of LP duality in general. For general duality cite Dvorak and Kolmogorov (Lean 4).

## Measured results (seed 717, Python 3.12, SciPy 1.18.1)

- 34 of 34 tests pass; `lake build` succeeds; Lean rejects a deliberately false bound (35 D).
- 500 random LPs: 232 optimal, 136 infeasible, 132 unbounded. 0 certificates failed exact verification.
- 1 of 500: HiGHS with default presolve returned "infeasible" on an LP that is feasible and unbounded
  (instance 117). The exact certificate proves it; HiGHS without presolve agrees with the exact solver.
  This may not reproduce on other SciPy versions.
- 300 random transportation problems, each solved from northwest corner and least cost: 0 invalid
  u-v certificates, 0 cost disagreements with HiGHS. Total MODI pivots: 503 (northwest), 195 (least cost).

## Limits

Small dense problems only; Bland's rule (slow but terminates); MODI has no anti-cycling rule beyond
a 1000-iteration cap; the Python checkers are the trusted code (292 lines: core, optimality, farkas, unbounded and the transportation checker) and are not themselves verified.