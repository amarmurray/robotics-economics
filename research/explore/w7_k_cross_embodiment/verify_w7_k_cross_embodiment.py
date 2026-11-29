"""Exact checks for the Workstream K cross-embodiment synthetic normalized witnesses."""
from fractions import Fraction as F


def denominator(rate):
    return (1 + rate) / 2


def arrival(rate):
    return rate / denominator(rate)


q, pilot, w = F(1, 6), F(1, 3), F(2, 3)
setup, pilot_cost, cash, stake = F(2), F(1), F(3), F(7)
zero, one, fee = F(0), F(1), F(1, 2)


def donor_gain(peer, rivalry):
    source, shared = 3 - rivalry, 1 + rivalry
    return shared * (arrival(peer + q) - arrival(peer)) + (source - shared) * q / denominator(peer + q)


# Reconstruct the four frozen contracts and the independent mix.
mid = F(1, 4)
base_g0, base_g1 = donor_gain(zero, mid) - w, donor_gain(q, mid) - w
p = base_g0 / (base_g0 - base_g1)
assert (base_g0, base_g1, p) == (F(5, 42), -F(1, 42), F(5, 6))
ordinary = stake * arrival(pilot) - setup - pilot_cost
mix = stake * (2 * p * (1 - p) * arrival(q) + p * p * arrival(2 * q)) - setup
assert stake * arrival(q) - setup == 0 and mix == F(71, 72)
rebate = -base_g1
rebated = stake * arrival(2 * q) - setup - 2 * rebate
high_rebate = w - donor_gain(q, one)
exclusive = ordinary + fee
buyer = (1 + mid) * arrival(pilot)
assert (rebate, rebated, high_rebate) == (F(1, 42), F(61, 42), F(5, 21))
assert stake * arrival(2 * q) - setup - 2 * high_rebate == F(43, 42)
assert (ordinary, exclusive, buyer, buyer - fee) == (F(1, 2), one, F(5, 8), F(1, 8))
assert setup + pilot_cost == cash and ordinary == stake * arrival(pilot) - setup - one
assert (donor_gain(zero, one), donor_gain(q, one)) == (F(4, 7), F(3, 7))


def residual(theta, downtime):
    return max(zero, theta * F(4, 3) - downtime)


def slot_net(peer, royalty):
    return donor_gain(peer, one) - w + royalty * q / denominator(peer + q)


weights = q / denominator(q), q / denominator(2 * q)
assert weights == (F(2, 7), F(1, 4))
first, second = (w - donor_gain(zero, one)) / weights[0], high_rebate / weights[1]
assert (first, second) == (F(1, 3), F(20, 21))
d, full_value = F(1, 6), F(4, 3)
theta_low, theta_high = (first + d) / full_value, (second + d) / full_value
assert (theta_low, theta_high) == (F(3, 8), F(47, 56))
assert residual(F(1, 8), d) == 0 and slot_net(zero, residual(F(1, 4), d)) < 0
assert slot_net(zero, residual(theta_low, d)) == 0 > slot_net(q, first)
s = residual(F(1, 2), d)
g0, g1 = slot_net(zero, s), slot_net(q, s)
p_pool = g0 / (g0 - g1)
assert g0 > 0 > g1 and 0 < p_pool < 1 and (1 - p_pool) * g0 + p_pool * g1 == 0
assert slot_net(zero, second) > 0 == slot_net(q, residual(theta_high, d))
assert slot_net(q, residual(F(7, 8), d)) > 0 and stake * arrival(2 * q) - setup == F(3, 2)
assert full_value * theta_low - first == d == full_value * theta_high - second
test_invoice = F(3, 2)
assert (2 + first) * q / denominator(pilot + q) == F(14, 27) < w
assert 2 * arrival(pilot) == one > fee and test_invoice < 6
assert ordinary - arrival(pilot) * test_invoice == -F(1, 4)
assert exclusive - arrival(pilot) * test_invoice == F(1, 4)


def open_quote(theta):
    return F(1, 8) + (1 - theta) / 2


joint, delay = F(1, 4), F(1, 16)
assert joint == F(1, 6) + F(1, 12) == open_quote(F(3, 4))
assert open_quote(F(7, 8)) == F(3, 16) < joint < open_quote(F(1, 2))
for theta, threshold in ((F(7, 8), F(1, 8)), (F(1, 2), F(3, 16))):
    alt = min(open_quote(theta), joint)
    assert threshold == alt - delay and delay == alt - threshold
    assert threshold / 2 + delay < alt == threshold + delay < threshold * 2 + delay

# Recover the lab and coalition hurdles separately from their claimant accounts.
ops_mix = 2 * p * (1 + mid) * arrival(q)
ops_rebate = 2 * (1 + mid) * arrival(q)
premium, reversal = exclusive - mix, rebated - exclusive
assert (ops_mix, ops_rebate) == (F(25, 42), F(5, 7))
assert (premium, reversal) == (F(1, 72), F(19, 42))
assert exclusive - premium / 2 > mix == exclusive - premium > exclusive - 2 * premium
assert rebated - reversal / 2 > exclusive == rebated - reversal > rebated - 2 * reversal
joint_r, joint_e = rebated + ops_rebate, exclusive + buyer - fee
assert (joint_r, joint_e, joint_r - joint_e) == (F(13, 6), F(9, 8), F(25, 24))
assert joint_r - F(25, 24) == joint_e
assert cash - setup - 2 * rebate == F(20, 21) < joint_r - joint_e
closed_e = exclusive - premium, buyer - fee, premium
closed_r = rebated - 2 * premium, ops_rebate, 2 * premium
assert closed_e == (F(71, 72), F(1, 8), F(1, 72)) and sum(closed_e) == joint_e
assert closed_r == (F(359, 252), F(5, 7), F(1, 36)) and sum(closed_r) == joint_r

toll, extra = F(1, 4), F(1, 2)
k = min(toll + delay, open_quote(F(7, 8)), joint)
h_e, h_r = k, 2 * k + extra
assert (h_e, h_r, h_r - h_e) == (F(3, 16), F(7, 8), F(11, 16))
assert (exclusive - h_e, rebated - h_r) == (F(13, 16), F(97, 168))
assert mix > exclusive - h_e > rebated - h_r and h_r - h_e < joint_r - joint_e
assert setup + pilot_cost + h_e <= cash + fee and setup + 2 * rebate + h_r <= cash
closed_lab, closed_oem = -2 * (toll + delay) - extra, 2 * toll
assert closed_lab + closed_oem == -2 * delay - extra

rho_star = fee / buyer
floor = mix - ordinary
assert rho_star == F(4, 5) and buyer * rho_star == fee
assert buyer * F(3, 4) < fee < buyer * F(5, 6)
assert floor == F(35, 72) and ordinary + floor == mix
assert floor < fee < buyer and floor + premium == fee
assert ordinary + (floor + h_e) - h_e == mix and floor + h_e > buyer
assert residual(F(1, 2), d) == residual(F(7, 8), F(2, 3)) == F(1, 2)
sla = buyer - floor
assert sla == F(5, 36) and buyer - sla == floor and buyer - F(1, 8) == fee
assert buyer - sla / 2 > floor > buyer - 2 * sla
print("PASS: frozen contracts, donor thresholds, local anchor, interface choices, rents, cash and SLA")
