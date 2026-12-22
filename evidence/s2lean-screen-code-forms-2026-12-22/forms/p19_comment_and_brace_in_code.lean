import Lean
structure P where a : Nat
def s : String := s!"{let _x : P := { a := /- c -/ 1 }; (by_elab do (IO.println "RAN" : IO Unit); return Lean.mkNatLit 1 : Nat)}"
