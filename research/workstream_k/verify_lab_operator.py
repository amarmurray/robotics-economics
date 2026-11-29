"""Synthetic normalized witnesses for the lab/operator split. Run with python -B."""
from fractions import Fraction as F


def denominator(rate):
    return 1 - survival_discount * (1 - rate)


def arrival_factor(rate):
    return rate / denominator(rate)


def source_gain(other_rate, rivalry):
    donor = 3 - rivalry
    peer = 1 + rivalry
    increment = arrival_factor(other_rate + site_rate) - arrival_factor(other_rate)
    return peer * increment + (donor - peer) * site_rate / denominator(other_rate + site_rate)


def plan(sites, pilot, rivalry):
    rate = sites * site_rate + pilot * pilot_rate
    rebate = max(F(0), slot_cost - source_gain(rate - site_rate, rivalry)) if sites else F(0)
    debit = setup + pilot * pilot_cost + sites * rebate
    lab = lab_stake * arrival_factor(rate) - debit
    donor_premium = (2 - 2 * rivalry) * site_rate / denominator(rate)
    outside = (1 + rivalry) * arrival_factor(rate)
    operators = site_count * outside + sites * (donor_premium - slot_cost + rebate)
    return rate, rebate, debit, lab, operators


site_count = 2
beta, expiry = F(2, 3), F(1, 4)
survival_discount = beta * (1 - expiry)
route_weight, failure, gate = F(1, 3), F(1, 2), F(1)
site_rate = route_weight * failure * gate
pilot_rate = F(1, 3)
slot_cost, setup, pilot_cost, available = F(2, 3), F(2), F(1), F(3)
frozen, improved = max(F(0), 3 - F(3)), max(F(0), 3 - F(3, 2))
lab_stake = 6 + beta * (improved - frozen)
assert survival_discount == F(1, 2) and lab_stake == 7 and F(3) >= F(3, 2)
threshold = setup * (1 - survival_discount) / (lab_stake - survival_discount * setup)
assert threshold == site_rate == F(1, 6)
assert 0 < threshold < 2 * site_rate
# After setup the operator could refuse even when its rival is silent.
assert source_gain(F(0), 1) == F(4, 7) < slot_cost
assert source_gain(site_rate, 1) == F(3, 7)
assert source_gain(F(0), 0) == F(6, 7)
assert source_gain(site_rate, 0) == F(5, 7) > slot_cost

# Compare the named one- and two-operator plans at each stated institution.
quiet = plan(2, 0, 0)
assert quiet == (F(1, 3), 0, 2, F(3, 2), F(2, 3))
assert plan(1, 0, 0)[3] == 0
rival = plan(2, 0, 1)
assert rival == (F(1, 3), F(5, 21), F(52, 21), F(43, 42), F(8, 7))
assert plan(1, 0, 1)[1:4] == (F(2, 21), F(44, 21), F(-2, 21))
assert rival[2] <= available and source_gain(site_rate, 1) + rival[1] == slot_cost
strict_increment = F(1, 42)
assert 2 * strict_increment < rival[3] and rival[2] + 2 * strict_increment <= available

# Same high-rivalry market. A zero rebate ceiling precludes every external slot.
pilot = plan(0, 1, 1)
assert pilot == (F(1, 3), 0, 3, F(1, 2), 2)
assert source_gain(pilot_rate, 0) == F(11, 18) < slot_cost
assert source_gain(pilot_rate, 1) < slot_cost
assert available == pilot[2] and quiet[3] > rival[3] > pilot[3] > 0
assert rival[3] + rival[4] == quiet[3] + quiet[4] == F(13, 6)
assert rival[3] / (rival[3] + rival[4]) == F(43, 91)
assert rival[4] / (rival[3] + rival[4]) == F(48, 91)

# At a partial-rivalry boundary, one willing donor only ties; the second is pivotal.
assert source_gain(site_rate, F(1, 6)) == slot_cost
assert plan(2, 0, F(2, 3))[1] == F(1, 7)
assert source_gain(F(0), F(1, 2)) > slot_cost > source_gain(site_rate, F(1, 2))
assert (lab_stake - beta * (improved - frozen)) * arrival_factor(pilot_rate) - pilot[2] == 0

# Mixed source supply can overturn the pure structure boundary at intermediate rivalry.
first = source_gain(F(0), F(1, 4))
last = source_gain(site_rate, F(1, 4))
share_probability = (first - slot_cost) / (first - last)
assert (first, last, share_probability) == (F(11, 14), F(9, 14), F(5, 6))
assert share_probability * last + (1 - share_probability) * first == slot_cost
one_donor = 2 * share_probability * (1 - share_probability)
mixed_factor = one_donor * arrival_factor(site_rate) + share_probability**2 * arrival_factor(2 * site_rate)
assert mixed_factor == F(215, 504)
assert lab_stake * mixed_factor - setup == F(71, 72) > pilot[3]

# Scarcity and an extra acceptance gate, each holding the other inputs fixed.
scarce_rate = route_weight * failure**2
assert 2 * scarce_rate == threshold
assert lab_stake * arrival_factor(2 * scarce_rate) - setup == 0
restrictive_gate = F(1, 4)
assert 2 * site_rate * restrictive_gate == F(1, 12) < threshold
assert lab_stake * arrival_factor(2 * site_rate * restrictive_gate) - setup == F(-12, 13)
print("PASS Ext-4: flat hoarding, noncompeting sites, rebates, pilot, rents, scarcity, gates")
