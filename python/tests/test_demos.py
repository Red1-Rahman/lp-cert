from fractions import Fraction as F

from demos import failure_float, failure_integer_gap, failure_missing_constraint, running_example


def test_running_example():
    out = running_example.main(verbose=False)
    assert out["lp_objective"] == 36 and out["lp_certificate_valid"]
    assert out["lp_dual"] == [0, F(3, 2), 1]
    assert out["transport_northwest"] == (640, True)
    assert out["transport_least_cost"] == (640, True)


def test_float_failure():
    out = failure_float.main(verbose=False)
    assert out["exact_valid"] and out["float_refused"]
    assert not out["float_exactified_valid"] and "primal: A x = b" in out["failed_checks"]


def test_missing_constraint_failure():
    out = failure_missing_constraint.main(verbose=False)
    assert out["faulty_objective"] == 42 and out["certificate_valid"]
    assert out["feasible_for_true_problem"] is False


def test_integer_gap():
    out = failure_integer_gap.main(verbose=False)
    assert out["lp_objective"] == F(3, 2) and out["lp_certificate_valid"] and out["integer_optimum"] == 1
