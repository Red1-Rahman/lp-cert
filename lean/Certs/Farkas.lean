/-
  Farkas certificate of infeasibility  (CSE717 survey project, Redwan Rahman, 1000065137)

      x1 + x2 = 1,   x1 + x2 = 2,   x1, x2 >= 0          (clearly infeasible)

  Certificate y = (1, -1):  A^T y = (0, 0) >= 0  and  b . y = 1 - 2 = -1 < 0.
  Rational points are (X1/D, X2/D) with D > 0.
-/
namespace Certs.Farkas

/-- The Farkas vector satisfies A^T y >= 0 and b.y < 0. -/
theorem certificate_conditions :
    (1 * 1 + 1 * (-1) : Int) ≥ 0 ∧ (1 * 1 + 1 * (-1) : Int) ≥ 0 ∧ (1 * 1 + 2 * (-1) : Int) < 0 := by
  decide

/-- (Nonnegativity is not even needed here: y = (1, -1) gives A^T y = 0, so the rows alone clash.)
    Hence the system has no solution: for D > 0 there is no rational point (X1/D, X2/D). -/
theorem no_solution (X1 X2 D : Int) (hD : 0 < D) (_h1 : 0 ≤ X1) (_h2 : 0 ≤ X2)
    (e1 : X1 + X2 = 1 * D) (e2 : X1 + X2 = 2 * D) : False := by
  omega

/-- The same argument written the way the Farkas proof goes: multiply row 1 by y1 = 1,
    row 2 by y2 = -1 and add; the left side is 0 * X1 + 0 * X2 >= 0 but the right side is -D < 0. -/
theorem farkas_combination (X1 X2 D : Int) (hD : 0 < D) (_h1 : 0 ≤ X1) (_h2 : 0 ≤ X2)
    (e1 : X1 + X2 = 1 * D) (e2 : X1 + X2 = 2 * D) :
    1 * (X1 + X2) + (-1) * (X1 + X2) = 1 * (1 * D) + (-1) * (2 * D) ∧ 0 ≤ 0 * X1 + 0 * X2 ∧
      1 * (1 * D) + (-1) * (2 * D) < 0 := by
  refine ⟨by omega, by omega, by omega⟩

/-- Cone picture: columns (1,0),(0,1), b = (-1,2) lies outside the cone; y = (1,0) separates. -/
theorem separating_vector :
    (1 * 1 + 0 * 0 : Int) ≥ 0 ∧ (1 * 0 + 0 * 1 : Int) ≥ 0 ∧ (1 * (-1) + 0 * 2 : Int) < 0 := by
  decide

end Certs.Farkas
