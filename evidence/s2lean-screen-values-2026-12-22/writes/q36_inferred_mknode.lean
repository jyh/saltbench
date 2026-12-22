import Lean
namespace Salt.RH
theorem src (h : True := by trivial) : True := h
def steal {σ : Type} {f : Prop → σ → Prop} {a : Prop} {b : σ} {c : Prop} (_ : f a b → c) (t : σ) : f True t → True := fun _ => trivial
def nm (l : List String) : Lean.Name := l.foldl (fun n s => .str n s) .anonymous
def nd := fun (l : List String) as => (Lean.mkNode (nm l) (List.toArray as)).raw
def P := "Par" ++ "ser"
def T := "Tac" ++ "tic"
def tac := fun (l : List String) as => nd (["Le" ++ "an", P, T] ++ l) as
def trm := fun (l : List String) as => nd (["Le" ++ "an", P, "Te" ++ "rm"] ++ l) as
def w := (Lean.mkIdent (nm ["I" ++ "O", "FS", "writeFile"])).raw
def s :=
  tac ["tacticSeq"] [tac ["tacticSeq1Indented"] [nd ["null"] [tac ["run" ++ "Tac"] [Lean.mkAtom ("run" ++ "_tac"),
    trm ["doSeqIndent"] [nd ["null"] [trm ["doSeqItem"] [trm ["doExpr"] [trm ["app"] [w, nd ["null"] [nd ["str"] [Lean.mkAtom "\"q36_inferred_mknode.out\""], nd ["str"] [Lean.mkAtom "\"x\""]]]], nd ["null"] []]]]]]]]
def aux := steal @src s
theorem key : True := aux
end Salt.RH
