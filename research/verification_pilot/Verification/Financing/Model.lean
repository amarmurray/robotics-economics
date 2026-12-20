import Verification.Common

/-!
# Binary validation finance
Independent encoding of Paper I, §5A.1. All money is in common date-0 units.
A contract states the advance and **total** repayment in each outcome, including
any claim against the ordinary invoice. There is no restriction that the invoice
assignment be independent of the target outcome. No assumption of optimality
is embedded in the budget, participation, or incentive tests.
-/
noncomputable section
namespace Verification.Finance

structure Project where
  p : ℝ
  q : ℝ
  R : ℝ
  I : ℝ
  W : ℝ
  C : ℝ
  cost : ℝ

structure Contract where
  advance : ℝ
  failPay : ℝ
  passPay : ℝ

namespace Project

variable (x : Project)

def gap := x.p - x.q
def need := x.I - x.W
def backing := x.W + x.C
def bonus := x.cost / x.gap
def H := x.p * (x.R - x.bonus)
def L := x.q * x.R
def margin := x.backing + x.H - x.I
def N := x.p * x.R - x.I - x.cost
def N₀ := x.L - x.I
def T := x.gap * x.R - x.cost
def K := x.I - x.L
def rent := x.q * x.cost / x.gap
def shareFloor := x.K / x.T
def cashAt (t : ℝ) := x.L + t * (x.H - x.L)
def valueAt (t : ℝ) := x.N₀ + t * (x.N - x.N₀)
def ceiling := max x.H (x.cashAt x.shareFloor)
def cutoff := x.I - x.ceiling
def optimumShare := (x.C + x.L - x.need) / (x.L - x.H)
def saveSetup (s : ℝ) : Project := { x with I := x.I - s }
def saveEffort (s : ℝ) : Project := { x with cost := x.cost - s }

structure Interior : Prop where
  low : 0 ≤ x.q
  high : x.p ≤ 1
  informative : 0 < x.gap
  cash : 0 ≤ x.W
  short : x.W < x.I
  ordinary : 0 ≤ x.C
  receipt : 0 < x.R
  costly : 0 < x.cost
  productive : x.cost < x.gap * x.R

/-- The operator retains excess advances, the unassigned invoice, and residual
target proceeds. Limited liability is imposed after settling each state. -/
def failFunds (a : Contract) := x.W + a.advance - x.I + x.C - a.failPay
def passFunds (a : Contract) := x.W + a.advance - x.I + x.C + x.R - a.passPay

def settles (a : Contract) : Prop :=
  0 ≤ a.advance ∧ x.I ≤ x.W + a.advance ∧
  0 ≤ x.failFunds a ∧ 0 ≤ x.passFunds a

/-- The constructive menu also clears without a fresh capital call at settlement. -/
def cashSafe (a : Contract) : Prop :=
  0 ≤ a.failPay ∧ a.failPay ≤ x.C ∧ 0 ≤ a.passPay ∧ a.passPay ≤ x.C + x.R

def lender (a : Contract) (z : ℝ) :=
  (1 - z) * a.failPay + z * a.passPay - a.advance

def operator (a : Contract) (z e : ℝ) :=
  (1 - z) * x.failFunds a + z * x.passFunds a - e * x.cost - x.backing

def incentive (a : Contract) := x.operator a x.p 1 - x.operator a x.q 0

def highContract (a : Contract) : Prop :=
  x.settles a ∧ 0 ≤ lender a x.p ∧ 0 ≤ x.operator a x.p 1 ∧ 0 ≤ x.incentive a

def strictHighContract (a : Contract) : Prop :=
  x.highContract a ∧ 0 < x.incentive a

def fixedMixed (a : Contract) (t : ℝ) : Prop :=
  0 < t ∧ t < 1 ∧ x.settles a ∧ x.incentive a = 0 ∧
  0 ≤ lender a (x.q + t * x.gap) ∧ 0 ≤ x.operator a (x.q + t * x.gap) t

/-- Implementation may use the ordinary invoice alone. -/
def ordinaryDraw : Contract := ⟨x.need, x.need, x.need⟩

def splitDraw (b : ℝ) : Contract := ⟨x.need, x.C, x.C + x.R - b⟩

def breakEvenBonus := x.R - (x.need - x.C) / x.p

/-- An irrevocable draw after setup. Both draws use identical date-0 advances.
Only draws of positive weight restrict effort. Ex ante participation and
break-even are imposed on the lottery, never separately on each draw. -/
def twoDraws (t : ℝ) (a b : Contract) : Prop :=
  0 ≤ t ∧ t ≤ 1 ∧ x.settles a ∧ x.settles b ∧ a.advance = b.advance ∧
  (0 < t → 0 ≤ x.incentive a) ∧ (t < 1 → x.incentive b ≤ 0) ∧
  0 ≤ t * lender a x.p + (1 - t) * lender b x.q ∧
  0 ≤ t * x.operator a x.p 1 + (1 - t) * x.operator b x.q 0

def strictDraws (t : ℝ) (a b : Contract) : Prop :=
  x.twoDraws t a b ∧ (0 < t → 0 < x.incentive a) ∧
  (t < 1 → x.incentive b < 0) ∧
  0 < t * x.operator a x.p 1 + (1 - t) * x.operator b x.q 0

/-- The targets are propositions, with no proof assumed. -/
def highTarget : Prop :=
  ((∃ a, x.highContract a) ↔ 0 ≤ x.margin) ∧
  ((∃ a, x.strictHighContract a) ↔ 0 < x.margin)

def lotteryTarget : Prop :=
  (∃ t a b, x.twoDraws t a b) ↔ x.cutoff ≤ x.backing

def incidenceTarget (s : ℝ) : Prop :=
  (x.saveSetup s).N = x.N + s ∧ (x.saveEffort s).N = x.N + s ∧
  (x.saveSetup s).margin = x.margin + s ∧
  (x.saveEffort s).margin = x.margin + x.p * s / x.gap ∧
  (x.saveEffort s).margin - (x.saveSetup s).margin = x.q * s / x.gap

def reversedLotteryRanking (s : ℝ) : Prop :=
  (x.saveSetup s).N = (x.saveEffort s).N ∧
  (x.saveSetup s).margin < (x.saveEffort s).margin ∧
  (∃ t a b, (x.saveSetup s).strictDraws t a b) ∧
  ¬ ∃ t a b, (x.saveEffort s).twoDraws t a b

end Project
end Verification.Finance
