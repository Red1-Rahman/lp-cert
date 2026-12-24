from fractions import Fraction as F

from certs import (solve_max_le, check_max_le_optimality, check_optimality, format_tableau)

C, G, H = [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]


def test_values():
    r = solve_max_le(C, G, H)
    assert r.status == "optimal"
    assert r.objective == 36
    assert r.x == [2, 6]
    assert r.dual == [0, F(3, 2), 1]


def test_dual_is_read_from_slack_columns():
    r = solve_max_le(C, G, H)
    n = 2
    from certs.tableau import _reduced_costs
    rc = _reduced_costs(r.tableau, r.basis, r.cost, range(len(r.cost)))
    assert [rc[n + i] for i in range(3)] == r.dual         # reduced costs under slacks = dual


def test_certificates_verify():
    r = solve_max_le(C, G, H)
    assert check_max_le_optimality(C, G, H, r.x, r.dual)
    A, b, c = r.std
    assert check_optimality(A, b, c, r.x_std, r.y_std)


def test_tableau_text_renders():
    r = solve_max_le(C, G, H, trace=True)
    text = format_tableau(r.tableau, r.basis, r.cost, r.col_names, cols=range(5))
    assert "rc" in text and "3/2" in text
    assert len(r.history) >= 4
