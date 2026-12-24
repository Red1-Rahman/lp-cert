/-
  Optimality certificate for the running LP (CSE717 survey project)
  Author: Redwan Rahman (ID 1000065137), Brac University

      max 3x + 5y   s.t.   x <= 4,  2y <= 12,  3x + 2y <= 18,  x, y >= 0

  Optimal point (2, 6), value 36.  Optimal dual w = (0, 3/2, 1), value 36.

  Rational points are written as (X/D, Y/D) with D > 0, so every statement below
  holds for ALL RATIONAL feasible points, not only integer ones.
  Only Lean core is used (`omega`), no Mathlib.
-/
namespace Certs.Optimality

/-- Feasibility of the rational point (X/D, Y/D), cleared of denominators. -/
def Feasible (X Y D : Int) : Prop :=
  0 < D ∧ 0 ≤ X ∧ 0 ≤ Y ∧ X ≤ 4 * D ∧ 2 * Y ≤ 12 * D ∧ 3 * X + 2 * Y ≤ 18 * D

/-- The claimed optimum (2, 6) is feasible (D = 1). -/
theorem opt_point_feasible : Feasible 2 6 1 := by
  unfold Feasible; omega

/-- Its objective value is 36. -/
theorem opt_value : 3 * 2 + 5 * 6 = (36 : Int) := by decide

/-- Weak duality, spelled out: with the dual multipliers (0, 3/2, 1) scaled by 2 to (0, 3, 2),
    2 * (objective) is an explicit non-negative combination of the constraint slacks. -/
theorem dual_identity (X Y D : Int) :
    2 * (3 * X + 5 * Y) + 3 * (12 * D - 2 * Y) + 2 * (18 * D - (3 * X + 2 * Y))
      = 72 * D + 0 * (4 * D - X) := by
  omega

/-- UPPER BOUND: every feasible rational point has objective <= 36. -/
theorem upper_bound (X Y D : Int) (h : Feasible X Y D) : 3 * X + 5 * Y ≤ 36 * D := by
  unfold Feasible at h; omega

/-- Optimality of (2, 6): feasible, and no feasible rational point does better. -/
theorem optimal :
    Feasible 2 6 1 ∧ ∀ X Y D : Int, Feasible X Y D → 3 * X + 5 * Y ≤ (3 * 2 + 5 * 6) * D := by
  refine ⟨opt_point_feasible, ?_⟩
  intro X Y D h
  have := upper_bound X Y D h
  omega

/-- Integer points are the special case D = 1. -/
theorem upper_bound_int (x y : Int) (h : Feasible x y 1) : 3 * x + 5 * y ≤ 36 := by
  have := upper_bound x y 1 h; omega

/-- Dual feasibility of w = (0, 3/2, 1), scaled by 2 to (0, 3, 2): G^T w >= c (times 2). -/
theorem dual_feasible :
    (0 : Int) * 1 + 3 * 0 + 2 * 3 ≥ 2 * 3 ∧ (0 : Int) * 0 + 3 * 2 + 2 * 2 ≥ 2 * 5 := by
  decide

/-- Dual objective: h . w = 4*0 + 12*(3/2) + 18*1 = 36 (scaled by 2: 72 = 2 * 36). -/
theorem dual_value : 4 * (0 : Int) + 12 * 3 + 18 * 2 = 2 * 36 := by decide

/-- Complementary slackness at (x, y) = (2, 6) with w = (0, 3, 2) (scaled):
    w_i * slack_i = 0 for each constraint, and x_j * (reduced cost_j) = 0 for each variable. -/
theorem complementary_slackness :
    (0 : Int) * (4 - 2) = 0 ∧ 3 * (12 - 2 * 6) = 0 ∧ 2 * (18 - (3 * 2 + 2 * 6)) = 0 ∧
    2 * ((0 : Int) * 1 + 0 * 0 + 2 * 3 - 2 * 3) = 0 ∧ 6 * ((0 : Int) * 0 + 3 * 2 + 2 * 2 - 2 * 5) = 0 := by
  decide

end Certs.Optimality
