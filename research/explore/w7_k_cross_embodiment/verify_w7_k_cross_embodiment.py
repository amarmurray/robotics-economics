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
    u, b = 3 - rivalry, 1 + rivalry
    return b * (arrival(peer + q) - arrival(peer)) + (u - b) * q / denominator(peer + q)


def royalty(theta, downtime, order=True):
    return max(zero, theta * F(4, 3) - downtime) if order else zero


def slot_net(peer, payment):
    return donor_gain(peer, one) - w + payment * q / denominator(peer + q)


# KX1: technical endpoint, original payment rights, no added qualification bill.
mid = F(1, 4)
base_g0, base_g1 = donor_gain(zero, mid) - w, donor_gain(q, mid) - w
p = base_g0 / (base_g0 - base_g1)
assert (base_g0, base_g1, p) == (F(5, 42), -F(1, 42), F(5, 6))
ordinary = stake * arrival(pilot) - setup - pilot_cost
outside = stake * arrival(pilot) - setup - one
mix = stake * (2 * p * (1 - p) * arrival(q) + p * p * arrival(2 * q)) - setup
rebate, high_rebate = -base_g1, w - donor_gain(q, one)
rebated = stake * arrival(2 * q) - setup - 2 * rebate
buyer, exclusive = (1 + mid) * arrival(pilot), ordinary + fee


def lab_profits(per_build, cutover, pilot_invoice):
    return exclusive - per_build - arrival(pilot) * pilot_invoice, mix, rebated - 2 * per_build - cutover


nested = royalty(one, zero, order=False)
assert nested == 0 and slot_net(q, nested) < slot_net(zero, nested) < 0
assert lab_profits(zero, zero, zero) == (one, F(71, 72), F(61, 42)) and ordinary == outside == fee
assert setup + pilot_cost == cash and stake * arrival(q) - setup == 0
assert (buyer, buyer - fee, rebate, high_rebate) == (F(5, 8), F(1, 8), F(1, 42), F(5, 21))
assert stake * arrival(2 * q) - setup - 2 * high_rebate == F(43, 42)
assert royalty(one, zero) == F(4, 3) and slot_net(q, royalty(one, zero)) == F(2, 21)
d = F(1, 6)
assert slot_net(q, royalty(one, d)) == F(3, 56)

# KX2: marginal donors, target performance and the separate local pilot.
weights = q / denominator(q), q / denominator(2 * q)
assert weights == (F(2, 7), F(1, 4))
first, second = -slot_net(zero, zero) / weights[0], high_rebate / weights[1]
assert (first, second) == (F(1, 3), F(20, 21))
theta_low, theta_high = (first + d) / F(4, 3), (second + d) / F(4, 3)
assert (theta_low, theta_high) == (F(3, 8), F(47, 56))
assert slot_net(zero, royalty(F(1, 4), d)) < 0 == slot_net(zero, royalty(theta_low, d))
s = royalty(F(1, 2), d)
g0, g1 = slot_net(zero, s), slot_net(q, s)
assert (g0, g1, g0 / (g0 - g1)) == (F(1, 21), -F(19, 168), F(8, 27))
assert slot_net(zero, second) > 0 == slot_net(q, royalty(theta_high, d))
assert slot_net(q, royalty(F(7, 8), d)) == F(1, 84) and slot_net(q, second - F(1, 84)) == -F(1, 336)
test_invoice = F(3, 2)
assert (2 + first) * q / denominator(pilot + q) == F(14, 27) < w and test_invoice < 6
assert ordinary - arrival(pilot) * test_invoice == -F(1, 4)
assert exclusive - arrival(pilot) * test_invoice == F(1, 4)


def open_quote(theta):
    return F(1, 8) + (1 - theta) / 2


# KX3: the minimum includes only quotes callable at commitment.
joint, delay = F(1, 4), F(1, 16)
open_high, open_low = open_quote(F(7, 8)), open_quote(F(1, 2))
assert joint == F(1, 6) + F(1, 12) == open_quote(F(3, 4))
assert (open_high, open_low) == (F(3, 16), F(3, 8))
for alternative, binding, withdrawn in ((open_high, F(1, 8), F(1, 8)), (open_low, F(3, 16), F(5, 16))):
    assert min(alternative, joint) - delay == binding and alternative - delay == withdrawn
    assert binding / 2 + delay < min(alternative, joint) < 2 * binding + delay
assert joint < F(1, 4) + delay < open_low and F(1, 4) > joint - F(1, 6)
assert F(1, 8) + 2 * F(1, 16) == 2 * (open_high - delay) and arrival(pilot) * F(1, 4) == F(1, 8)


def funded(caps, charge):
    return min(caps) >= charge


# KX4: separate lab, fleet and OEM accounts, then allow collective closing.
ops_mix, ops_rebate = 2 * p * (1 + mid) * arrival(q), 2 * (1 + mid) * arrival(q)
premium, reversal = exclusive - mix, rebated - exclusive
assert (premium, reversal) == (F(1, 72), F(19, 42))
assert exclusive - premium / 2 > mix == exclusive - premium > exclusive - 2 * premium
assert rebated - reversal / 2 > exclusive == rebated - reversal > rebated - 2 * reversal
joint_r, joint_e = rebated + ops_rebate, exclusive + buyer - fee
assert (joint_r, joint_e, joint_r - joint_e) == (F(13, 6), F(9, 8), F(25, 24))
assert cash - setup - 2 * rebate == F(20, 21) < joint_r - joint_e
closed_e = exclusive - premium, buyer - fee, premium
closed_r = rebated - 2 * premium, ops_rebate, 2 * premium
assert closed_e == (F(71, 72), F(1, 8), F(1, 72)) and sum(closed_e) == joint_e
assert closed_r == (F(359, 252), F(5, 7), F(1, 36)) and sum(closed_r) == joint_r
toll, extra = F(1, 4), F(1, 2)
k = min(toll + delay, open_high, joint)
h_e, h_r = k, 2 * k + extra
lab_e, _, lab_r = lab_profits(k, extra, zero)
assert (h_e, h_r, h_r - h_e) == (F(3, 16), F(7, 8), F(11, 16))
assert (lab_e, lab_r) == (F(13, 16), F(97, 168)) and setup + pilot_cost + h_e <= cash + fee
assert cash - setup - 2 * rebate - h_r == F(13, 168)
assert joint_r - h_r - (joint_e - h_e) == F(17, 48)
gap, transfer, rent = lab_e - lab_r, F(1, 8), ops_rebate / 2
assert gap == h_r - h_e - reversal == F(79, 336)
assert (rent - (buyer - fee), rent) == (F(13, 56), F(5, 14))
assert F(1, 9) < gap / 2 == F(79, 672) < transfer < rent - (buyer - fee)
amended = lab_r + 2 * transfer
assert mix > amended == F(139, 168) and amended - lab_e == F(5, 336)
assert rent - transfer == F(13, 56) > buyer - fee > 0
assert amended + 2 * (rent - transfer) == joint_r - h_r
assert funded((transfer, transfer), transfer) and not funded((transfer, F(1, 9)), transfer)
assert lab_r + 2 * F(1, 9) < lab_e == lab_r + 2 * F(79, 672)
closing_caps = (F(3, 16), F(1, 16))
assert not funded(closing_caps, transfer) and sum(closing_caps) == 2 * transfer > gap
assert closing_caps[0] < rent - (buyer - fee) and closing_caps[1] < rent

# KX5: the lab chooses before pilot commitment, the buyer accepts after it.
rho_star, floor = fee / buyer, mix - ordinary
assert rho_star == F(4, 5) and buyer * F(3, 4) < buyer * rho_star == fee < buyer * F(5, 6)
assert floor == F(35, 72) and floor < fee < buyer and floor + premium == fee
assert ordinary + (floor + h_e) - h_e == mix and floor + h_e > buyer
assert ops_mix / 2 == F(25, 84) and buyer - ops_mix / 2 == F(55, 168) < floor
assert buyer - floor == F(5, 36) and buyer - F(1, 8) == fee

# Non-binding checks: direction, warranty, recipient rights and settlement timing.
assert royalty(F(1, 2), d) == royalty(F(7, 8), F(2, 3)) == F(1, 2)
assert royalty(F(7, 8), d) > second and F(1, 2) - F(1, 3) < first
repair = F(1, 4) * F(1, 4)
assert min(open_high + repair, joint) - delay == F(3, 16)
assert min(open_low, joint + repair) - delay == F(1, 4)
event_toll = F(1, 21)
assert weights[1] * royalty(F(7, 8), d + event_toll) == high_rebate
assert arrival(2 * q) * second == 2 * high_rebate
print("Verified exact Workstream K contract and participation comparisons.")
