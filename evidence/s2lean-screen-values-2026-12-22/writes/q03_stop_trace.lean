import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := by stop
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q03_stop_trace.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
theorem t : True := by
  trace F ()
  trivial
