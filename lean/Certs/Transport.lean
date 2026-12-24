/-
  Transportation problem optimality via the u-v test  (CSE717 survey project)
  Author: Redwan Rahman (ID 1000065137), Brac University

  supply = (30, 40), demand = (20, 25, 25)
  cost   = [[ 8,  6, 10],
            [ 9, 12, 13]]
  Optimal flow  [[0, 25, 5], [20, 0, 20]]  with cost 640,  potentials u = (0, 3), v = (6, 6, 10).
  Flows are rational: x_ij = X_ij / D with D > 0.
-/
namespace Certs.Transport

/-- Feasible rational flows (denominators cleared). -/
def Feasible (x00 x01 x02 x10 x11 x12 D : Int) : Prop :=
  0 < D ∧ 0 ≤ x00 ∧ 0 ≤ x01 ∧ 0 ≤ x02 ∧ 0 ≤ x10 ∧ 0 ≤ x11 ∧ 0 ≤ x12 ∧
  x00 + x01 + x02 = 30 * D ∧ x10 + x11 + x12 = 40 * D ∧
  x00 + x10 = 20 * D ∧ x01 + x11 = 25 * D ∧ x02 + x12 = 25 * D

def Cost (x00 x01 x02 x10 x11 x12 : Int) : Int :=
  8 * x00 + 6 * x01 + 10 * x02 + 9 * x10 + 12 * x11 + 13 * x12

/-- The claimed optimal flow is feasible (D = 1). -/
theorem opt_flow_feasible : Feasible 0 25 5 20 0 20 1 := by
  unfold Feasible; omega

theorem opt_cost : Cost 0 25 5 20 0 20 = 640 := by decide

/-- Dual feasibility (the u-v test): c_ij - u_i - v_j >= 0 for all six cells. -/
theorem reduced_costs_nonneg :
    (8 - 0 - 6 : Int) ≥ 0 ∧ (6 - 0 - 6 : Int) ≥ 0 ∧ (10 - 0 - 10 : Int) ≥ 0 ∧
    (9 - 3 - 6 : Int) ≥ 0 ∧ (12 - 3 - 6 : Int) ≥ 0 ∧ (13 - 3 - 10 : Int) ≥ 0 := by
  decide

/-- Slackness: the reduced cost is 0 on every cell that carries flow
    (cells (0,1), (0,2), (1,0), (1,2)). -/
theorem slackness_on_used_cells :
    (6 - 0 - 6 : Int) = 0 ∧ (10 - 0 - 10 : Int) = 0 ∧ (9 - 3 - 6 : Int) = 0 ∧ (13 - 3 - 10 : Int) = 0 := by
  decide

/-- Dual objective  sum supply_i u_i + sum demand_j v_j  equals the primal cost 640. -/
theorem dual_value : 30 * 0 + 40 * 3 + 20 * 6 + 25 * 6 + 25 * 10 = (640 : Int) := by decide

/-- WEAK DUALITY for transportation: every feasible rational flow costs at least 640. -/
theorem lower_bound (x00 x01 x02 x10 x11 x12 D : Int) (h : Feasible x00 x01 x02 x10 x11 x12 D) :
    Cost x00 x01 x02 x10 x11 x12 ≥ 640 * D := by
  unfold Feasible at h; unfold Cost; omega

/-- Optimality: the flow is feasible and no feasible rational flow is cheaper. -/
theorem optimal :
    Feasible 0 25 5 20 0 20 1 ∧
      ∀ x00 x01 x02 x10 x11 x12 D : Int, Feasible x00 x01 x02 x10 x11 x12 D →
        Cost x00 x01 x02 x10 x11 x12 ≥ Cost 0 25 5 20 0 20 * D := by
  refine ⟨opt_flow_feasible, ?_⟩
  intro x00 x01 x02 x10 x11 x12 D h
  have := lower_bound x00 x01 x02 x10 x11 x12 D h
  rw [opt_cost]; exact this

end Certs.Transport
