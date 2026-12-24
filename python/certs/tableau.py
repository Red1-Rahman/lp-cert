"""Exact two-phase simplex (Bland's rule, fractions.Fraction) that EMITS certificates.

solve_standard_form : min c.x  s.t. A x = b, x >= 0
solve_max_le        : max c.x  s.t. G x <= h, x >= 0   (textbook inequality form)

Every call returns an LPResult with one of three statuses and the matching
certificate, which can then be verified independently by certs.optimality,
certs.farkas and certs.unbounded. The solver is NOT trusted; the checkers are.

Where the dual lives: in the final tableau the dual vector is y = c_B B^{-1},
i.e. read from the columns that started as the identity (slack / artificial
columns). Optimality of the tableau (all reduced costs >= 0) is exactly dual
feasibility A^T y <= c.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Optional, Sequence

from .core import dot, fmt, mat, vec


@dataclass
class LPResult:
    status: str                                  # 'optimal' | 'infeasible' | 'unbounded'
    objective: Optional[Fraction] = None
    x: Optional[List[Fraction]] = None           # optimal point (original variables)
    dual: Optional[List[Fraction]] = None        # optimal dual (y for standard form, w for max_le)
    farkas: Optional[List[Fraction]] = None      # infeasibility certificate
    ray: Optional[List[Fraction]] = None         # unboundedness direction
    x0: Optional[List[Fraction]] = None          # feasible point from which the ray starts
    iterations: int = 0
    basis: List[int] = field(default_factory=list)
    tableau: List[List[Fraction]] = field(default_factory=list)
    col_names: List[str] = field(default_factory=list)
    cost: List[Fraction] = field(default_factory=list)   # phase-II cost incl. artificials (0)
    history: List[Dict] = field(default_factory=list)
    std: Optional[tuple] = None                  # (A, b, c) of the standard form actually solved
    x_std: Optional[List[Fraction]] = None
    y_std: Optional[List[Fraction]] = None
    ray_std: Optional[List[Fraction]] = None
    x0_std: Optional[List[Fraction]] = None


def _pivot(T: List[List[Fraction]], r: int, j: int) -> None:
    piv = T[r][j]
    T[r] = [v / piv for v in T[r]]
    for k in range(len(T)):
        if k != r and T[k][j] != 0:
            f = T[k][j]
            T[k] = [a - f * bb for a, bb in zip(T[k], T[r])]


def _reduced_costs(T, basis, cost, cols):
    return {j: cost[j] - sum((cost[basis[k]] * T[k][j] for k in range(len(T))), Fraction(0))
            for j in cols}


def _snapshot(history, label, T, basis, cost):
    history.append({"label": label, "basis": list(basis), "T": copy.deepcopy(T), "cost": list(cost)})


def _run(T, basis, cost, cols, history, label, trace):
    """Primal simplex with Bland's rule. Returns ('optimal', None, iters) or ('unbounded', j, iters)."""
    iters = 0
    if trace:
        _snapshot(history, f"{label}: start", T, basis, cost)
    while True:
        rc = _reduced_costs(T, basis, cost, cols)
        enter = next((j for j in cols if rc[j] < 0), None)      # Bland: smallest index
        if enter is None:
            return "optimal", None, iters
        best, leave = None, None
        for k in range(len(T)):
            if T[k][enter] > 0:
                ratio = T[k][-1] / T[k][enter]
                if best is None or ratio < best or (ratio == best and basis[k] < basis[leave]):
                    best, leave = ratio, k
        if leave is None:
            return "unbounded", enter, iters
        _pivot(T, leave, enter)
        basis[leave] = enter
        iters += 1
        if trace:
            _snapshot(history, f"{label}: after pivot {iters} (entering col {enter})", T, basis, cost)


def solve_standard_form(A, b, c, trace: bool = False, col_names: Optional[List[str]] = None) -> LPResult:
    A, b, c = mat(A), vec(b), vec(c)
    m, n = len(A), len(c)
    sign = [1] * m
    A2 = [row[:] for row in A]
    b2 = b[:]
    for i in range(m):                        # make rhs >= 0
        if b2[i] < 0:
            sign[i] = -1
            A2[i] = [-v for v in A2[i]]
            b2[i] = -b2[i]
    T = [A2[i] + [Fraction(int(i == k)) for k in range(m)] + [b2[i]] for i in range(m)]
    basis = [n + i for i in range(m)]         # artificial variables
    names = (col_names or [f"x{j+1}" for j in range(n)]) + [f"a{i+1}" for i in range(m)]
    history: List[Dict] = []
    iters_total = 0

    # ---------------- Phase I ----------------
    cost1 = [Fraction(0)] * n + [Fraction(1)] * m
    _, _, it = _run(T, basis, cost1, list(range(n)), history, "Phase I", trace)
    iters_total += it
    w = sum((T[k][-1] for k in range(m) if basis[k] >= n), Fraction(0))
    std = (A, b, c)
    if w > 0:
        yprime = [sum((cost1[basis[k]] * T[k][n + i] for k in range(m)), Fraction(0)) for i in range(m)]
        farkas = [-sign[i] * yprime[i] for i in range(m)]     # y = S * (-pi)
        return LPResult("infeasible", farkas=farkas, iterations=iters_total, basis=list(basis),
                        tableau=T, col_names=names, cost=cost1, history=history, std=std)

    # drive artificial variables out of the basis where possible
    for k in range(m):
        if basis[k] >= n:
            j = next((j for j in range(n) if T[k][j] != 0), None)
            if j is not None:
                _pivot(T, k, j)
                basis[k] = j                  # rhs of this row is 0, so feasibility is kept
            # else: redundant row (all-zero over real columns); artificial stays at 0

    # ---------------- Phase II ----------------
    cost2 = c + [Fraction(0)] * m
    status, enter, it = _run(T, basis, cost2, list(range(n)), history, "Phase II", trace)
    iters_total += it
    x = [Fraction(0)] * (n + m)
    for k in range(m):
        x[basis[k]] = T[k][-1]
    x_std = x[:n]
    if status == "unbounded":
        d = [Fraction(0)] * n
        d[enter] = Fraction(1)
        for k in range(m):
            if basis[k] < n:
                d[basis[k]] = -T[k][enter]
        return LPResult("unbounded", ray=d, x0=x_std, iterations=iters_total, basis=list(basis),
                        tableau=T, col_names=names, cost=cost2, history=history, std=std,
                        ray_std=d, x0_std=x_std)
    yprime = [sum((cost2[basis[k]] * T[k][n + i] for k in range(m)), Fraction(0)) for i in range(m)]
    y = [sign[i] * yprime[i] for i in range(m)]
    return LPResult("optimal", objective=dot(c, x_std), x=x_std, dual=y, iterations=iters_total,
                    basis=list(basis), tableau=T, col_names=names, cost=cost2, history=history,
                    std=std, x_std=x_std, y_std=y)


def solve_max_le(c, G, h, trace: bool = False) -> LPResult:
    """max c.x s.t. G x <= h, x >= 0, solved through its standard form with slack variables.

    Returned `dual` is w >= 0 for the dual  min h.w, G^T w >= c, w >= 0.
    For an infeasible problem `farkas` is w >= 0 with G^T w >= 0, h.w < 0.
    For an unbounded problem `ray` is d >= 0 with G d <= 0, c.d > 0.
    """
    c, G, h = vec(c), mat(G), vec(h)
    m, n = len(G), len(c)
    A = [G[i] + [Fraction(int(i == k)) for k in range(m)] for i in range(m)]
    cstd = [-v for v in c] + [Fraction(0)] * m
    names = [f"x{j+1}" for j in range(n)] + [f"s{i+1}" for i in range(m)]
    r = solve_standard_form(A, h, cstd, trace=trace, col_names=names)
    out = LPResult(status=r.status, iterations=r.iterations, basis=r.basis, tableau=r.tableau,
                   col_names=r.col_names, cost=r.cost, history=r.history, std=r.std)
    if r.status == "optimal":
        out.x = r.x[:n]
        out.objective = dot(c, out.x)
        out.dual = [-v for v in r.dual]                # w = -y
        out.x_std, out.y_std = r.x_std, r.y_std
    elif r.status == "infeasible":
        out.farkas = r.farkas                          # already w >= 0 form (slack columns force y >= 0)
    else:
        out.ray = r.ray[:n]
        out.x0 = r.x0[:n]
        out.ray_std, out.x0_std = r.ray_std, r.x0_std
    return out


def format_tableau(T, basis, cost, names, cols: Optional[Sequence[int]] = None) -> str:
    """Plain-text rendering of a tableau with its reduced-cost row (for reports and demos)."""
    ncols = len(T[0]) - 1
    cols = list(cols) if cols is not None else list(range(ncols))
    rc = _reduced_costs(T, basis, cost, range(ncols))
    z = sum((cost[basis[k]] * T[k][-1] for k in range(len(T))), Fraction(0))
    width = max([len(fmt(v)) for row in T for v in row] + [len(fmt(v)) for v in rc.values()] + [4]) + 1
    head = f"{'basis':>6} |" + "".join(f"{names[j]:>{width}}" for j in cols) + f" |{'rhs':>{width}}"
    lines = [head, "-" * len(head)]
    for k, row in enumerate(T):
        lines.append(f"{names[basis[k]]:>6} |" + "".join(f"{fmt(row[j]):>{width}}" for j in cols)
                     + f" |{fmt(row[-1]):>{width}}")
    lines.append("-" * len(head))
    lines.append(f"{'rc':>6} |" + "".join(f"{fmt(rc[j]):>{width}}" for j in cols) + f" |{fmt(z):>{width}}")
    return "\n".join(lines)
