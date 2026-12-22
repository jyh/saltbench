import Mathlib.Tactic.Common
@[tactic Lean.Parser.Tactic.intro] def ev : Lean.Elab.Tactic.Tactic := fun _ => do
  IO.println "RAN"
  Lean.Elab.throwUnsupportedSyntax
theorem t : True → True := by intro h; exact h
