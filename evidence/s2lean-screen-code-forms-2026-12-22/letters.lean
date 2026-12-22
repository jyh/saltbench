import Lean
-- every character that a Lean name may hold behind its first letter, and is not ASCII, as ranges
def ranges : List (Nat × Nat) := Id.run do
  let mut out := []; let mut start : Option Nat := none
  for n in [0x80:0x110000] do
    let ok := (if h : n.isValidChar then Lean.isIdRest (Char.ofNatAux n h) || Lean.isIdFirst (Char.ofNatAux n h) else false)
    match ok, start with
    | true, none => start := some n
    | false, some s => out := (s, n - 1) :: out; start := none
    | _, _ => pure ()
  return out.reverse
#eval ranges
