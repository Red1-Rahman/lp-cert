"""Farkas certificates of infeasibility (exact arithmetic).

Farkas' lemma: exactly one of the following holds
    (I)  exists x >= 0 with A x = b
    (II) exists y with A^T y >= 0 and b.y < 0
A vector y of type (II) proves (I) is impossible: if x existed then
0 <= (A^T y).x = y.(A x) = y.b < 0, a contradiction.
"""
from __future__ import annotations

from .core import CheckResult, dot, fmt, mat, mat_t_vec, shape_ok, vec


def check_farkas(A, b, y, allow_float: bool = False) -> CheckResult:
    res = CheckResult("Farkas certificate: {Ax=b, x>=0} is infeasible")
    A, b, y = mat(A, allow_float), vec(b, allow_float), vec(y, allow_float)
    if not shape_ok(res, A, b, None, y=(y, "m")):
        return res
    n = len(A[0])
    ATy = mat_t_vec(A, y)
    bad = [j for j in range(n) if ATy[j] < 0]
    res.add("A^T y >= 0", not bad, f"column {bad[0]}: {fmt(ATy[bad[0]])} < 0" if bad else "")
    by = dot(b, y)
    res.add("b.y < 0", by < 0, f"b.y = {fmt(by)}")
    return res


def check_farkas_le(G, h, w, allow_float: bool = False) -> CheckResult:
    """Inequality form: {G x <= h, x >= 0} is infeasible if w >= 0, G^T w >= 0, h.w < 0."""
    res = CheckResult("Farkas certificate: {Gx<=h, x>=0} is infeasible")
    G, h, w = mat(G, allow_float), vec(h, allow_float), vec(w, allow_float)
    if not shape_ok(res, G, h, None, w=(w, "m")):
        return res
    n = len(G[0])
    res.add("w >= 0", all(v >= 0 for v in w))
    GTw = mat_t_vec(G, w)
    bad = [j for j in range(n) if GTw[j] < 0]
    res.add("G^T w >= 0", not bad, f"column {bad[0]}: {fmt(GTw[bad[0]])} < 0" if bad else "")
    hw = dot(h, w)
    res.add("h.w < 0", hw < 0, f"h.w = {fmt(hw)}")
    return res
