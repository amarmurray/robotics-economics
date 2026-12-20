import Verification.Procurement.Model
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

/-!
# Direct game targets
A law is a probability distribution on valid bids and abstention. Given independent
private randomizations, a strategy is optimal when its own law is carried by best
replies. This formulation keeps pure-deviation bounds and attainment separate.
-/
noncomputable section
open MeasureTheory Set
namespace Verification.Procurement.Tender
variable (x : Tender)

/-- F wins ties. -/
def payoffF (ν : Measure ℝ) (b : ℝ) : ℝ :=
  if b ≤ x.B then (b - x.f) * ν.real (Ici b) else 0

/-- R loses ties. It wins automatically on ineligibility. -/
def payoffR (μ : Measure ℝ) (b : ℝ) : ℝ :=
  if b ≤ x.B then (b - x.r) * ((1 - x.p) + x.p * μ.real (Ioi b)) else 0

structure Equilibrium (μ ν : Measure ℝ) (v w : ℝ) : Prop where
  focalLaw : IsProbabilityMeasure μ
  rivalLaw : IsProbabilityMeasure ν
  focalActions : ∀ᵐ b ∂μ, x.admissible x.f b
  rivalActions : ∀ᵐ b ∂ν, x.admissible x.r b
  focalBound : ∀ b, x.admissible x.f b → x.payoffF ν b ≤ v
  rivalBound : ∀ b, x.admissible x.r b → x.payoffR μ b ≤ w
  focalBest : ∀ᵐ b ∂μ, x.payoffF ν b = v
  rivalBest : ∀ᵐ b ∂ν, x.payoffR μ b = w

def uniform01 : Measure ℝ := volume.restrict (Ioo 0 1)
def focalLaw := uniform01.map x.bidF
def rivalLaw := uniform01.map x.bidR
def equilibriumTarget : Prop :=
  x.Equilibrium x.focalLaw x.rivalLaw x.Fvalue x.u

def payoffTarget : Prop :=
  ∀ (μ ν : Measure ℝ) (v w : ℝ), x.Equilibrium μ ν v w → v = x.Fvalue ∧ w = x.u

end Verification.Procurement.Tender
