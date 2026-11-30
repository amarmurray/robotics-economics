"""Exact checks for synthetic normalized witnesses. Run with python3 -B (assertions enabled)."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def positive(x):
    return max(F(0), x)


def arrival(x):
    return 2 * x / (1 + x)


def gain(x, rivalry, residual):
    delta = arrival(x + q) - arrival(x)
    return (1 + rivalry) * delta + (2 - 2 * rivalry + residual) * q * 2 / (1 + x + q) - w


def bridge(fee, local_a, local_b, pool):
    """Additional jointly assignable cash needed at this closing, after local credits."""
    return positive(positive(fee - local_a) + positive(fee - local_b) - pool)


def max_offer_at_par(local_a, local_b, pool):
    ceilings = rent - access_rent, rent
    local = min(local_a, ceilings[0]) + min(local_b, ceilings[1])
    return min(sum(ceilings), local + pool)


def peak_bridge(due_q1, due_q2, cleared_q1, cleared_q2):
    return max(F(0), due_q1 - cleared_q1, due_q1 + due_q2 - cleared_q1 - cleared_q2)


def ceiling(theta, joint, closed_loss, open_loss=F(0), joint_loss=F(0)):
    alternative = F(1, 8) + (1 - theta) / 2 + open_loss
    if joint is not None:
        alternative = min(alternative, joint + joint_loss)
    return alternative - outage - closed_loss


def fee_bounds(q_lab, q_oem, lab_cost, buyer_loss, rho=F(1)):
    return mix - ordinary + lab_cost, rho * q_lab - q_oem - buyer_loss


zero, one = F(0), F(1)
q, pilot, w, sigma = F(1, 6), F(1, 3), F(2, 3), F(1, 4)
stake, setup, pilot_cost, cash = F(7), F(2), one, F(3)
g0, g1 = gain(zero, sigma, zero), gain(q, sigma, zero)
p = g0 / (g0 - g1)
ordinary = stake * arrival(pilot) - setup - pilot_cost
outside = stake * arrival(pilot) - setup - one
mix = stake * (2 * p * (1 - p) * arrival(q) + p * p * arrival(2 * q)) - setup
rebated = stake * arrival(2 * q) - setup + 2 * g1
posted, q_lab = F(1, 2), F(5, 8)
exclusive = ordinary + posted
assert (g0, g1, p) == (F(5, 42), -F(1, 42), F(5, 6))
assert (exclusive, mix, rebated, ordinary) == (one, F(71, 72), F(61, 42), outside) and outside == posted
assert gain(q, one, zero) == -F(5, 21) < gain(zero, one, zero) == -F(2, 21) < 0
assert stake * arrival(2 * q) - setup + 2 * gain(q, one, zero) == F(43, 42)
assert gain(q, F(1, 6), zero) == 0 and gain(q, F(2, 3), zero) == -F(1, 7)
assert (2 * arrival(2 * q) - w) / (2 * arrival(q)) == F(7, 12)
assert stake * arrival(q) == setup and stake * arrival(pilot) - setup - F(5, 6) == F(2, 3)
delay_net = 2 * arrival(2 * q) - w
assert -gain(zero, one, zero) / (delay_net - gain(zero, one, zero)) == F(2, 9)
assert max(-gain(zero, one, zero), -delay_net) == F(2, 21)
assert (one + 21 * (-g1)) / 6 == sigma and (one + 21 * (-gain(q, one, zero))) / 6 == one
assert (exclusive - mix, rebated - exclusive) == (F(1, 72), F(19, 42))
G, d = F(4, 3), F(1, 6)
first, second = -gain(zero, one, zero) / arrival(q), -gain(q, one, zero) / (arrival(2 * q) / 2)
assert (first, second) == (F(1, 3), F(20, 21))
assert ((first + d) / G, (second + d) / G) == (F(3, 8), F(47, 56))
s = G / 2 - d
assert gain(zero, one, s) / (gain(zero, one, s) - gain(q, one, s)) == F(8, 27)
assert gain(q, one, G * F(7, 8) - d) == F(1, 84) and gain(q, one, second - F(1, 84)) == -F(1, 336)
assert gain(q, one, G - d) == F(3, 56) and gain(q, one, second) == 0
own = gain(q, one, G)
peer = 2 * (arrival(2 * q) - arrival(q)) + G * (arrival(2 * q) / 2 - arrival(q))
assert (own, peer, own + peer) == (F(2, 21), F(8, 21), F(10, 21))
share = own / peer
assert share == F(1, 4) and own + share * peer == F(4, 21) and peer + own / 2 < peer + one * own == F(10, 21)
assert -gain(q, one, zero) / (G / 4) == F(5, 7) and gain(q, one, F(5, 7) * G) == 0

high, low, joint, outage = F(7, 8), F(1, 2), F(1, 4), F(1, 16)
assert F(1, 8) + (1 - F(3, 4)) / 2 == joint


def cutoffs(loss):
    return ceiling(high, joint, loss), ceiling(low, joint, loss), ceiling(low, None, loss)


assert cutoffs(zero) == (F(1, 8), F(3, 16), F(5, 16)) and ceiling(high, None, zero) == F(1, 8)
rig = ceiling(high, joint, zero) + outage
burden_r = 2 * rig + F(1, 2)
lab_e, lab_r = exclusive - rig, rebated - burden_r
gap = lab_e - lab_r
rent = (1 + sigma) * arrival(q)
access_rent = (1 + sigma) * arrival(pilot) - posted
assert (lab_e, lab_r, gap) == (F(13, 16), F(97, 168), F(79, 336))
assert gap == burden_r - rig - F(19, 42) and cash - setup + 2 * g1 == F(20, 21)
assert rebated + 2 * rent - exclusive - access_rent == F(25, 24)
assert lab_r + 2 * rent - lab_e - access_rent == F(17, 48)
fee, cap = F(1, 8), F(1, 9)
assert fee < rent - access_rent == F(13, 56) < rent == F(5, 14)
assert 2 * cap < gap and gap / 2 == F(79, 672) and mix > lab_r + 2 * fee == F(139, 168)
assert lab_r + 2 * fee - lab_e == F(5, 336)
assert bridge(fee, zero, zero, 2 * fee) == 0 and rent - access_rent - 2 * fee == -F(1, 56)
short = fee - cap
need = bridge(fee, cap, cap, zero)
assert short == F(1, 72) and need == 2 * short == F(1, 36)
assert bridge(fee, cap, cap, need) == 0 < bridge(fee, cap, cap, need - short)
negotiated = gap - 2 * cap
assert negotiated == F(13, 1008) and lab_r + 2 * cap + negotiated == lab_e
assert lab_r + 2 * cap + short - lab_e == F(1, 1008)
assert bridge(fee, cap + short, cap, zero) == short and bridge(fee, cap + short, cap, short) == 0
assert bridge(fee, cap + need, cap, zero) == short and bridge(fee, cap + short, cap + short, zero) == 0
face = F(1, 12)
assert need / face == F(1, 3) and negotiated / face == F(13, 84)
assert bridge(fee, cap, cap, face / 3) == 0 < bridge(fee, cap, cap, face / 4)
assert max_offer_at_par(cap, cap, negotiated) == gap < max_offer_at_par(cap, cap, short)
assert max_offer_at_par(cap, cap, zero) < gap < max_offer_at_par(cap + need, cap, zero)
assert peak_bridge(need, zero, short, short) == short and peak_bridge(short, short, short, short) == 0
assert peak_bridge(need, zero, zero, need) == need

floor, value = fee_bounds(q_lab, zero, zero, zero)
assert (floor, posted / value, value - floor, value - posted) == (F(35, 72), F(4, 5), F(5, 36), F(1, 8))
assert fee_bounds(q_lab, zero, zero, zero, F(4, 5))[1] == posted
assert value - p * rent == F(55, 168) < floor
q_oem, claw, trigger = F(1, 16), F(1, 8), F(1, 4)
loss = trigger * claw
lower, upper = fee_bounds(q_lab, q_oem, outage, loss)
headroom = value - q_oem - floor
assert headroom == F(11, 144) and outage < headroom < outage + loss < rig < joint
critical_face = (headroom - outage) / trigger
assert critical_face == F(1, 18) and fee_bounds(q_lab, q_oem, outage, trigger * critical_face) == (lower, lower)
assert lower > upper and cutoffs(loss) == (F(3, 32), F(5, 32), F(9, 32))
assert ceiling(low, joint, loss, loss, loss) == ceiling(low, joint, zero)
premium = trigger * F(1, 36)
lo, hi = fee_bounds(q_lab, q_oem, outage + premium, zero)
price = (lo + hi) / 2
assert premium == F(1, 144) and price == F(161, 288) and price - lo == hi - price == F(1, 288)
assert max(outage + F(1, 36), outage + premium) <= price and setup + pilot_cost == cash
assert (headroom - outage - premium) / trigger == F(1, 36)
cert_lo, cert_hi = fee_bounds(q_lab, q_oem, outage + premium, trigger * F(1, 36))
assert cert_lo == cert_hi and lo < hi
assert all(k >= headroom for k in (rig, joint))  # Closed signer unavailable.
assert ceiling(low, joint, zero, zero, F(1, 16)) == F(1, 4)
print("Verified synthetic normalized witnesses for Workstream K, W7-2 and W8-1.")
