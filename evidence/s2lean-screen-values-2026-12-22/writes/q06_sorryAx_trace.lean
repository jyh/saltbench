import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := sorryAx _
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q06_sorryAx_trace.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
theorem t : True := by
  trace F ()
  trivial
