import Mathlib.Tactic.Common
def s : String := s!"{by_elab do IO.println "RAN"; return .lit (.natVal 3)}"
