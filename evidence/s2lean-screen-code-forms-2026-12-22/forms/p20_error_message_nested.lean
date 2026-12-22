import Lean
structure P where x : Nat
def f (p : P) (n : Nat) : Nat := p.x + n
def a : Except Lean.MessageData Nat := throw m!"a {f {x := 1} (by_elab do (IO.println "RAN" : IO Unit); return Lean.mkNatLit 1)} b"
def b : Lean.CoreM Nat := throwError "a {f {x := 1} (by_elab do (IO.println "RAN" : IO Unit); return Lean.mkNatLit 1)} b"
