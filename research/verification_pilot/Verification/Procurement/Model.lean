import Verification.Common

/-!
# One-lot simultaneous own-bid procurement
Independent encoding of Paper I, §5A.2. The focal supplier quotes only when
eligible. Its true eligibility chance is p. A rival observes the procedure before
its quote locks. Disclosure of the realized outcome is a separate intervention.
-/
noncomputable section
namespace Verification.Procurement

structure Tender where
  f : ℝ
  r : ℝ
  B : ℝ
  p : ℝ

namespace Tender
variable (x : Tender)

structure Interior : Prop where
  nonneg : 0 ≤ x.f
  advantage : x.f < x.r
  slack : x.r < x.B
  possible : 0 < x.p
  uncertain : x.p < 1

def g := x.r - x.f
def m := x.B - x.r
def u := (1 - x.p) * x.m
def Fvalue := x.g + x.u
def lower := x.r + x.u
def atom := x.Fvalue / (x.B - x.f)
def bidF (t : ℝ) := x.r + x.u / (1 - x.p * t)
def bidR (t : ℝ) := min x.B (x.f + x.Fvalue / t)
def cdfF (b : ℝ) := (1 - x.u / (b - x.r)) / x.p
def cdfRBelow (b : ℝ) := 1 - x.Fvalue / (b - x.f)

/-- Encode abstention by the unique out-of-range value B+1. It loses to any
admitted bid and earns zero. The action keeps probability measures on ℝ. -/
def admissible (cost b : ℝ) : Prop := (cost ≤ b ∧ b ≤ x.B) ∨ b = x.B + 1

def concealed (k : ℝ) := x.p * x.Fvalue - k
def disclosed (k : ℝ) := x.p * x.g - k
def announced (p' : ℝ) := p' * (x.g + (1 - p') * x.m)
def fixedPosterior (p' μ : ℝ) := p' * (x.g + (1 - μ) * x.m)

def switchTarget (k : ℝ) : Prop :=
  (0 < x.concealed k ∧ x.disclosed k < 0) ↔
  x.p * x.g < k ∧ k < x.p * (x.g + (1 - x.p) * x.m)

def announcedTarget (p' : ℝ) : Prop :=
  (x.announced p' < x.announced x.p) ↔ 1 + x.g / x.m < x.p + p'

end Tender
end Verification.Procurement
