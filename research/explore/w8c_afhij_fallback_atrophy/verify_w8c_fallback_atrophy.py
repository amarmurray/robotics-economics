"""Verify the route-qualified fallback witness from the repository root."""
from fractions import Fraction as F
Z, O, TWO = map(F, (0, 1, 2))
H, Q, E, BLOCK = F(1, 2), F(1, 4), F(1, 8), F(5, 8)
TAG = "[SYNTHETIC NORMALIZED WITNESS]"

def cases(*groups):
    rows = [()]
    for group in groups:
        rows = [row + (value,) for row in rows for value in group]
    return rows

def best_face(costs):
    gaps = tuple(c - min(costs) for c in costs)
    for weights in cases(*[(Z, O)] * len(gaps)):
        gap = sum(w * g for w, g in zip(weights, gaps))
        assert (gap == Z) == all(g == Z for w, g in zip(weights, gaps) if w)
    return {i for i, gap in enumerate(gaps) if gap == Z}

def trips(eligible, block):
    first = max(eligible, block) + H
    last = max(O, first + H) + H if first <= O else max(O, eligible, block) + H
    return first, last

def metrics(dose, stock, z, carry, p=Q, b=Z, alpha=H):
    routes = [(w, trips(E + alpha * (O - dose), block)) for w, block in ((O - b, Z), (b, BLOCK))]
    manual = sum(w * (first <= O) for w, (first, _) in routes)
    miss = (O - manual) * (O - stock * z)
    # A ward draw can only free the crew earlier on these routes.
    # Refusing the last trip and taking it cost the same. Use receipts to break the tie.
    last = sum(w * max((Z, Z), (Z, F(finish <= TWO)))[1] for w, (_, finish) in routes)
    receipts = O - H * dose + (O - p) * TWO + p * (O - miss + last)
    return receipts, (O + H) * dose + stock * carry + TWO * p * miss, miss

dose_star = O - (O - H - E) / H
assert O - H - E == F(3, 8) and dose_star == Q and trips(E + F(3, 8), Z)[0] == O
for dose, block in cases((Z, E, Q, H, O), (Z, BLOCK)):
    first, last = trips(E + H * (O - dose), block)
    assert (first <= O) == (block == Z and dose >= dose_star) and last <= TWO
assert trips(E + H, Z) == (F(9, 8), F(3, 2)) and trips(E + H * (O - Q), Z) == (O, TWO)
for block, interval in cases((Z, BLOCK), (Z, E / 2, E, O)):
    delay = max(Z, trips(E + H, block)[0] - O)
    assert delay == E and (max(interval, E + H, block) + H <= O + interval) == (interval >= delay)
plain, drilled = metrics(Z, Z, Z, Z), metrics(Q, Z, Z, Z)
assert plain == (F(11, 4), H, O) and drilled == (F(23, 8), F(3, 8), Z)
assert (plain[0] / 3, drilled[0] / 3) == (F(11, 12), F(23, 24))
for b, p in cases((Z, Q, O), (Z, E, F(1, 6), Q, O)):
    assert metrics(Q, Z, Z, Z, p, b)[0] - metrics(Z, Z, Z, Z, p, b)[0] == p * (O - b) - E
assert E / (O - Q) == F(1, 6) and E / Q == H and drilled[1] / plain[1] == F(3, 4)
for discount in (Z, H, F(3, 4), O):
    assert (discount * Q - E > Z) == (discount > H)
    assert (discount * plain[1] - drilled[1] > Z) == (discount > F(3, 4))
first_relief, last_relief = trips(E, Z)
assert (first_relief, last_relief) == (F(5, 8), F(13, 8)) and drilled[1] / Q == F(3, 2)
assert O + (O - Q) * TWO + Q * ((first_relief <= O) + (last_relief <= TWO)) == 3
for fee in (Z, O, F(3, 2), TWO, F(5, 2)):
    call = (-fee, O) >= (-TWO, Z)  # maximize saving, then timely receipts
    assert call == (fee <= TWO) and (Q * min(fee, TWO) < drilled[1]) == (fee < F(3, 2))
for available in (Z, H, O):
    assert (Q * (available + TWO * (O - available)) < drilled[1]) == (available > H)
menu = ((Z, Z), (Q, Z), (Z, O), (Q, O))
for z, carry, b in cases((Z, Q, H, O), (Z, E, F(3, 8), H), (Z, Q, O)):
    costs = tuple(metrics(d, y, z, carry, Q, b)[1] for d, y in menu)
    c = F(3, 8)
    assert costs == (H, c + H * b, carry + H * (O - z), c + carry + H * b * (O - z))
    face = best_face(costs)
    if b == Z:
        assert (2 in face) == (carry <= z / 2 - E) and (1 in face) == (carry >= z / 2 - E)
        assert (3 in face) == (carry == Z and 1 in face) and 0 not in face
assert metrics(Z, O, O - Q, E) == (F(47, 16), Q, Q) and drilled[0] == F(46, 16)
assert Q * Q == F(1, 16) and metrics(Z, O, Z, E)[2] == O
for q in (-E, Z, E, Q, Q + E):
    cells = (q, Q - q, H - q, H - Q + q)  # blocked/unmatched, blocked/matched, clear/unmatched, clear/matched
    assert (min(cells) >= Z) == (Z <= q <= Q) and sum(cells) == O
    assert cells[0] + cells[1] == Q and cells[0] + cells[2] == H
assert metrics(Q, O, H, E, b=Q)[2] == Q * H == E

def review(stay, alternate):
    return Q + H * (stay + min(stay, alternate))

def renewal(miss, t):
    alt, base = O + H + TWO * miss, O + TWO * miss * (O - t)
    cap = alt + Q / H - base
    assert cap == O + TWO * t * miss and Z < cap < 4
    for quote in (Z, cap / 2, alt - base, cap, (cap + 4) / 2, F(4)):
        stay = base + quote
        bill = review(stay, alt)
        assert (bill < stay) == (quote > cap) and (bill == stay) == (quote == cap)
        assert (bill == Q + stay) == (stay <= alt) and (bill == Q + H * (stay + alt)) == (alt <= stay)
        assert (quote if quote <= cap else H * quote) <= max(cap, TWO)
    return cap
fresh = metrics(Z, Z, Z, Z, b=Q, alpha=Z)[2]
stale = metrics(Z, Z, Z, Z, b=Q)[2]
lift = ((O - Q, Z), (Q, BLOCK))
g_star = O - Q - Q
early, late = (sum(w * (max(Q + g, b) + Q <= O) for w, b in lift) for g in (g_star, BLOCK))
assert (g_star, early, late, fresh, stale) == (H, O, Z, Q, O)
assert fresh == metrics(Q, Z, Z, Z, b=Q)[2]
assert tuple(renewal(fresh, t) for t in (early, H, late)) == (F(3, 2), F(5, 4), O)
assert tuple(renewal(stale, t) for t in (early, H, late)) == (F(3), TWO, O)
for d, y, z, t in cases((Z, Q), (Z, O), (Z, H, O), (Z, H, O)):
    renewal(metrics(d, y, z, E, b=Q)[2], t)
for cap, quote, profit in ((renewal(fresh, early), F(4), TWO), (renewal(stale, early), F(3), F(3))):
    choices = ((cap, cap), (TWO, F(4)))
    assert max(choices) == (profit, quote)
joint = []
for d, y in menu:
    miss = metrics(d, y, H, E, b=Q)[2]
    cap = renewal(miss, O)
    winners = best_face((-cap, -TWO))
    fees = [(cap, F(4))[i] for i in sorted(winners)]
    bills = [min(O + r, review(O + r, O + H + TWO * miss)) for r in fees]
    joint.append(tuple((O + H) * d + E * y + Q * bill for bill in bills))
assert joint == [(O,), (F(21, 16),), (F(7, 8), F(9, 8)), (F(45, 32),)]
low, high = joint[2]
assert (O - low) / (high - low) == H
for share in (Z, Q, H, O - Q, O):
    face = best_face((O, joint[1][0], low + share * (high - low), joint[3][0]))
    assert face == ({2} if share < H else {0} if share > H else {0, 2})

def roster(p, collision, ready):
    calls = TWO * p
    served = (Z, ready * (calls - collision), ready * calls)
    costs = tuple(w + 4 * (calls - w) + F(2, 3) * (i == 2) for i, w in enumerate(served))
    return costs, tuple(TWO - calls + w for w in served)
ready = O - metrics(Z, Z, Z, Z, alpha=Z)[2]
old, old_jobs = roster(F(1, 3), F(1, 9), ready)
new, new_jobs = roster(Q, Q, ready)
tie, _ = roster(Q, F(2, 9), ready)
assert ready == O and old == (F(8, 3), O, F(4, 3)) and new == (TWO, F(5, 4), F(7, 6))
assert [best_face(row) for row in (old, new, tie)] == [{1}, {2}, {1, 2}]
assert (old_jobs[1], new_jobs[2], old[1] / old_jobs[1], new[2] / new_jobs[2]) == (F(17, 9), TWO, F(9, 17), F(7, 12))
for ready, collision in cases((Z, Q, H, O), (Z, F(2, 9), Q)):
    costs, _ = roster(Q, collision, ready)
    assert costs[2] - costs[1] == F(2, 3) - 3 * ready * collision
upfront, later = Q + H + E, Q + O + 4
assert (upfront, later, upfront + later) == (F(7, 8), F(21, 4), F(49, 8)) and upfront + later <= 8
assert dose_star <= Q < H + E
retain, switch, cash = O + F(5, 4), O + H, F(9, 4)
stay, alt = retain + TWO * fresh, switch + TWO * fresh
assert (stay, alt, stay - review(stay, alt)) == (F(11, 4), TWO, E)
assert (retain, Q + switch, Q + retain) == (F(9, 4), F(7, 4), F(5, 2))
assert max(retain, Q + switch) <= cash < Q + retain
print(TAG, "accepted totals", plain[0], drilled[0], "| outage tie", E, "| drill dose", dose_star)
print(TAG, "stock eligibility tie at carry 1/8:", H, "| worst urgent losses", TWO * plain[2], TWO * drilled[2])
print(TAG, "fresh/stale timely-vendor review ceilings", renewal(fresh, O), renewal(stale, O))
print(TAG, "late-vendor ceilings", renewal(fresh, Z), renewal(stale, Z), "| roster tie", F(2, 9))
print(TAG, "stock-only and no-protection tie at high-fee probability", H)
