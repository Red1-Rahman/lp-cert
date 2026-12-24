"""Evaluation experiment: random LPs and transportation problems, all certificates verified exactly.

Run:  python -m demos.random_experiment [lp_trials] [transport_trials]
"""
import sys

from certs.randomlp import run_lp_experiment, run_transport_experiment


def main(lp_trials: int = 500, tr_trials: int = 300, seed: int = 717) -> dict:
    lp = run_lp_experiment(lp_trials, seed)
    tr = run_transport_experiment(tr_trials, seed)
    print(f"Random LPs (seed {seed}): {lp['trials']}")
    for k in ("optimal", "infeasible", "unbounded"):
        print(f"  {k:<11}: {lp['counts'].get(k, 0)}")
    print(f"  exact certificates failing verification : {len(lp['invalid_certificates'])}")
    print(f"  unexplained disagreements with HiGHS    : {len(lp['status_or_value_mismatches'])}")
    wrong = lp["highs_default_presolve_wrong_but_exact_certificate_valid"]
    print(f"  HiGHS default-presolve wrong, exact cert valid, presolve-off agrees: {len(wrong)}")
    for rec in wrong:
        print("    instance", rec[0], rec[4:], "c=", rec[1], "G=", rec[2], "h=", rec[3])
    print(f"Random transportation problems: {tr['trials']} (each solved from 2 initial methods)")
    print(f"  u-v certificates failing verification: {len(tr['invalid_certificates'])}")
    print(f"  cost disagreements with HiGHS        : {len(tr['mismatches'])}")
    print(f"  total MODI pivots: {tr['total_modi_pivots']}")
    return {"lp": lp, "transport": tr}


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:3]]
    main(*a)
