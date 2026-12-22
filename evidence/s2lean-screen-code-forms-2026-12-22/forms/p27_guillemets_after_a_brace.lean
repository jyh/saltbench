import Lean
def s := "{"
open Lean.«Elab» in
def e : Lean.«Meta».MetaM Unit := do Lean.logInfo (.ofName `RAN_p27)
run_meta e
