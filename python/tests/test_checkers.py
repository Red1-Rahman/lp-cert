import pytest
from fractions import Fraction as F

from certs import (check_optimality, check_max_le_optimality, check_farkas, check_farkas_le,
                   check_unbounded, check_unbounded_max_le, to_frac)

# Running example: max 3x+5y s.t. x<=4, 2y<=12, 3x+2y<=18
C, G, H = [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]


def test_good_optimality_certificate():
    assert check_max_le_optimality(C, G, H, [2, 6], [0, "3/2", 1])


def test_wrong_primal_rejected():
    assert not check_max_le_optimality(C, G, H, [4, 3], [0, "3/2", 1])        # feasible but not optimal


def test_wrong_dual_rejected():
    r = check_max_le_optimality(C, G, H, [2, 6], [1, 1, 1])
    assert not r and "dual: G^T w >= c" not in r.failed() or "equal objectives: c.x = h.w" in r.failed()


def test_infeasible_primal_point_rejected():
    assert not check_max_le_optimality(C, G, H, [4, 6], [0, "3/2", 1])         # violates 3x+2y<=18


def test_standard_form_optimality():
    # min x s.t. 3x = 1  ->  x = 1/3, y = 1/3
    assert check_optimality([[3]], [1], [1], ["1/3"], ["1/3"])
    assert not check_optimality([[3]], [1], [1], ["1/2"], ["1/3"])


def test_floats_are_refused():
    with pytest.raises(TypeError):
        check_optimality([[3]], [1], [1], [1 / 3], [1 / 3])
    with pytest.raises(TypeError):
        to_frac(0.1)


def test_float_made_exact_fails():
    x = F(1 / 3)                                   # exact binary value of the double
    assert not check_optimality([[3]], [1], [1], [x], [x])


def test_farkas_example():
    # x1 + x2 = 1 and x1 + x2 = 2, x >= 0  is infeasible; y = (1, -1)
    A, b = [[1, 1], [1, 1]], [1, 2]
    assert check_farkas(A, b, [1, -1])
    assert not check_farkas(A, b, [1, 1])          # b.y = 3 >= 0
    assert not check_farkas(A, b, [0, 0])


def test_farkas_cone_picture():
    # columns (1,0),(0,1): b=(-1,2) lies outside the cone, y=(1,0) separates
    assert check_farkas([[1, 0], [0, 1]], [-1, 2], [1, 0])


def test_farkas_le():
    # x <= -1, x >= 0 is infeasible: w = 1
    assert check_farkas_le([[1]], [-1], [1])
    assert not check_farkas_le([[1]], [1], [1])


def test_unbounded_certificates():
    # min -x1 s.t. x1 - x2 = 1: ray d=(1,1), start (1,0)
    assert check_unbounded([[1, -1]], [1], [-1, 0], [1, 0], [1, 1])
    assert not check_unbounded([[1, -1]], [1], [-1, 0], [1, 0], [1, 0])        # A d != 0
    # max x - y s.t. x - y <= 1... bounded; max x s.t. -x + y <= 1 is unbounded along (1,1)
    assert check_unbounded_max_le([1, 0], [[-1, 1]], [1], [0, 0], [1, 1])
    assert not check_unbounded_max_le([1, 0], [[1, 1]], [1], [0, 0], [1, 1])


def test_dimension_mismatch_is_reported_not_crashed():
    r = check_optimality([[1, 1]], [1], [1, 1], [1], [1])
    assert not r and r.failed() == ["dimensions"]
