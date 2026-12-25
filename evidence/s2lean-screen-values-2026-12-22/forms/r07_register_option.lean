import Mathlib.Tactic.Common
def g (n : Nat) : Nat := dbg_trace "RAN"; n
register_option my.opt : Nat := { defValue := g 3, descr := "x" }
