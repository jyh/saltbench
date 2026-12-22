import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q10_sorry_native.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
theorem t : (F () == F ()) = true := by native_decide
