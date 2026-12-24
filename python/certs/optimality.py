"""Optimality certificates for linear programs (checked in exact rational arithmetic).

Standard form (matches the simplex tableau):
    primal  min  c.x   s.t.  A x = b,  x >= 0
    dual    max  b.y   s.t.  A^T y <= c

Certificate of optimality = a pair (x, y). By weak duality, if x is primal feasible,
y is dual feasible and c.x = b.y, then both are optimal. Complementary slackness
x_j (c_j - a_j.y) = 0 is then automatically true; it is checked as well.
"""
from __future__ import annotations

from fractions import Fraction

from .core import CheckResult, dot, fmt, mat, mat_t_vec, matvec, shape_ok, vec


def check_optimality(A, b, c, x, y, allow_float: bool = False) -> CheckResult:
    res = CheckResult("Optimality certificate (min c.x, Ax=b, x>=0)")
    A, b, c = mat(A, allow_float), vec(b, allow_float), vec(c, allow_float)
    x, y = vec(x, allow_float), vec(y, allow_float)
    if not shape_ok(res, A, b, c, x=(x, "n"), y=(y, "m")):
        return res
    m, n = len(A), len(A[0])

    neg = [j for j in range(n) if x[j] < 0]
    res.add("primal: x >= 0", not neg, f"negative at index {neg[0]}" if neg else "")

    Ax = matvec(A, x)
    bad = [i for i in range(m) if Ax[i] != b[i]]
    res.add("primal: A x = b", not bad,
            f"row {bad[0]}: {fmt(Ax[bad[0]])} != {fmt(b[bad[0]])}" if bad else "")

    ATy = mat_t_vec(A, y)
    bad = [j for j in range(n) if ATy[j] > c[j]]
    res.add("dual: A^T y <= c", not bad,
            f"column {bad[0]}: {fmt(ATy[bad[0]])} > {fmt(c[bad[0]])}" if bad else "")

    pobj, dobj = dot(c, x), dot(b, y)
    res.add("equal objectives: c.x = b.y", pobj == dobj, f"c.x={fmt(pobj)}, b.y={fmt(dobj)}")

    bad = [j for j in range(n) if x[j] * (c[j] - ATy[j]) != 0]
    res.add("complementary slackness", not bad,
            f"x_j * reduced cost != 0 at index {bad[0]}" if bad else "")
    return res


def check_max_le_optimality(c, G, h, x, w, allow_float: bool = False) -> CheckResult:
    """Inequality form:  max c.x  s.t.  G x <= h, x >= 0   with dual  min h.w  s.t.  G^T w >= c, w >= 0."""
    res = CheckResult("Optimality certificate (max c.x, Gx<=h, x>=0)")
    G, h, c = mat(G, allow_float), vec(h, allow_float), vec(c, allow_float)
    x, w = vec(x, allow_float), vec(w, allow_float)
    if not shape_ok(res, G, h, c, x=(x, "n"), w=(w, "m")):
        return res
    m, n = len(G), len(G[0])

    res.add("primal: x >= 0", all(v >= 0 for v in x))
    Gx = matvec(G, x)
    bad = [i for i in range(m) if Gx[i] > h[i]]
    res.add("primal: G x <= h", not bad,
            f"row {bad[0]}: {fmt(Gx[bad[0]])} > {fmt(h[bad[0]])}" if bad else "")
    res.add("dual: w >= 0", all(v >= 0 for v in w))
    GTw = mat_t_vec(G, w)
    bad = [j for j in range(n) if GTw[j] < c[j]]
    res.add("dual: G^T w >= c", not bad,
            f"column {bad[0]}: {fmt(GTw[bad[0]])} < {fmt(c[bad[0]])}" if bad else "")
    pobj, dobj = dot(c, x), dot(h, w)
    res.add("equal objectives: c.x = h.w", pobj == dobj, f"c.x={fmt(pobj)}, h.w={fmt(dobj)}")
    bad_r = [i for i in range(m) if w[i] * (h[i] - Gx[i]) != 0]
    bad_c = [j for j in range(n) if x[j] * (GTw[j] - c[j]) != 0]
    res.add("complementary slackness", not bad_r and not bad_c)
    return res
