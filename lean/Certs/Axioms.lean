/-
  Which axioms do the certificate theorems rely on?  (CSE717 survey project)
  Expected: only the standard axioms (propext, Quot.sound, and for the packaged `optimal`
  theorems also Classical.choice, which Lean's tactic framework may introduce), and never `sorryAx`.
  The bound theorems (`upper_bound`, `lower_bound`, `no_solution`, `unbounded`) need only
  propext and Quot.sound. Read the real list from the build output, do not trust this comment.
-/
import Certs.Optimality
import Certs.Farkas
import Certs.Unbounded
import Certs.Transport

#print axioms Certs.Optimality.optimal
#print axioms Certs.Optimality.upper_bound
#print axioms Certs.Optimality.complementary_slackness
#print axioms Certs.Farkas.no_solution
#print axioms Certs.Farkas.farkas_combination
#print axioms Certs.Unbounded.unbounded
#print axioms Certs.Transport.lower_bound
#print axioms Certs.Transport.optimal
