import Aesop
@[aesop norm -100] def ev : Lean.Elab.Tactic.TacticM Unit := do
  IO.println "RAN"
  throwError "no"
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop
