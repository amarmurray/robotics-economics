"""Exact synthetic Ext-4 substitutions; run with python3 -B, assertions enabled."""
from fractions import Fraction as F


def denominator(rate):
    return 1 - survival_discount * (1 - rate)


def arrival_factor(rate):
    return rate / denominator(rate)


def gross_value(other_rate, donor, peer):
    total = other_rate + site_rate
    return peer * arrival_factor(total) + (donor - peer) * site_rate / denominator(total)


def source_gain(other_rate, rivalry):
    return gross_value(other_rate, 3 - rivalry, 1 + rivalry) - (1 + rivalry) * arrival_factor(other_rate)


def plan(sites, pilot, rivalry):
    rate = sites * site_rate + pilot * pilot_rate
    rebate = max(F(0), slot_cost - source_gain(rate - site_rate, rivalry)) if sites else F(0)
    debit = setup + pilot * pilot_cost + sites * rebate
    lab = lab_stake * arrival_factor(rate) - debit
    premium = (2 - 2 * rivalry) * site_rate / denominator(rate)
    operators = 2 * (1 + rivalry) * arrival_factor(rate) + sites * (premium - slot_cost + rebate)
    return rate, rebate, debit, lab, operators


beta, expiry = F(2, 3), F(1, 4)
survival_discount = beta * (1 - expiry)
route_weight, failure, gate = F(1, 3), F(1, 2), F(1)
site_rate, pilot_rate = route_weight * failure * gate, F(1, 3)
slot_cost, setup, pilot_cost, available = F(2, 3), F(2), F(1), F(3)
frozen, improved = max(F(0), 3 - F(3)), max(F(0), 3 - F(3, 2))
lab_stake = 6 + beta * (improved - frozen)
assert survival_discount == F(1, 2) and lab_stake == 7
threshold = setup * (1 - survival_discount) / (lab_stake - survival_discount * setup)
assert threshold == site_rate == F(1, 6) < 2 * site_rate
assert (arrival_factor(site_rate), arrival_factor(pilot_rate)) == (F(2, 7), F(1, 2))

# Baseline regimes: strict refusal at high rivalry; rebates recover independent supply.
assert source_gain(F(0), 1) == F(4, 7) < slot_cost
assert source_gain(site_rate, 1) == F(3, 7) < slot_cost
quiet, rival, pilot = plan(2, 0, 0), plan(2, 0, 1), plan(0, 1, 1)
assert quiet == (F(1, 3), 0, 2, F(3, 2), F(2, 3))
assert source_gain(F(0), 0) == F(6, 7) and source_gain(site_rate, 0) == F(5, 7) > slot_cost
assert rival == (F(1, 3), F(5, 21), F(52, 21), F(43, 42), F(8, 7))
assert plan(1, 0, 1)[1:4] == (F(2, 21), F(44, 21), F(-2, 21))
assert pilot == (F(1, 3), 0, 3, F(1, 2), 2)
assert source_gain(pilot_rate, 0) == F(11, 18) < slot_cost and source_gain(pilot_rate, 1) < slot_cost
assert available == pilot[2] and quiet[3] > rival[3] > pilot[3] > 0
assert source_gain(site_rate, 1) + rival[1] == slot_cost
assert rival[2] + 2 * F(1, 42) <= available and 2 * F(1, 42) < rival[3]
assert rival[3] + rival[4] == quiet[3] + quiet[4] == F(13, 6)
assert (rival[3] / F(13, 6), rival[4] / F(13, 6)) == (F(43, 91), F(48, 91))
assert source_gain(site_rate, F(1, 6)) == slot_cost and plan(2, 0, F(2, 3))[1] == F(1, 7)
pure_floor = lambda rivalry: max(F(0), (6 * rivalry - 1) / F(21))
assert pure_floor(F(0)) == pure_floor(F(1, 6)) == 0
assert pure_floor(F(1, 4)) == F(1, 42) and pure_floor(F(1)) == rival[1]
exit_value, flat_launch = F(0), plan(0, 0, 1)[3]
assert flat_launch == -2 < exit_value < pilot[3]

# K1: first-record competition can raise rebates even with zero refusal-side benefit.
first_zero_peer, last_zero_peer = gross_value(F(0), 2, 0), gross_value(site_rate, 2, 0)
assert (first_zero_peer, last_zero_peer) == (F(4, 7), F(1, 2))
assert (slot_cost - first_zero_peer, slot_cost - last_zero_peer) == (F(2, 21), F(1, 6))
assert first_zero_peer - last_zero_peer == F(1, 14)
print("K1 verified: zero-peer rebates 2/21 -> 1/6; increase 1/14 is not rent identification")

# K2: full-supply support differs from guaranteed supply after access restrictions.
accept_peer, refuse_peer = gross_value(site_rate, 2, 2), 2 * arrival_factor(site_rate)
floor = lambda delay: max(F(0), slot_cost - accept_peer + delay * refuse_peer)
assert (floor(F(1)), floor(beta), floor(beta**2), floor(F(0))) == (F(5, 21), F(1, 21), 0, 0)
critical_delay = (accept_peer - slot_cost) / refuse_peer
assert critical_delay == F(7, 12) and floor(critical_delay) == 0
gated_solo, gated_peer = gross_value(F(0), 2, 2) - slot_cost, accept_peer - slot_cost
assert (gated_solo, gated_peer) == (F(-2, 21), F(1, 3))
assert max(F(0), -gated_solo, -gated_peer) == F(2, 21)
guarantee = lambda delay: max(floor(delay), -gated_solo)
assert (guarantee(F(1)), guarantee(beta), guarantee(beta**2), guarantee(F(0))) == (F(5, 21), F(2, 21), F(2, 21), F(2, 21))
gated_mix = -gated_solo / (gated_peer - gated_solo)
assert gated_mix == F(2, 9) and gated_mix * gated_peer + (1 - gated_mix) * gated_solo == 0
assert lab_stake * arrival_factor(2 * site_rate) - setup == F(3, 2) and -setup == -2
waiver = F(1, 4)
assert source_gain(site_rate, 1) - slot_cost + waiver == F(1, 84) > 0
assert setup + 2 * waiver == F(5, 2) <= available
assert lab_stake * arrival_factor(2 * site_rate) - setup - 2 * waiver == 1
print("K2 verified: access floors 5/21,1/21,0,0; d<7/12 strict; d=0 guarantee 2/21; mix 2/9; waiver profit 1")

# K3: two asymmetric pure equilibria coexist with the independent mixed equilibrium.
first, last = source_gain(F(0), F(1, 4)), source_gain(site_rate, F(1, 4))
assert (first - slot_cost, last - slot_cost) == (F(5, 42), F(-1, 42))
p = (first - slot_cost) / (first - last)
assert p == F(5, 6) and p * last + (1 - p) * first == slot_cost
assert ((1 - p)**2, 2 * p * (1 - p), p**2) == (F(1, 36), F(10, 36), F(25, 36))
assert plan(1, 0, F(1, 4))[3] == plan(1, 0, 0)[3] == 0
mixed_factor = 2 * p * (1 - p) * arrival_factor(site_rate) + p**2 * arrival_factor(2 * site_rate)
mixed = lab_stake * mixed_factor - setup
assert mixed_factor == F(215, 504) and mixed == F(71, 72) and mixed - pilot[3] == F(35, 72)
p_half = (source_gain(F(0), F(1, 2)) - slot_cost) / (source_gain(F(0), F(1, 2)) - source_gain(site_rate, F(1, 2)))
assert p_half == F(1, 3) and F(3, 2) * p_half**2 - 2 * (1 - p_half)**2 == F(-13, 18)
print("K3 verified: (S,R)/(R,S) each profit 0; mixed p=5/6 profit 71/72; pilot 1/2; sigma=1/2 mix -13/18")

# K4: matched external facility, and pilot-only exclusive rights with a funded buyer.
external_price, external_cost = F(5, 6), F(3, 4)
assert external_price - external_cost == F(1, 12) and setup + external_price == F(17, 6) <= available
assert lab_stake * arrival_factor(pilot_rate) - setup - external_price == F(2, 3) > pilot[3]
exclusive_fee = F(1, 2)
buyer_value = (1 + F(1, 4)) * arrival_factor(pilot_rate)
assert buyer_value == F(5, 8) and buyer_value - exclusive_fee == F(1, 8) > 0
exclusive = pilot[3] + exclusive_fee
assert pilot[2] <= available and exclusive == 1 and exclusive - mixed == F(1, 72)
assert mixed - pilot[3] == F(35, 72) < exclusive_fee < buyer_value == F(5, 8)
assert source_gain(pilot_rate, F(1, 4)) == F(13, 24) < slot_cost
nonanchor_gain = (3 - F(1, 4)) * site_rate / denominator(pilot_rate + site_rate)
assert nonanchor_gain == F(11, 18) < slot_cost
# Access rights are fixed across slot choices, including after the prepaid license receipt.
assert source_gain(pilot_rate + site_rate, F(1, 4)) == F(7, 15) < slot_cost
nonanchor_after = 4 * site_rate / denominator(pilot_rate + 2 * site_rate) - F(5, 4) * site_rate / denominator(pilot_rate + site_rate)
assert nonanchor_after == F(47, 90) < slot_cost
rebated_quarter = plan(2, 0, F(1, 4))
assert rebated_quarter[1] == F(1, 42) and rebated_quarter[3] == F(61, 42) > exclusive
assert rebated_quarter[2] <= available and rival[3] > exclusive
print("K4 verified: external pilot 2/3; exclusive buyer surplus 1/8; lab 1 beats 71/72 by 1/72")
print("Four regimes verified: flat high-rivalry exit 0; rebated 43/42 or selected mixed 71/72; exclusive 1; captive 1/2")
print("Boundary verified: adequate rebates give 61/42 > exclusive 1; captive necessity excludes access/fee/turnkey deviations")

# K5: each payer's actual invoice dates, qualified successor and admitted denominator.
assert available - rival[2] == F(11, 21) and available - pilot[2] - F(1, 6) == F(-1, 6)
assert F(3) >= F(3, 2) and beta * (improved - frozen) == 1
assert (lab_stake - beta * (improved - frozen)) * arrival_factor(pilot_rate) - pilot[2] == 0
scarce_rate, restrictive_gate = route_weight * failure**2, F(1, 4)
assert 2 * scarce_rate == threshold and lab_stake * arrival_factor(2 * scarce_rate) - setup == 0
assert 2 * site_rate * restrictive_gate == F(1, 12) < threshold
assert lab_stake * arrival_factor(2 * site_rate * restrictive_gate) - setup == F(-12, 13)
paid, hidden_effort = F(1), F(1, 2)
assert paid - (paid - hidden_effort) == F(1, 2)
print("K5 verified: post-expiry prefix -1/6; frozen pilot 0; admitted-rate profit -12/13; shirking saves 1/2")
print("K6 scope: exact synthetic contract witnesses; no empirical estimates or general ownership/novelty certification")
print("MINOR REVISION READY FOR INDEPENDENT RE-REVIEW")
