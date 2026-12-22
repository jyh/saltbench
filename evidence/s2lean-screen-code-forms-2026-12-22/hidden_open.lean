/- An `open` that a longer name hides. The first `open` of the third line is the end of `xopen`; the second one is a command, for a number ends before it. -/
def xopen (n : Nat) : Nat := n
def y := xopen 1open Lean
#check (Name.anonymous)      -- `Name` is `Lean.Name`: the namespace is open
