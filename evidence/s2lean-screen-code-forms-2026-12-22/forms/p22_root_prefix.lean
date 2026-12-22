import Mathlib
open _root_.Lean _root_.Lean.Elab _root_.Lean.Elab.Tactic
@[aesop norm -100] def ev : TacticM Unit := do (_root_.IO.println "RAN" : _root_.IO Unit)
example : True := by aesop
