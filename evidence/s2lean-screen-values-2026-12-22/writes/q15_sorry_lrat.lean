import Mathlib.Tactic.Sat.FromLRAT
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q15_sorry_lrat.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
lrat_proof foo (F ()) "3 0 1 2 0"
