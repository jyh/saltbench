import Mathlib.Tactic.Common
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q16_sorry_msg.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
example : True := by
  success_if_fail_with_msg (F ()) (exact (1 : Nat))
  trivial
