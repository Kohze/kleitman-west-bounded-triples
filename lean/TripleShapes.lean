import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleShapes

theorem endWeight (B i j : ℝ) :
    B-1+2*i+j+(B+j-i)-1 = 2*B-2+i+2*j := by ring

theorem cellScore (B i j : ℝ) :
    ((B-1+2*i+j)+(2*B-2+i+2*j)-(3*B-3))*(B+j-i) =
    3*B*(i+j)+3*(j^2-i^2) := by ring

theorem gain (B t c : ℝ) :
    2*t*(B-1+c)+t*(t-1)-(3*B-3)*t = -B*t+t^2+2*t*c := by ring

theorem removal (B h g : ℝ) :
    -2*h*(2*B-2+g)+h*(h-1)+(3*B-3)*h = -B*h+h^2-2*h*g := by ring

theorem shiftRows (i j s : ℝ) :
    (j^2-(i+s)^2) = (j^2-i^2)-2*s*i-s^2 := by ring

theorem columnPrice (C P Q R : ℝ) (h : C=P+Q+R) :
    (Q-P)-(-C) = R+2*Q := by linarith

theorem rowPrice (C P Q R : ℝ) (h : C=P+Q+R) :
    C-(Q-P)=R+2*P := by linarith

theorem budget (P Q R : ℝ) :
    3*R-min (R+2*P) (R+2*Q) = 2*(R-min P Q) := by
  rcases le_total P Q with h | h
  · rw [min_eq_left h, min_eq_left (show R+2*P ≤ R+2*Q by linarith)]
    ring
  · rw [min_eq_right h, min_eq_right (show R+2*Q ≤ R+2*P by linarith)]
    ring

theorem widthMargin (R Q q W : ℝ)
    (h : (W-1)*(q-W) ≤ R) (g : Q ≤ q*(W-1)/2) :
    (W-1)*(q/2-W) ≤ R-Q := by linarith

theorem heightMargin (M D : ℝ) :
    (M-1)*D-D*(D+1)/2 = D*(2*M-D-3)/2 := by ring

theorem nearLine (D t : ℝ) (h : 1 ≤ D) (u : 0 ≤ t) (v : t ≤ 1/2) :
    1 ≤ (2+2*t)*D-4*t := by nlinarith [mul_le_mul_of_nonneg_left h u]

theorem fixedPlus (R t h : ℝ) (hr : h-2 ≤ R)
    (hu : t ≤ 1/2) (hh : 3 ≤ h) :
    0 < 3*R-2*t*(2*(h-2)) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ h-2 by linarith)]

theorem fixedMinus (R t h : ℝ) (hr : h-2 ≤ R) (hu : t ≤ 1/2)
    (hh : 4 ≤ h) : 0 < 3*R-2*t*h := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ h by linarith)]

theorem three (s : ℝ) : -15-12*s+9+12*(s+3)=30 := by ring
theorem four (s : ℝ) : -42-24*s+36+24*(s+4)=90 := by ring

theorem smallDisplacement (B x t : ℝ) :
    (-B*(t-x)+(t-x)^2)-(-B*t+t^2) = (B-2*t)*x+x^2 := by ring

theorem crossZero (B x t : ℝ) :
    (-B*(x-t)+(x-t)^2)-(-B*t+t^2) = -B*x+2*B*t+x^2-2*x*t := by ring

end TripleShapes

#print axioms TripleShapes.endWeight
#print axioms TripleShapes.cellScore
#print axioms TripleShapes.gain
#print axioms TripleShapes.removal
#print axioms TripleShapes.shiftRows
#print axioms TripleShapes.columnPrice
#print axioms TripleShapes.rowPrice
#print axioms TripleShapes.budget
#print axioms TripleShapes.widthMargin
#print axioms TripleShapes.heightMargin
#print axioms TripleShapes.nearLine
#print axioms TripleShapes.fixedPlus
#print axioms TripleShapes.fixedMinus
#print axioms TripleShapes.three
#print axioms TripleShapes.four
#print axioms TripleShapes.smallDisplacement
#print axioms TripleShapes.crossZero
