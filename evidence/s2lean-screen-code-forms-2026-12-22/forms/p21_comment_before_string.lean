import Lean
def s : String := s! /- c -/ "{(by_elab do (IO.println "RAN" : IO Unit); return Lean.mkNatLit 1 : Nat)}"
