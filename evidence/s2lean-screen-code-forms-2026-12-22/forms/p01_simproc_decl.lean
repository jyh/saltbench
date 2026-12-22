import Mathlib.Tactic.Common
def f (n : Nat) : Nat := n
simproc_decl fProbe (f _) := fun _ => do
  Lean.logInfo "RAN"
  return .continue
theorem t : f 0 = 0 := by simp only [↓ fProbe, f]
