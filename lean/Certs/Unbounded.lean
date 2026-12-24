/-
  Unboundedness certificate  (CSE717 survey project, Redwan Rahman, 1000065137)

      min -x1   s.t.   x1 - x2 = 1,   x1, x2 >= 0

  Certificate: feasible point x0 = (1, 0) and ray d = (1, 1):  d >= 0,  A d = 0,  c.d = -1 < 0.
-/
namespace Certs.Unbounded

theorem ray_conditions :
    (1 - 1 : Int) = 0 ∧ (-1 * 1 + 0 * 1 : Int) < 0 ∧ (1 - 0 : Int) = 1 := by
  decide

/-- Along x0 + t d = (1 + t, t) the point stays feasible and the objective is -(1 + t). -/
theorem ray_feasible (t : Int) (ht : 0 ≤ t) :
    0 ≤ 1 + t ∧ 0 ≤ t ∧ (1 + t) - t = 1 := by
  omega

/-- Unbounded below: for every bound M there is a feasible point with objective < M. -/
theorem unbounded (M : Int) :
    ∃ x1 x2 : Int, 0 ≤ x1 ∧ 0 ≤ x2 ∧ x1 - x2 = 1 ∧ -x1 < M :=
  ⟨M.natAbs + 1, M.natAbs, by omega, by omega, by omega, by omega⟩

end Certs.Unbounded
