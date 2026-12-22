import Mathlib
open Lean Elab Command Parser in
run_cmd do
  let env ← getEnv
  let cats := (parserExtension.getState env).categories
  for c in [`command, `term, `tactic, `conv, `attr] do
    let some cat := cats.find? c | continue
    let ks := cat.tables.leadingTable.toList.map (fun (n, _) => n.toString)
    IO.println s!"CAT {c} {ks.length}"
    for k in ks do IO.println s!"TOK {c} {k}"
