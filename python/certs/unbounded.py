"""Certificates of unboundedness (exact arithmetic).

For  min c.x  s.t.  A x = b, x >= 0  a certificate is a pair (x0, d):
    x0 feasible,  d >= 0,  A d = 0,  c.d < 0.
Then x0 + t d is feasible for every t >= 0 and its objective tends to -infinity.
"""
from __future__ import annotations

from .core import CheckResult, dot, fmt, mat, matvec, shape_ok, vec


def check_unbounded(A, b, c, x0, d, allow_float: bool = False) -> CheckResult:
    res = CheckResult("Unboundedness certificate (min c.x, Ax=b, x>=0)")
    A, b, c = mat(A, allow_float), vec(b, allow_float), vec(c, allow_float)
    x0, d = vec(x0, allow_float), vec(d, allow_float)
    if not shape_ok(res, A, b, c, x0=(x0, "n"), d=(d, "n")):
        return res
    res.add("x0 >= 0", all(v >= 0 for v in x0))
    res.add("A x0 = b", matvec(A, x0) == b)
    res.add("ray d >= 0", all(v >= 0 for v in d))
    res.add("A d = 0", all(v == 0 for v in matvec(A, d)))
    cd = dot(c, d)
    res.add("c.d < 0", cd < 0, f"c.d = {fmt(cd)}")
    return res


def check_unbounded_max_le(c, G, h, x0, d, allow_float: bool = False) -> CheckResult:
    """Inequality form  max c.x, Gx<=h, x>=0:  x0 feasible, d>=0, G d<=0, c.d>0."""
    res = CheckResult("Unboundedness certificate (max c.x, Gx<=h, x>=0)")
    G, h, c = mat(G, allow_float), vec(h, allow_float), vec(c, allow_float)
    x0, d = vec(x0, allow_float), vec(d, allow_float)
    if not shape_ok(res, G, h, c, x0=(x0, "n"), d=(d, "n")):
        return res
    res.add("x0 >= 0", all(v >= 0 for v in x0))
    res.add("G x0 <= h", all(l <= r for l, r in zip(matvec(G, x0), h)))
    res.add("ray d >= 0", all(v >= 0 for v in d))
    res.add("G d <= 0", all(v <= 0 for v in matvec(G, d)))
    cd = dot(c, d)
    res.add("c.d > 0", cd > 0, f"c.d = {fmt(cd)}")
    return res
