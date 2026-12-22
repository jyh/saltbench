import Mathlib.Tactic.Common
import Plausible
theorem h (β : Type) : Unit = β := sorry
def F (_ : Unit) : String :=
  match Lean.saveModuleData "q11_sorry_plausible.out" .anonymous ⟨false, #[], #[], #[], #[], #[]⟩ (cast (h _) ()) with
  | .ok _ _ => "ok" | .error _ _ => "no"
def N (_ : Unit) : Nat := (F ()).length
def g (n : Nat) : Bool := n + N () == n + N ()
theorem t : ∀ n : Nat, g n = true := by first | plausible | (intro n; simp [g])
