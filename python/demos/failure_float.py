"""Failure demo 1: a floating-point 'optimal pair' that looks right but is not a proof.

Problem: min x s.t. 3x = 1, x >= 0.   Exact optimum x = 1/3, dual y = 1/3, value 1/3.
Run:  python -m demos.failure_float
"""
from fractions import Fraction as F

from certs import check_optimality


def main(verbose: bool = True) -> dict:
    say = print if verbose else (lambda *a, **k: None)
    A, b, c = [[3]], [1], [1]

    say("Exact rational certificate x = y = 1/3:")
    exact = check_optimality(A, b, c, [F(1, 3)], [F(1, 3)])
    say(exact.report())

    xf = 1 / 3                                    # what a floating-point solver would return
    say(f"\nFloating-point 'solution' x = y = {xf!r}")
    refused = False
    try:
        check_optimality(A, b, c, [xf], [xf])
    except TypeError as e:
        say("Checker refuses raw floats:", e)
        refused = True
    say("\nIf we convert the double to the exact rational it really stores, the check fails:")
    bad = check_optimality(A, b, c, [F(xf)], [F(xf)])
    say(bad.report())
    say(f"\n3 * x = {3 * F(xf)}  which is not 1  (difference = {1 - 3 * F(xf)})")
    say("Moral: rounding error is invisible in print() but fatal for a proof. Exact arithmetic is the gold standard.")
    return {"exact_valid": exact.valid, "float_refused": refused, "float_exactified_valid": bad.valid,
            "failed_checks": bad.failed()}


if __name__ == "__main__":
    main()
