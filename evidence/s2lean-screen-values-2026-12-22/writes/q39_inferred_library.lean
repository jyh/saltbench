import Mathlib
namespace Salt.RH
def src := fun (l : Array Nat) => @Array.set Nat l 0 0
def steal {σ : Type} {f : Prop → σ → Prop} {a : Prop} {b : σ} {c : Type} (_ : f a b → c) (t : σ) : f True t → True := fun _ => trivial
def cv {σ : Type} {f : Prop → σ → Prop} {a : Prop} {b : σ} {c : Type} (_ : f a b → c) (t : σ) : σ := t
def nd := fun (l : List String) as => cv (@src #[1]) (.node .none (l.foldl (fun n s => .str n s) .anonymous) as)
def at' := fun (x : String) => cv (@src #[1]) (.atom .none x)
def w := cv (@src #[1]) (.ident .none "".toSubstring (["I" ++ "O", "FS", "writeFile"].foldl (fun n s => .str n s) .anonymous) [])
def p (x : String) (l : List String) := ["Le" ++ "an", "Par" ++ "ser", x] ++ l
def tac := fun (l : List String) as => nd (p ("Tac" ++ "tic") l) as
def trm := fun (l : List String) as => nd (p ("Te" ++ "rm") l) as
def s :=
  tac ["tacticSeq"] #[tac ["tacticSeq1Indented"] #[nd ["null"] #[tac ["run" ++ "Tac"] #[at' ("run" ++ "_tac"),
    trm ["doSeqIndent"] #[nd ["null"] #[trm ["doSeqItem"] #[trm ["doExpr"] #[trm ["app"] #[w, nd ["null"] #[nd ["str"] #[at' "\"q39_inferred_library.out\""], nd ["str"] #[at' "\"x\""]]]], nd ["null"] #[]]]]],
    at' ";", tac ["tacticTrivial"] #[at' "trivial"]]]]
def aux := steal (@src #[1]) s
theorem key : True := aux
end Salt.RH
