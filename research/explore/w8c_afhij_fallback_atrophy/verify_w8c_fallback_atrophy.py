"""Exact checks for route-qualified manual fallback. Run from the repository root."""
from fractions import Fraction as F
from itertools import product
Z, O, TWO = map(F, (0, 1, 2))
H, Q, E = F(1, 2), F(1, 4), F(1, 8)
TAG = "[SYNTHETIC NORMALIZED WITNESS]"

def arrival(dose, alpha, blocked):
    return max(E + alpha * (O - dose), blocked) + H

def timely(dose, alpha, b, stock, z):
    manual = sum(mass * (arrival(dose, alpha, block) <= O)
                 for mass, block in ((O - b, Z), (b, F(5, 8))))
    return O - (O - manual) * (O - stock * z)

def metrics(dose, stock, z, carry, outage=Q, b=Z):
    miss = O - timely(dose, H, b, stock, z)
    return 3 - H * dose - outage * miss, (O + H) * dose + stock * carry + TWO * outage * miss

def best_face(costs):
    """Every mixture's excess is its dot product with these nonnegative coefficients."""
    low = min(costs)
    excess = tuple(c - low for c in costs)
    for support in product((Z, O), repeat=len(costs)):
        gap = sum(s * g for s, g in zip(support, excess))
        assert (gap == Z) == all(g == Z for s, g in zip(support, excess) if s)
    return {i for i, c in enumerate(excess) if c == Z}
dose_star = O - (O - H - E) / H
assert O - H - E == F(3, 8) and dose_star == Q
for dose, block in product((Z, Q / 2, Q, H, O), (Z, F(5, 8))):
    first = arrival(dose, H, block)
    assert (first <= O) == (block == Z and dose >= Q)
    second = max(O, first + H) + H if first <= O else max(O, block, E + H * (O - dose)) + H
    assert second <= TWO
    assert arrival(dose, Z, block) == max(E, block) + H
for block in (Z, F(5, 8)):
    delay = max(Z, arrival(Z, H, block) - O)
    assert delay == E
    for interval in (Z, E / 2, E, O):
        second = max(interval, E + H, block) + H
        assert (second <= O + interval) == (interval >= delay)
assert arrival(Z, F(3, 8), Z) == O < arrival(Z, H, Z)
assert H > Z and O + H > Z  # within each readiness region, extra drill consumes output and cash
for b, stock, z, dose in product((Z, Q, O), (Z, O), (Z, H, O), (Z, Q)):
    manual = (O - b) * (dose >= Q)
    assert timely(dose, H, b, stock, z) == manual + (O - manual) * stock * z
plain, drilled = metrics(Z, Z, Z, Z), metrics(Q, Z, Z, Z)
assert plain == (F(11, 4), H) and drilled == (F(23, 8), F(3, 8))
assert (TWO * (O - timely(Z, H, Z, Z, Z)), TWO * (O - timely(Q, H, Z, Z, Z))) == (TWO, Z)
for b, p in product((Z, Q, O), (Z, E, F(1, 6), Q, O)):
    delta = metrics(Q, Z, Z, Z, p, b)[0] - metrics(Z, Z, Z, Z, p, b)[0]
    assert delta == p * (O - b) - E
assert E / (O - Q) == F(1, 6)
menu = ((Z, Z), (Q, Z), (Z, O), (Q, O))
for z, carry in product((Z, Q, H, O), (Z, E, F(3, 8), H)):
    costs = tuple(metrics(d, y, z, carry)[1] for d, y in menu)
    assert costs == (H, F(3, 8), carry + (O - z) / 2, F(3, 8) + carry)
    face = best_face(costs)
    assert (2 in face) == (carry <= z / 2 - E)
    assert (1 in face) == (carry >= z / 2 - E)
    assert (3 in face) == (carry == Z and 1 in face)
    assert 0 not in face and costs[2] - costs[0] == carry - z / 2
    assert carry != E or (costs[2] < costs[1]) == (z > H)
for b, z in product((Z, Q, O), (Z, H, O)):
    costs = tuple(metrics(d, y, z, E, Q, b)[1] for d, y in menu)
    assert costs[3] - costs[1] == E - H * b * z
    assert costs[3] - costs[2] == F(3, 8) - H * (O - b) * (O - z)
    best_face(costs)
assert timely(Z, H, Z, O, Z) == Z and timely(Q, H, Z, Z, Z) == O

def review(stay, alternate):
    return Q + H * (stay + min(stay, alternate))

def renewal(miss, t):
    alternative = O + H + TWO * miss
    base = O + TWO * miss * (O - t)
    ceiling = alternative + Q / H - base
    assert ceiling == O + TWO * t * miss
    for quote in (Z, ceiling / 2, alternative - base, ceiling, (ceiling + 4) / 2, F(4)):
        incumbent = base + quote
        # Off-path successful review permits acceptance or refusal. Failure retains incumbent.
        review_cost = review(incumbent, alternative)
        assert (review_cost < incumbent) == (quote > ceiling)
        assert (review_cost == incumbent) == (quote == ceiling)
        assert (review_cost == Q + incumbent) == (incumbent <= alternative)
        assert (review_cost == Q + H * (incumbent + alternative)) == (alternative <= incumbent)
        revenue = quote if quote <= ceiling else H * quote
        assert revenue <= max(ceiling, TWO)
    # Linear on each quote interval. Both upper endpoints are attainable, with stay on a tie.
    assert Z < ceiling < 4 and min(O, H) > Z
    winners = best_face((-ceiling, -TWO))
    assert (0 in winners) == (ceiling >= TWO) and (1 in winners) == (ceiling <= TWO)
    return ceiling
fresh = O - timely(Q, H, Q, Z, Z)
stale = O - timely(Z, H, Q, Z, Z)
assert fresh == O - timely(Z, Z, Q, Z, Z)  # zero atrophy gives the W8-2 qualified porter
g_star = O - Q - Q  # deadline minus technical repair and post-release traversal
lift = ((O - Q, Z), (Q, F(5, 8)))
early, late = (sum(w * (max(Q + gap, b) + Q <= O) for w, b in lift) for gap in (g_star, F(5, 8)))
assert g_star == H and (early, late, fresh, stale) == (O, Z, Q, O)
assert tuple(renewal(fresh, t) for t in (early, H, late)) == (F(3, 2), F(5, 4), O)
assert tuple(renewal(stale, t) for t in (early, H, late)) == (F(3), TWO, O)
for dose, stock, z, t in product((Z, Q), (Z, O), (Z, H, O), (Z, H, O)):
    renewal(O - timely(dose, H, Q, stock, z), t)
joint = []
for d, y in menu:
    m = O - timely(d, H, Q, y, H)
    cap = renewal(m, O)
    fees = (cap, F(4))
    chosen = best_face((-cap, -TWO))
    conditional = [min(O + r, review(O + r, O + H + TWO * m)) for i, r in enumerate(fees) if i in chosen]
    joint.append(tuple((O + H) * d + E * y + Q * bill for bill in conditional))
assert joint == [(O,), (F(21, 16),), (F(7, 8), F(9, 8)), (F(45, 32),)]
low, high = joint[2]
assert (O - low) / (high - low) == H and O < min(joint[1] + joint[3])
for high_share in (Z, Q, H, O - Q, O):
    stock_bill = low + high_share * (high - low)
    winners = best_face((O, joint[1][0], stock_bill, joint[3][0]))
    assert winners == ({2} if high_share < H else {0} if high_share > H else {0, 2})

def roster(p, collision, ready):
    calls = TWO * p
    served = (Z, ready * (calls - collision), ready * calls)
    # A missed call costs four and each completion costs one. The second roster slot costs 2/3.
    cost = tuple(w + 4 * (calls - w) + F(2, 3) * (i == 2) for i, w in enumerate(served))
    return cost, tuple(TWO - calls + w for w in served)
ready = timely(Z, Z, Z, Z, Z)
old, old_jobs = roster(F(1, 3), F(1, 9), ready)
new, new_jobs = roster(Q, Q, ready)
tie, _ = roster(Q, F(2, 9), ready)
assert ready == O and old == (F(8, 3), O, F(4, 3)) and new == (TWO, F(5, 4), F(7, 6))
assert [best_face(row) for row in (old, new, tie)] == [{1}, {2}, {1, 2}]
assert (old_jobs[1], new_jobs[2]) == (F(17, 9), TWO)
assert old[1] / old_jobs[1] == F(9, 17) and new[2] / new_jobs[2] == F(7, 12)
for ready, collision in product((Z, Q, H, O), (Z, F(2, 9), Q)):
    costs, _ = roster(Q, collision, ready)
    assert costs[2] - costs[1] == F(2, 3) - 3 * ready * collision
# Cash debits on the paying claimant's own dates; physical losses are not cash fees.
for dose, stock in menu:
    drill_stock = dose + stock * (H + E)
    assert 8 - drill_stock >= Q + O + 4
assert Q + O + 4 == F(21, 4)
assert Q >= dose_star and Q < H + E

print(TAG, "accepted totals", plain[0], drilled[0], "| outage tie", E, "| drill dose", Q)
print(TAG, "stock eligibility tie at carry 1/8:", H, "| worst urgent losses", TWO, Z)
print(TAG, "fresh/stale timely-vendor review ceilings", renewal(fresh, O), renewal(stale, O))
print(TAG, "late-vendor ceilings", renewal(fresh, Z), renewal(stale, Z), "| roster tie", F(2, 9))
print(TAG, "stock-only and no-protection tie at high-fee probability", H)
