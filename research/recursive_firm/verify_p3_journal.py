"""P3.J exact witnesses and interval certificates; not a solver or gate verdict."""
from fractions import Fraction as F

Z, O = F(0), F(1)
BETA, R, CH, CL = F(3, 4), -F(41, 500), F(7, 50), F(13, 100)
SAVE, STEP, P, U = F(119, 5000), F(1, 5), F(11, 10), F(13, 10)
LO, HI, CASH, RECEIPT = F(49, 100), F(1, 2), F(4), F(1, 2)
KL, KH = CL - SAVE, CH - SAVE


def den(g):
    return (1 - g * g) * (4 - g * g) ** 2


def pi(v, w, g):
    return ((2 - g * g) * v - g * w) ** 2 / den(g)


def mono(v):
    return v * v / 4


def gain(v, w, g):
    return pi(v + STEP, w, g) - pi(v, w, g)


def stage(v, w, g):
    margin = ((2 - g * g) * v - g * w) / (4 - g * g)
    rival = 2 - w + ((2 - g * g) * w - g * v) / (4 - g * g)
    price = 2 - v + margin
    quantity = margin / (1 - g * g)
    assert quantity == ((1 - g) * 2 - price + g * rival) / (1 - g * g)
    assert price == ((1 - g) * 2 + 2 - v + g * rival) / 2
    assert margin * quantity == pi(v, w, g) > Z
    assert -2 / (1 - g * g) < Z and F(41, 40) <= price <= F(3, 2)
    assert quantity < O and 2 - v <= O  # cash bound, including paid inputs


def roots(cost, g, freeze=False, withdraw=False):
    fee = cost if freeze else cost - SAVE
    follows_entry = gain(P, O, g) > fee
    rival_value = pi(O, U if follows_entry else P, g) - cost
    enters = rival_value > Z and not withdraw
    alone = mono(P) + max(Z, mono(U) - mono(P) - fee)
    dual = pi(P, O, g) + max(Z, gain(P, O, g) - fee)
    x = R - cost + BETA * ((dual if enters else alone) - (pi(O, O, g) - cost))
    y = R - cost + BETA * (pi(P, P, g) - max(Z, rival_value))
    assert gain(P, P, g) < fee and gain(O, O, g) < cost
    assert mono(O + STEP) - mono(O) < cost
    assert pi(O, O, g) > cost and CASH - 2 * cost - O > Z
    return x, y, enters, follows_entry


# Declared endpoint histories, not a search over equilibria or parameters.
for g in (LO, HI):
    for v, w in ((O, O), (P, O), (O, P), (P, P), (U, O),
                 (O, U), (U, P), (P, U), (U, U), (O + STEP, O)):
        stage(v, w, g)
assert 2 - HI * (3 - HI * HI) * U == F(17, 80) > Z
assert F(41, 40) * HI + 1 - F(3, 2) == F(1, 80) > Z
assert R == RECEIPT - F(291, 500) and (KL, KH) == (F(531, 5000), F(581, 5000))
assert (pi(O, O, HI), pi(P, O, HI), pi(O, P, HI), pi(P, P, HI)) == (
    F(4, 27), F(361, 1875), F(256, 1875), F(121, 675))
assert pi(O, U, HI) == F(1936, 16875)
assert mono(U) - mono(P) == F(3, 25) > KH
assert gain(P, O, HI) == F(1792, 16875) < KL
assert pi(P, P, HI) < mono(P) and pi(O, O, HI) < mono(O)

high, low = roots(CH, HI), roots(CL, HI)
assert high == (F(581, 360000), -F(197, 2250), False, False)
assert low == (-F(7309, 90000), -F(7421, 90000), True, False)
x, y = high[:2]
mix = x / (x - y)
assert x > Z > y and mix == F(581, 32101)
assert (1 - mix) * x + mix * y == Z and max(low[:2]) < Z
assert roots(CH, HI, freeze=True)[:2] == (-F(89, 72000), y)
assert roots(CL, HI, withdraw=True)[0] == F(4181, 360000) > Z
high_counts = (2, 1 + int(not high[2]), 2)  # SS, split, PP; sole study is strict
assert high_counts == (2, 2, 2) and 2 * int(pi(O, O, HI) > CL) == 2
assert 2 * (1 - mix) ** 2 + 4 * mix * (1 - mix) + 2 * mix ** 2 == 2
assert ((1 - mix) ** 2 + mix ** 2) / 2 + 2 * mix * (1 - mix) == F(1, 2) + mix * (1 - mix)

# Uniform rational interval bounds prove the cutoff and exclude hidden subgames.
h, dl, du = 2 - LO * LO, den(LO), den(HI)
log_bound = (-2 * LO / h - (12 * LO + 5) / (12 - 6 * LO * LO - 5 * LO)
             + 2 * HI / (1 - HI * HI) + 4 * HI / (4 - HI * HI))
assert log_bound == -F(340766716, 10703799795) < Z
assert KL - gain(P, O, HI) == F(1, 135000) and gain(P, O, LO) > KL
assert F(6, 5) ** 2 / dl > CL > F(11229, 10000) ** 2 / du
assert STEP * h * (2 * (h * P - LO * P) + h * STEP) / du < KL
assert STEP * h * (2 * (h - LO) + h * STEP) / du < CL
cc_min, cc_max = pi(O, O, HI), pi(O, O, LO)
pp_max, cp_min = P * P * cc_max, F(6, 5) ** 2 / dl
pc_max = F(144589, 100000) ** 2 / du
base = R - (1 - BETA) * CL
assert base + BETA * (pc_max - cc_min) < Z
assert base + BETA * (pp_max - cp_min) < Z
assert base + BETA * (mono(U) - KL - cc_max) > Z
assert R - CL + BETA * pp_max < Z
restored = roots(CL, LO)
assert restored[0] > Z > restored[1] and restored[2:] == (False, True)
pm = restored[0] / (restored[0] - restored[1])
assert Z < pm < O and (1 - pm) * restored[0] + pm * restored[1] == Z
assert (2, 1 + int(not restored[2]), 2) == (2, 2, 2)
assert ((1 - pm) ** 2 + pm ** 2) / 2 + 2 * pm * (1 - pm) == F(1, 2) + pm * (1 - pm) > F(1, 2)
assert pi(O, P, LO) > CL > pi(O, U, LO)  # tie-entry mixing threshold lies inside (0,1)
print("PASS P3.J: Bertrand best responses; high pure/mixed roots; low unique SS.")
print("PASS P3.J: two-study histories; frozen procedure; held-fixed withdrawal.")
print("PASS P3.J: unique local differentiation cutoff; uniform bounds; concentration identity.")
print("High gains:", high[:2], "mix:", mix, "Low gains:", low[:2])
print("Restored gains:", restored[:2], "mix:", pm)
print("Pending independent scoped Gate B+C; no solver, oracle, NumPy or float arithmetic.")
