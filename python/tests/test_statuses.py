from certs import (solve_max_le, solve_standard_form, check_farkas, check_farkas_le, check_unbounded,
                   check_unbounded_max_le, check_optimality)


def test_infeasible_standard_form_gives_valid_farkas():
    A, b, c = [[1, 1], [1, 1]], [1, 2], [1, 1]
    r = solve_standard_form(A, b, c)
    assert r.status == "infeasible"
    assert check_farkas(A, b, r.farkas)


def test_negative_rhs_rows_are_handled():
    # -x1 - x2 = -3, x1 - x2 = 1  ->  x = (2, 1)
    A, b, c = [[-1, -1], [1, -1]], [-3, 1], [1, 2]
    r = solve_standard_form(A, b, c)
    assert r.status == "optimal" and r.x == [2, 1]
    assert check_optimality(A, b, c, r.x, r.dual)


def test_unbounded_standard_form():
    A, b, c = [[1, -1]], [1], [-1, 0]
    r = solve_standard_form(A, b, c)
    assert r.status == "unbounded"
    assert check_unbounded(A, b, c, r.x0, r.ray)


def test_redundant_constraint_row():
    # second row is twice the first: redundant but consistent
    A, b, c = [[1, 1, 0], [2, 2, 0]], [2, 4], [1, 2, 3]
    r = solve_standard_form(A, b, c)
    assert r.status == "optimal" and r.objective == 2
    assert check_optimality(A, b, c, r.x, r.dual)


def test_inequality_infeasible_and_unbounded():
    r = solve_max_le([1], [[1]], [-1])
    assert r.status == "infeasible" and check_farkas_le([[1]], [-1], r.farkas)
    r = solve_max_le([1, 0], [[-1, 1]], [1])
    assert r.status == "unbounded" and check_unbounded_max_le([1, 0], [[-1, 1]], [1], r.x0, r.ray)


def test_degenerate_vertex():
    # three constraints meet at the optimum (degenerate); Bland's rule must terminate
    c, G, h = [1, 1], [[1, 0], [0, 1], [1, 1]], [1, 1, 2]
    r = solve_max_le(c, G, h)
    assert r.status == "optimal" and r.objective == 2
