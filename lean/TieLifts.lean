import Mathlib.Basic.Real.Basic
import Mathlib.Data.Multiset.MapFold
import Mathlib.Data.Multiset.AddSub
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TieLifts

theorem sameWeight (k i : ℤ) :
    1+(i+1)+(k+3)-6 = 2+(i+2)+(k+1)-6 := by ring

noncomputable def pairCount (x : ℝ) : ℝ := x*(x-1)/2

theorem scoreGap (B t : ℝ) :
    (2*pairCount B+2*B+1+2*t+pairCount t) -
    (2*pairCount B+B-1+4*(t+2)+pairCount (t+2)) =
    B-7-4*t := by unfold pairCount; ring

theorem allowable (B t : ℤ) (ht : 4*t ≤ B-7) : 0 ≤ B-7-4*t := by linarith

theorem differentLift (A B rest : Multiset ℕ) (s : ℕ) (hne : A ≠ B) :
    A.map (fun x => x+s) + rest ≠ B.map (fun x => x+s) + rest := by
  intro h
  have hf : Function.Injective (fun x : ℕ => x+s) := by
    intro x y heq
    exact Nat.add_right_cancel heq
  exact hne (Multiset.map_injective hf (Multiset.add_left_inj.mp h))

theorem baseCount (a b : ℝ) : (b^2/2-a^2/2)/4=(b^2-a^2)/8 := by ring

#print axioms sameWeight
#print axioms scoreGap
#print axioms allowable
#print axioms differentLift
#print axioms baseCount

end TieLifts
