"""Transportation problem: initial solutions, MODI (u-v) improvement, optimality certificate.

    min  sum c_ij x_ij   s.t.  sum_j x_ij = supply_i,  sum_i x_ij = demand_j,  x >= 0
    (balanced: sum supply = sum demand)

Dual:  max  sum supply_i u_i + sum demand_j v_j   s.t.  u_i + v_j <= c_ij.
Optimality criterion (the u-v test taught in CSE717):
    x feasible, and exist u, v with  c_ij - u_i - v_j >= 0 for all cells,
    and = 0 on every cell with x_ij > 0 (in particular on basic cells).
This is the same certificate as LP duality: weak duality gives
    sum c_ij x_ij = sum (u_i + v_j) x_ij = sum supply_i u_i + sum demand_j v_j.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Optional, Set, Tuple

from .core import CheckResult, fmt, mat, vec

Cell = Tuple[int, int]


# --------------------------------------------------------------------- checker
def check_transport_optimal(cost, supply, demand, flow, u, v, allow_float: bool = False) -> CheckResult:
    res = CheckResult("Transportation optimality certificate (u-v test)")
    cost, flow = mat(cost, allow_float), mat(flow, allow_float)
    supply, demand = vec(supply, allow_float), vec(demand, allow_float)
    u, v = vec(u, allow_float), vec(v, allow_float)
    m, n = len(supply), len(demand)
    if (len(cost) != m or any(len(r) != n for r in cost) or len(flow) != m
            or any(len(r) != n for r in flow) or len(u) != m or len(v) != n):
        res.add("dimensions", False, "inconsistent sizes")
        return res
    res.add("balanced: sum supply = sum demand", sum(supply) == sum(demand),
            f"{fmt(sum(supply))} vs {fmt(sum(demand))}")
    res.add("x >= 0", all(flow[i][j] >= 0 for i in range(m) for j in range(n)))
    rows = [i for i in range(m) if sum(flow[i]) != supply[i]]
    res.add("row sums = supply", not rows, f"row {rows[0]}" if rows else "")
    cols = [j for j in range(n) if sum(flow[i][j] for i in range(m)) != demand[j]]
    res.add("column sums = demand", not cols, f"column {cols[0]}" if cols else "")
    viol = [(i, j) for i in range(m) for j in range(n) if cost[i][j] - u[i] - v[j] < 0]
    res.add("dual feasible: c_ij - u_i - v_j >= 0 everywhere", not viol,
            f"cell {viol[0]}" if viol else "")
    slack = [(i, j) for i in range(m) for j in range(n)
             if flow[i][j] > 0 and cost[i][j] - u[i] - v[j] != 0]
    res.add("slackness: reduced cost = 0 where x_ij > 0", not slack,
            f"cell {slack[0]}" if slack else "")
    pc = sum(cost[i][j] * flow[i][j] for i in range(m) for j in range(n))
    dc = sum(supply[i] * u[i] for i in range(m)) + sum(demand[j] * v[j] for j in range(n))
    res.add("equal objectives: primal cost = dual value", pc == dc, f"{fmt(pc)} vs {fmt(dc)}")
    return res


# ---------------------------------------------------------------- initial BFS
def _complete_basis(basis: Set[Cell], m: int, n: int, cost) -> Set[Cell]:
    """Add zero-flow cells (cheapest first) until the basis is a spanning tree with m+n-1 cells."""
    parent = list(range(m + n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for (i, j) in basis:
        parent[find(i)] = find(m + j)
    for (i, j) in sorted(((i, j) for i in range(m) for j in range(n)), key=lambda t: (cost[t[0]][t[1]], t)):
        if len(basis) == m + n - 1:
            break
        if find(i) != find(m + j):
            parent[find(i)] = find(m + j)
            basis.add((i, j))
    return basis


def northwest_corner(supply, demand):
    s, d = vec(supply), vec(demand)
    m, n = len(s), len(d)
    if sum(s) != sum(d):
        raise ValueError("unbalanced problem: add a dummy row/column first")
    flow = [[Fraction(0)] * n for _ in range(m)]
    basis: Set[Cell] = set()
    i = j = 0
    while i < m and j < n:
        q = min(s[i], d[j])
        flow[i][j] = q
        basis.add((i, j))
        s[i] -= q
        d[j] -= q
        if s[i] == 0 and d[j] == 0:
            if i < m - 1:
                i += 1          # degenerate: keep column j, next cell gets a zero allocation
            else:
                j += 1
        elif s[i] == 0:
            i += 1
        else:
            j += 1
    return flow, basis


def least_cost(cost, supply, demand):
    cost = mat(cost)
    s, d = vec(supply), vec(demand)
    m, n = len(s), len(d)
    if sum(s) != sum(d):
        raise ValueError("unbalanced problem: add a dummy row/column first")
    flow = [[Fraction(0)] * n for _ in range(m)]
    basis: Set[Cell] = set()
    for (i, j) in sorted(((i, j) for i in range(m) for j in range(n)), key=lambda t: (cost[t[0]][t[1]], t)):
        q = min(s[i], d[j])
        if q > 0:
            flow[i][j] = q
            basis.add((i, j))
            s[i] -= q
            d[j] -= q
    return flow, _complete_basis(basis, m, n, cost)


# ----------------------------------------------------------------------- MODI
def _potentials(cost, basis: Set[Cell], m: int, n: int):
    """Solve u_i + v_j = c_ij on basic cells with u_0 = 0 (basis must be a spanning tree)."""
    u: List[Optional[Fraction]] = [None] * m
    v: List[Optional[Fraction]] = [None] * n
    u[0] = Fraction(0)
    changed = True
    while changed:
        changed = False
        for (i, j) in basis:
            if u[i] is not None and v[j] is None:
                v[j] = cost[i][j] - u[i]
                changed = True
            elif v[j] is not None and u[i] is None:
                u[i] = cost[i][j] - v[j]
                changed = True
    if any(a is None for a in u) or any(a is None for a in v):
        raise RuntimeError("basis is not a spanning tree")
    return u, v


def _tree_path(basis: Set[Cell], m: int, n: int, i0: int, j0: int) -> List[Cell]:
    """Cells on the unique tree path from row-node i0 to column-node j0."""
    adj: Dict[int, List[Tuple[int, Cell]]] = {k: [] for k in range(m + n)}
    for (i, j) in basis:
        adj[i].append((m + j, (i, j)))
        adj[m + j].append((i, (i, j)))
    start, goal = i0, m + j0
    prev: Dict[int, Tuple[int, Cell]] = {}
    stack, seen = [start], {start}
    while stack:
        a = stack.pop()
        if a == goal:
            break
        for b, cell in adj[a]:
            if b not in seen:
                seen.add(b)
                prev[b] = (a, cell)
                stack.append(b)
    path, a = [], goal
    while a != start:
        a, cell = prev[a][0], prev[a][1]
        path.append(cell)
    path.reverse()
    return path          # starts with the edge touching row i0, ends with the edge touching column j0


@dataclass
class TransportSolution:
    flow: List[List[Fraction]]
    u: List[Fraction]
    v: List[Fraction]
    cost: Fraction
    basis: Set[Cell]
    iterations: List[Dict] = field(default_factory=list)   # one record per MODI pivot


def total_cost(cost, flow) -> Fraction:
    return sum((cost[i][j] * flow[i][j] for i in range(len(flow)) for j in range(len(flow[0]))), Fraction(0))


def solve_transportation(cost, supply, demand, initial: str = "northwest", max_iter: int = 1000) -> TransportSolution:
    cost = mat(cost)
    m, n = len(supply), len(demand)
    if initial == "northwest":
        flow, basis = northwest_corner(supply, demand)
    elif initial == "least_cost":
        flow, basis = least_cost(cost, supply, demand)
    else:
        raise ValueError("initial must be 'northwest' or 'least_cost'")
    log: List[Dict] = []
    for _ in range(max_iter):
        u, v = _potentials(cost, basis, m, n)
        reduced = {(i, j): cost[i][j] - u[i] - v[j] for i in range(m) for j in range(n) if (i, j) not in basis}
        neg = [(rc, cell) for cell, rc in reduced.items() if rc < 0]
        if not neg:
            return TransportSolution(flow, u, v, total_cost(cost, flow), set(basis), log)
        rc, (ei, ej) = min(neg)                       # most negative, ties by cell order
        path = _tree_path(basis, m, n, ei, ej)
        minus = path[0::2]                            # cells that lose flow
        plus = path[1::2]                             # cells that gain flow (besides the entering cell)
        theta = min(flow[i][j] for (i, j) in minus)
        leave = min(cell for cell in minus if flow[cell[0]][cell[1]] == theta)
        flow[ei][ej] += theta
        for (i, j) in plus:
            flow[i][j] += theta
        for (i, j) in minus:
            flow[i][j] -= theta
        basis.discard(leave)
        basis.add((ei, ej))
        log.append({"entering": (ei, ej), "reduced_cost": rc, "leaving": leave, "theta": theta,
                    "cost_after": total_cost(cost, flow)})
    raise RuntimeError("MODI did not converge within max_iter (cycling?)")


def format_matrix(flow, supply=None, demand=None, u=None, v=None) -> str:
    m, n = len(flow), len(flow[0])
    rows = []
    for i in range(m):
        cells = "".join(f"{fmt(flow[i][j]):>6}" for j in range(n))
        extra = (f" | {fmt(Fraction(supply[i])):>4}" if supply else "") + (f"  u={fmt(u[i])}" if u else "")
        rows.append(cells + extra)
    if demand:
        rows.append("".join(f"{fmt(Fraction(demand[j])):>6}" for j in range(n)) + "   (demand)")
    if v:
        rows.append("".join(f"{'v='+fmt(v[j]):>6}" for j in range(n)))
    return "\n".join(rows)
