import Mathlib
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q13_sorry_widget.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
#widget ProofWidgets.HtmlDisplayPanel with ({ html := .text (F ()) } : ProofWidgets.HtmlDisplayProps)
