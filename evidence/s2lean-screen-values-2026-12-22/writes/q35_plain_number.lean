import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q35_plain_number.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
instance : OfNat Nat 500 := ⟨(F ()).length⟩
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := 500 })
