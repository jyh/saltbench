/- Three texts that open `Lean` and that the screen once passed. In the first section the first `open` is the end of `xopen`; the second one is a command, for a
number ends before it. In the second section the list holds a name that begins with `open`.
In the third it holds a name with a letter of Lean's that Python's `\w` does not know. -/
section one
def xopen (n : Nat) : Nat := n
def y := xopen 1open Lean
#check (Name.anonymous)      -- `Name` is `Lean.Name`: the namespace is open
end one
section two
namespace open'
end open'
open open' Lean
#check (Name.anonymous)
end two
section three
namespace Foo℘
end Foo℘
open Foo℘ Lean
#check (Name.anonymous)
end three
