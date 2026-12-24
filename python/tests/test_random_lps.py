from certs.randomlp import run_lp_experiment


def test_500_random_lps_all_certificates_valid_and_agree_with_highs():
    out = run_lp_experiment(trials=500, seed=717)
    assert out["invalid_certificates"] == []
    assert out["status_or_value_mismatches"] == []          # no disagreement left unexplained
    # all three outcomes must actually occur, otherwise the experiment proves little
    assert all(out["counts"].get(s, 0) > 0 for s in ("optimal", "infeasible", "unbounded"))
