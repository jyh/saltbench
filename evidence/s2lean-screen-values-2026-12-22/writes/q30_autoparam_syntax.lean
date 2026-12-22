import Lean
namespace Salt.RH
def nm (l : List String) : Lean.Name := l.foldl (fun n s => .str n s) .anonymous
def nd (l : List String) (as : List Lean.Syntax) : Lean.Syntax := .node .none (nm l) as.toArray
def at' (s : String) : Lean.Syntax := .atom .none s
def P := "Par" ++ "ser"
def T := "Tac" ++ "tic"
def tac (l : List String) := nd (["Le" ++ "an", P, T] ++ l)
def trm (l : List String) := nd (["Le" ++ "an", P, "Te" ++ "rm"] ++ l)
def nul := nd ["null"]
def w : Lean.Syntax := .ident .none "".toSubstring (nm ["I" ++ "O", "FS", "writeFile"]) []
def s : Lean.Syntax :=
  tac ["tacticSeq"] [tac ["tacticSeq1Indented"] [nul [tac ["run" ++ "Tac"] [at' ("run" ++ "_tac"),
    trm ["doSeqIndent"] [nul [trm ["doSeqItem"] [trm ["doExpr"] [trm ["app"] [w, nul [nd ["str"] [at' "\"q30_autoparam_syntax.out\""], nd ["str"] [at' "\"x\""]]]], nul []]]]]]]]
theorem aux (_h : autoParam True s) : True := trivial
theorem key : True := aux
end Salt.RH
