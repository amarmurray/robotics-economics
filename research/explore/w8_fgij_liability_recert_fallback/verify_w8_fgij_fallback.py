"""Exact synthetic normalized witnesses for urgent delivery and inspection."""
from fractions import Fraction as F

zero, one, half = F(0), F(1), F(1, 2)
step = F(1, 100)
deadline, repair, trip = one, F(1, 4), F(1, 4)
slot = F(1, 4)
gap_cut = deadline - repair - trip
assert gap_cut == half
assert repair + slot + (gap_cut - slot) + trip == deadline
assert repair + gap_cut - step + trip < deadline < repair + gap_cut + step + trip
gap, cycle = F(5, 8), F(4)
tech, auth, first = (one - t / cycle for t in (repair, repair + gap, repair + gap + trip))
assert tech > auth > first and tech - first == (gap + trip) / cycle
assert one - repair / cycle == one - (repair + zero + zero) / cycle


def delivered(eligible, clear, journey):
    return F(max(eligible, clear) + journey <= deadline)


def urgent(blocked, quick, clearance=F(5, 8)):
    porter = spare = zero
    for route, weight in ((zero, one - blocked), (clearance, blocked)):
        porter += weight * delivered(F(1, 8), route, half)
        spare += weight * (quick * delivered(half, route, trip)
                           + (one - quick) * delivered(one, route, trip))
    return porter, spare


for quick in (F(1, 3), F(2, 3), one):
    cut = one - quick
    assert urgent(cut, quick) == (quick, quick)
    assert urgent(cut + step, quick)[0] < quick
    if cut > zero:
        assert urgent(cut - step, quick)[0] > quick
assert urgent(one, F(1, 3), half) == (one, F(1, 3))
assert urgent(one, one, F(3, 4)) == (zero, one)
assert urgent(one, one, F(3, 4) + step) == (zero, zero)
assert delivered(one, zero, trip) == zero  # shared firmware inhibit
assert F(1, 4) < F(1, 2) and urgent(F(1, 4), F(2, 3)) == (F(3, 4), F(2, 3))

base_cost, alternative, success, review_cost = one, F(2), half, F(1, 4)
for delay, ceiling in ((gap_cut, F(3, 2)), (gap, one)):
    uncovered_loss = F(2) * F(1, 4) * F(repair + delay + trip > deadline)
    rent_cut = alternative + review_cost / success - base_cost - uncovered_loss
    assert rent_cut == ceiling
    for move in (-step, zero, step):
        saving = max(zero, base_cost + ceiling + move + uncovered_loss - alternative)
        assert success * saving - review_cost == success * move

avoidable_fee, future_loss = F(5, 4), F(2) * F(1, 4)
remaining_gap = base_cost + future_loss - alternative
assert success * max(zero, remaining_gap + avoidable_fee) - review_cost == F(1, 8)
assert success * max(zero, remaining_gap) - review_cost == -F(1, 4)  # prepaid fee cancels
discounted_loss = half * future_loss
assert alternative + review_cost / success - base_cost - discounted_loss == avoidable_fee

run, overhead, release, duty = F(4), half, half, F(5, 6)


def ready(d, extra=zero, cover=zero):
    return (run + cover) / (run + overhead + d + extra)


release_cut = run / duty - run - overhead
assert release_cut == F(3, 10) and ready(release_cut) == duty
assert ready(release_cut - step) > duty > ready(release_cut + step)
assert ready(zero) == F(8, 9) > duty > ready(release) == F(4, 5)
need_cover = duty * (run + overhead + release) - run
assert need_cover == F(1, 6) and ready(release, cover=need_cover) == duty
assert ready(release_cut - step, extra=step) == duty
assert need_cover / (run + overhead + release) == F(1, 30)

air = F(16) * F(1, 4) / (F(1, 4) + F(1, 4))
ground = F(3) * ready(release)
ground_slope = ready(release) / ((one + half) * (F(1, 5) + F(1, 20)))


def drone(y):
    return F(3, 4) * min(air * y / F(4), one, F(2, 3))


def mixed(x):
    return min(air * x / F(4), one, ground_slope * (one - x), F(4, 3))


def gross(x):
    return F(4) * mixed(x) - (F(3, 4) - x / F(2))


best = one - one / ground_slope
small = F(2, 3) * F(4) / air
aq = min(ground / F(4), one, F(4, 3))
assert (air, ground, half * air + (one + half) * mixed(half)) == (F(8), F(12, 5), F(11, 2))
assert (drone(one), aq, mixed(half)) == (half, F(3, 5), one)
assert best == F(17, 32) and gross(best - step) < gross(best) > gross(best + step)
def drone_value(y):
    return F(4) * drone(y) - y / F(4)


assert small == F(1, 3) and drone(small) == drone(one)
assert drone_value(small - step) < drone_value(small) > drone_value(small + step)
assert (drone_value(one), drone_value(small)) == (F(7, 4), F(23, 12))
pq = F(4) * aq - F(3, 4)
budget, drone_fn, cold_fn = half, F(1, 8), F(1, 16)
liability_cut, cold_cut = budget / drone_fn, budget / cold_fn
assert (liability_cut, cold_cut) == (F(4), F(8))
assert (liability_cut - step) * drone_fn < budget == liability_cut * drone_fn
assert (liability_cut + step) * drone_fn > budget


def burden(loss, hot_cost):
    cold = cold_fn * loss
    return min(cold, hot_cost) if cold <= budget else hot_cost


def fee(x, y, loss, hot_cost, require_hot=False):
    ground_charge = burden(loss, hot_cost)
    mixed_charge = hot_cost if require_hot else ground_charge
    rivals = [pq - ground_charge]
    if loss * drone_fn <= budget:
        rivals.append(drone_value(y) - loss * drone_fn)
    return gross(x) - mixed_charge - max(rivals)


menus = ((half, one), (best, one), (half, small))
assert tuple(fee(x, y, zero, zero) for x, y in menus) == (F(7, 4), F(113, 64), F(19, 12))
assert (gross(half), gross(best), pq) == (F(7, 2), F(225, 64), F(33, 20))
assert burden(F(2), F(1, 8) - step) < burden(F(2), F(1, 8)) == burden(F(2), F(1, 8) + step)
assert burden(cold_cut, one) == budget and burden(cold_cut + step, one) == one
assert tuple(fee(x, y, F(2), F(1, 16)) for x, y in menus) == (F(37, 20), F(597, 320), F(85, 48))
for x, y, switch in ((half, one, F(4, 5)), (best, one, F(4, 5)), (half, small, F(32, 15))):
    cap = gross(x) - pq
    assert fee(x, y, switch - step, zero) < cap == fee(x, y, switch, zero)
    assert fee(x, y, switch + step, zero) == cap
    assert fee(x, y, liability_cut + step, one) == cap
assert fee(half, small, liability_cut, one) == F(11, 6) < fee(half, small, liability_cut + step, one)
assert fee(half, one, F(2), F(1, 4), True) == fee(half, one, F(2), F(1, 4)) - F(1, 8)
for x, y in menus:
    loss, cost = F(2), F(1, 16)
    ceiling = fee(x, y, loss, cost)
    net = gross(x) - cost - ceiling
    assert net + step > max(pq - cost, drone_value(y) - loss * drone_fn) == net > net - step
print("Synthetic normalized witnesses pass. Gate gap", gap_cut, "| cold/warm blockage ties", F(2, 3), F(1, 3))
print("ADD", drone(one), aq, mixed(half), "| release", release_cut, "| drone liability", liability_cut)
print("Zero-wedge fee ceilings", *(fee(x, y, zero, zero) for x, y in menus))
