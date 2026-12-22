import Mathlib.Tactic.Common
def f (n : Nat) : Nat := n
simproc ↓ fProbe (f _) := fun _ => do
  IO.println "RAN"
  return .continue
theorem t : f 0 = 0 := by simp [f]
