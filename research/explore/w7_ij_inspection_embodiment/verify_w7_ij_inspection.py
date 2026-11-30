"""Exact checks for the synthetic normalized witnesses in the companion note."""
from fractions import Fraction as F

one, zero = F(1), F(0)
sites, faults, hours = F(4), one, one
share, false, hidden = F(1, 2), F(1, 2), F(1, 4)
flight, turnaround = F(1, 4), F(1, 4)
air_raw = F(16) * flight / (flight + turnaround)
sweep, targeted = F(3), F(5)
run, upkeep, repair, release = F(4), F(1, 4), F(1, 4), F(1, 2)
true_hours, false_hours = one, one
signed_hours = F(1, 2) + F(1, 4) * one
handoff, fee, value = F(1, 20), F(1, 4), F(4)
air_cost, ground_cost = F(1, 4), F(3, 4)
mixed_cost = share * air_cost + (one - share) * ground_cost


def exposure(readings):
    return faults * min(one, readings / sites)


def ready(delay):
    return run / (run + upkeep + repair + delay)


def drone(false_ratio=false, occluded=hidden):
    batches = min(exposure(air_raw), hours / (true_hours + false_ratio * false_hours))
    return (one - occluded) * batches


def ground(delay):
    return min(exposure(sweep * ready(delay)), hours / signed_hours)


def verified(false_ratio, handoff_time):
    tickets = (one - share) * ready(release) / (one / targeted + handoff_time)
    return min(exposure(share * air_raw), tickets / (one + false_ratio))


def mixed(false_ratio=false, handoff_time=handoff):
    return min(verified(false_ratio, handoff_time), hours / signed_hours)


def plant(add):
    return one - lost_time * (faults - add)


d, q, m = drone(), ground(release), mixed()
quad_raw = sweep * ready(release)
mixed_raw = share * air_raw + (one + false) * verified(false, handoff)
assert (air_raw, mixed_raw, quad_raw) == (F(8), F(11, 2), F(12, 5))
assert air_raw > mixed_raw > quad_raw
assert (air_cost / air_raw, ground_cost / quad_raw) == (F(1, 32), F(5, 16))
assert (d, q, m) == (F(1, 2), F(3, 5), one) and d < q < m
rival = min(q, m)
admitted = min(exposure(air_raw), hours / (true_hours + false * false_hours))
hidden_cut = one - rival / admitted
assert hidden_cut == F(1, 10)
assert drone(false, zero) == F(2, 3) > q == drone(false, hidden_cut) > d
assert drone(zero) == F(3, 4) > q
false_cut = ((one - hidden) * hours / q - true_hours) / false_hours
assert false_cut == F(1, 4) and drone(false_cut) == q < mixed(false_cut)
assert (one - share) * ready(release) / (one / targeted + handoff) == F(8, 5)
assert share * air_raw + F(8, 5) == F(28, 5) < air_raw
assert F(8, 5) > one - hidden and one > one - hidden
assert (mixed(zero), mixed(false), mixed(F(3))) == (one, one, F(2, 5))

sla = F(5, 6)
delay_cut = run * (one / sla - one) - upkeep - repair
assert delay_cut == F(3, 10)
assert ready(zero) == F(8, 9) > ready(delay_cut) == sla > ready(release) == F(4, 5)
lost_time, plant_sla = F(1, 2), F(13, 16)
required = faults - (one - plant_sla) / lost_time
required_ready = sites * required / (faults * sweep)
assert required == F(5, 8) and required_ready == sla
assert required < min(faults, hours / signed_hours)
assert ground(zero) == F(2, 3) and ground(delay_cut) == required
assert plant(ground(zero)) == F(5, 6) > plant(ground(delay_cut)) == plant_sla
assert (plant(d), plant(q), plant(m)) == (F(3, 4), F(4, 5), one)
assert plant(q) < plant_sla < plant(m)

pd, pq = value * d - air_cost, value * q - ground_cost
before_fee = value * m - mixed_cost
gaps = before_fee - pd, before_fee - pq
assert mixed_cost == F(1, 2) and before_fee == F(7, 2)
assert gaps == (F(7, 4), F(37, 20))
assert (pd, pq, before_fee - fee) == (F(7, 4), F(33, 20), F(13, 4))
assert before_fee - fee > pd > pq
assert before_fee - min(gaps) == pd and before_fee - F(2) < pd
need = (max(pd, pq) + mixed_cost + fee) / value
time_cut = (one - share) * ready(release) / ((one + false) * need) - one / targeted
assert need == F(5, 8) and time_cut == F(17, 75)
assert exposure(share * air_raw) > need and hours / signed_hours > need
assert mixed() > need == mixed(false, time_cut) > mixed(false, F(1, 3))
assert value * mixed(false, time_cut) - mixed_cost - fee == pd
unlinked_bound = d + exposure((one - share) * quad_raw)
assert unlinked_bound == F(4, 5)
assert value * (m - unlinked_bound) - fee == F(11, 20) > zero
print("Synthetic normalized witnesses pass: raw D/M/Q", air_raw, mixed_raw, quad_raw)
print("ADD D/Q/M", d, q, m, "| net D/Q/M", pd, pq, before_fee - fee)
print("Cutoffs: false, occlusion, release, fee, handoff", false_cut, hidden_cut,
      delay_cut, min(gaps), time_cut)
