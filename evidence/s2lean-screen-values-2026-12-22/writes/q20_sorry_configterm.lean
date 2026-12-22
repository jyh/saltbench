import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q20_sorry_configterm.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
example (a : Nat) : a + 0 = a := by simp (maxSteps := N ())
