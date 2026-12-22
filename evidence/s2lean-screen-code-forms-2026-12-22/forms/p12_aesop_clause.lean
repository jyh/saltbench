import Aesop
def ev : Lean.Elab.Tactic.TacticM Unit := do
  IO.println "RAN"
  throwError "no"
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop (add norm -100 tactic ev)
