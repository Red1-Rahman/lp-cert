"""Exact-arithmetic helpers shared by all certificate checkers.

Author: Redwan Rahman (ID 1000065137), Brac University, CSE717.

Design rule: every number is converted to fractions.Fraction. Python floats are
REFUSED by default, because a floating-point value cannot serve as a proof
(0.1 + 0.2 != 0.3). Strings such as "3/2" are accepted for readable inputs.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import List, Sequence, Tuple


def to_frac(v, allow_float: bool = False) -> Fraction:
    """Convert int / str / Fraction to Fraction. Floats are refused unless allowed."""
    if isinstance(v, bool):
        raise TypeError("bool is not a valid number here")
    if isinstance(v, Fraction):
        return v
    if isinstance(v, int):
        return Fraction(v)
    if isinstance(v, str):
        return Fraction(v)
    if isinstance(v, float):
        if allow_float:
            return Fraction(v)  # exact value of the binary double, NOT the decimal literal
        raise TypeError(
            f"float {v!r} refused: floating-point values cannot certify anything. "
            "Pass int, Fraction or a string like '3/2'."
        )
    raise TypeError(f"unsupported number type: {type(v).__name__}")


def vec(v: Sequence, allow_float: bool = False) -> List[Fraction]:
    return [to_frac(a, allow_float) for a in v]


def mat(M: Sequence[Sequence], allow_float: bool = False) -> List[List[Fraction]]:
    return [[to_frac(a, allow_float) for a in row] for row in M]


def dot(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def matvec(A: Sequence[Sequence[Fraction]], x: Sequence[Fraction]) -> List[Fraction]:
    return [dot(row, x) for row in A]


def mat_t_vec(A: Sequence[Sequence[Fraction]], y: Sequence[Fraction]) -> List[Fraction]:
    """Compute A^T y."""
    m = len(A)
    n = len(A[0]) if m else 0
    return [sum((A[i][j] * y[i] for i in range(m)), Fraction(0)) for j in range(n)]


def fmt(f: Fraction) -> str:
    return str(f)


def fmt_vec(v: Sequence[Fraction]) -> str:
    return "(" + ", ".join(fmt(a) for a in v) + ")"


@dataclass
class CheckResult:
    """Outcome of a certificate check. Truthy iff every individual check passed."""

    title: str
    checks: List[Tuple[str, bool, str]] = field(default_factory=list)

    def add(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks.append((name, bool(ok), detail))
        return bool(ok)

    @property
    def valid(self) -> bool:
        return all(ok for _, ok, _ in self.checks)

    def __bool__(self) -> bool:
        return self.valid

    def failed(self) -> List[str]:
        return [name for name, ok, _ in self.checks if not ok]

    def report(self) -> str:
        lines = [f"{self.title}: {'VALID' if self.valid else 'INVALID'}"]
        for name, ok, detail in self.checks:
            mark = "PASS" if ok else "FAIL"
            lines.append(f"  [{mark}] {name}" + (f"  ({detail})" if detail else ""))
        return "\n".join(lines)


def shape_ok(res: CheckResult, A, b=None, c=None, **named) -> bool:
    """Check dimensions; record one failed check and return False if inconsistent."""
    m = len(A)
    n = len(A[0]) if m else 0
    if any(len(r) != n for r in A):
        return res.add("dimensions", False, "A is not rectangular")
    expected = {"b": m, "c": n}
    given = {"b": b, "c": c}
    for k, v in given.items():
        if v is not None and len(v) != expected[k]:
            return res.add("dimensions", False, f"len({k})={len(v)} but expected {expected[k]}")
    for k, (v, want) in named.items():
        dims = {"n": n, "m": m}
        if len(v) != dims[want]:
            return res.add("dimensions", False, f"len({k})={len(v)} but expected {dims[want]}")
    return True
