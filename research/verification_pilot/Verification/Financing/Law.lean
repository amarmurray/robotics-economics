import Verification.Financing.Model
import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-!
# Arbitrary random menus
A realized draw chooses a repayment schedule and an effort recommendation.
A tie may be split across copies of the same schedule. All transfers are
denominated in the same unit. Integrability makes the private participation
and investor break-even tests well defined.
-/
noncomputable section
open MeasureTheory
namespace Verification.Finance.Project

variable (x : Project) {Ω : Type*} [MeasurableSpace Ω]

def massHigh (e : Ω → Bool) (i : Ω) : ℝ := if e i then 1 else 0

def grossShare (μ : Measure Ω) (e : Ω → Bool) : ℝ := ∫ i, massHigh e i ∂μ

def lenderGain (a : Ω → Contract) (e : Ω → Bool) (i : Ω) : ℝ :=
  if e i then lender (a i) x.p else lender (a i) x.q

def operatorGain (a : Ω → Contract) (e : Ω → Bool) (i : Ω) : ℝ :=
  if e i then x.operator (a i) x.p 1 else x.operator (a i) x.q 0

structure FeasibleLaw (μ : Measure Ω) (a : Ω → Contract) (e : Ω → Bool) : Prop where
  probability : IsProbabilityMeasure μ
  commitment : ∃ A, ∀ᵐ i ∂μ, (a i).advance = A
  settle : ∀ᵐ i ∂μ, x.settles (a i)
  optimal : ∀ᵐ i ∂μ, if e i then 0 ≤ x.incentive (a i) else x.incentive (a i) ≤ 0
  effortFinite : Integrable (massHigh e) μ
  lenderFinite : Integrable (x.lenderGain a e) μ
  operatorFinite : Integrable (x.operatorGain a e) μ
  breakEven : 0 ≤ ∫ i, x.lenderGain a e i ∂μ
  participate : 0 ≤ ∫ i, x.operatorGain a e i ∂μ

/-- Every feasible law must satisfy both the effort-share and funding inequalities. -/
def lawTarget (μ : Measure Ω) (a : Ω → Contract) (e : Ω → Bool) : Prop :=
  x.FeasibleLaw μ a e →
    x.shareFloor ≤ grossShare μ e ∧
    x.need ≤ x.C + x.cashAt (grossShare μ e) ∧
    x.cutoff ≤ x.backing

end Verification.Finance.Project
