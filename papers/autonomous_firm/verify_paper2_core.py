"""Exact finite witnesses for Paper 2. Run with Python 3, with assertions enabled."""
from fractions import Fraction as F


def positive(x):
    return max(F(0), x)


def check_b1_timing():
    law = ((0, F(1, 4)), (2, F(1, 2)), (4, F(1, 4)))
    for trace, result in ((lambda x: x != 2, F(1, 4)), (lambda x: x == 2, -F(1, 4))):
        p = sum(w for x, w in law if trace(x))
        joint = sum(x*w for x, w in law if trace(x))
        covariance = joint - p*sum(x*w for x, w in law)
        option = sum(w*positive(2-x) for x, w in law if trace(x))
        correction = sum(w*positive(x-2) for x, w in law if trace(x))
        assert (p, joint/p, covariance) == (F(1, 2), 2, 0)
        assert option - F(1, 4) == correction - covariance - F(1, 4) == result
        assert p*positive(2-joint/p) == 0
    assert tuple(F(24-x, 2)-7 for x in (2, 10, 18)) == (4, 0, -4)


def check_b2_tariffs():
    speed = (F(1), F(2))
    demand = tuple(4-2/q for q in speed)
    assert demand == (2, 3) and tuple(d/q for d, q in zip(demand, speed)) == (2, F(3, 2))
    for q, profits in zip(speed, ((2, 2, 2, 2), (1, 3, 3, F(5, 2)))):
        hours = 2/q
        receipts = (2*hours, 1+F(3, 2)*2, 4, hours+2+(2-hours)/2)
        assert tuple(t-hours for t in receipts) == profits
    assert (1-F(3, 4), F(1, 2)-F(3, 4)) == (F(1, 4), -F(1, 4))


def check_b3_windows():
    def lead(n):
        return F(1, 2)**n - F(1, 4)**n
    assert tuple((lead(n)+lead(n+1))/2 for n in (0, 1, 2)) == (F(1, 8), F(7, 32), F(19, 128))
    assert lead(1) == F(1, 4) and F(3, 4)-F(3, 4)**2 == F(3, 16)
    assert all(lead(n) == F(1, 2)**n-(F(1, 2)**n)**2 for n in (1, 2, 3))
    h, g, rival = F(1, 4), F(1, 2), F(3, 4)
    assert g*(F(3, 4)-F(1, 2))*(1-h-g+g*rival) == F(5, 64)
    ordinary = fast = F(1)
    premiums = []
    for n, hazard in enumerate((F(1, 2), F(1, 3), F(7, 8)), 1):
        ordinary *= F(3, 4)
        fast *= 1-hazard
        premiums.append((ordinary-fast)*F(3, 4)**n)
    assert premiums == [F(3, 16), F(33, 256), F(657, 4096)]
    fee = F(9, 64)
    assert lead(0) == 0 and premiums[0] > fee > premiums[1] and premiums[2] > fee
    assert (ordinary, fast) == (F(27, 64), F(1, 24))
    assert ordinary*F(4, 5)*F(3, 4)**4 == F(2187, 20480) < fee  # Upper bound for every n >= 4.
    tail0, tail1 = F(27, 16*5), F(5, 6*5*6)
    assert (tail0, tail1) == (ordinary*F(4, 5), fast*F(4, 6))


def check_b4_investigation():
    cost = F(1, 5)
    last = F(1, 2)-F(1, 3)
    remaining = 1-F(1, 3)-positive(last-cost)
    early = (F(7, 8)-F(1, 2))*remaining
    assert (last, remaining, early) == (F(1, 6), F(2, 3), F(1, 4)) and last < cost < early
    miss = (F(3, 4), F(1, 4))  # Easy fixture under ordinary and accelerated tests.
    post = tuple(m/(m+F(3, 4)) for m in miss)
    gains = tuple(p*(F(3, 4)-F(1, 4)) for p in post)
    assert post == (F(1, 2), F(1, 4)) and gains[1] < F(3, 16) < gains[0]
    assert gains == (F(1, 4), F(1, 8))


def check_b5_buyout():
    claims, costs = (5, 0, 1), (1, 2, 0)
    net = tuple(v-c for v, c in zip(claims, costs))
    need = sum(positive(-x) for x in net[:2])
    payment = F(5, 2)
    assert sum(net) == 3 and need == 2 > net[2] and claims[1]+need == costs[1]
    assert (net[0]-payment, net[1]+payment, net[2]) == (F(3, 2), F(1, 2), 1)
    assert net[2]+min(0, net[0]) < need == net[2]+min(1, net[0])
    assert net[2]+min(2, net[0]) > need


def check_b6_vintages():
    diagnosis = F(10+4, 2)-5
    candidate = 2*2-1
    def field(margin, timely, training):
        return margin+5+timely*diagnosis+training*candidate
    low, high = F(1, 4), F(3, 4)
    routine = field(2, low, low)
    denied, allowed = field(F(1, 2), high, low), field(F(1, 2), high, high)
    assert (diagnosis, routine, denied, allowed) == (2, F(33, 4), F(31, 4), F(37, 4))
    def info(a):
        return (2+a)/F(2)-positive((a-2)/F(2))
    def gap(a):
        return (high-low)*info(a)-F(5, 8)
    access = positive(allowed-routine)
    assert (low/2, high/2) == (F(1, 8), F(3, 8))
    assert (gap(positive(denied-routine)), gap(access)) == (-F(1, 8), F(1, 8))
    assert (2+routine+4+low*info(0), F(11, 8)+routine+4+high*info(access)) == (F(29, 2), F(59, 4))
    for first, later, mix in ((low/2, low, (F(7, 8), F(1, 2))), (high/2, high, (F(25, 32), F(7, 8)))):
        q = (1-first)*low+first*later
        assert (1-q/2, 2*q) == mix
    toll = 1-F(3, 4)
    residual = access-positive(access-toll)
    assert residual == min(access, toll) == F(1, 4) and gap(residual) == -F(1, 16)
    assert gap(F(1, 2)) == 0 and gap(2) == gap(3) == F(3, 8)
    assert gap(min(access, toll))-gap(0) == toll/4 and gap(min(3, 3))-gap(0) == F(1, 2)
    survival_gain = positive(4*F(5, 8)-1)
    assert survival_gain == F(3, 2) and gap(positive(1+survival_gain/2-F(3, 2))) == -F(1, 16)
    rival_entry_cost = F(1, 4)
    assert 2-access-rival_entry_cost == F(3, 4) > 0 and gap(0) == -F(1, 8)
    assert tuple((4-w)**2/16 for w in (F(2), F(1, 2))) == (F(1, 4), F(49, 64))


def check_b7_sensing():
    def options(loss, recovery=F(1, 2), cost=F(1, 4)):
        bare = 1-loss
        equipped = bare+recovery*loss-cost
        assert max(0, bare, equipped) == positive(bare+positive(recovery*loss-cost))
        return bare, equipped, max(0, bare, equipped)-positive(bare)
    assert options(F(1, 2)) == (F(1, 2), F(1, 2), 0)
    assert options(F(5, 4)) == (-F(1, 4), F(1, 8), F(1, 8))
    assert options(F(2)) == (-1, -F(1, 4), 0) and F(2, 2)-F(1, 4) == F(3, 4)
    assert options(F(0))[2] == options(F(2), 0)[2] == 0
    assert 1-F(1, 4) == F(3, 4) > options(F(5, 4))[1] and F(5, 8)-1 == -F(3, 8)


def check_b8_portfolio():
    def interaction(values):
        neither, first, second, both = values
        return both-first-second+neither
    p = F(1, 2)
    for rule, sign in ((max, -p), (min, p)):
        receipts = tuple(p*rule(i, j) for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)))
        assert interaction(receipts) == sign
    only_i, only_j, overlap = F(1, 4), F(1, 8), F(1, 4)
    def deployment_values(stake):
        i, j, pair = only_i+overlap, only_j+overlap, only_i+only_j+overlap
        return (0, i*(stake+1), j*(stake+2), pair*(stake+3))
    for stake in (1, 4):
        assert interaction(deployment_values(stake)) == 2*only_i+only_j-stake*overlap
    assert interaction(deployment_values(4))-interaction(deployment_values(1)) == -3*overlap
    # Equal recipient values of 1, extra qualification chance 1/4, forgone service margin 1.
    assert tuple((b+1)*F(1, 4)-1 for b in (1, 3, 4)) == (-F(1, 2), 0, F(1, 4))
    def audit(stake):
        informed = (positive(stake/4-p)+positive(3*stake/4-p))/2
        return informed-positive(stake/2-p)
    assert tuple(audit(b) for b in (F(2, 3), F(1), F(2))) == (0, F(1, 8), 0)
    base, other, full = F(273, 10), F(428, 10), F(758, 10)
    def score(x):
        return interaction((base, other, x, full))
    assert full-other == 33 and (score(50), score(70)) == (F(103, 10), -F(97, 10))
    assert (score(100), score(0), score(full), score(base)) == (-F(397, 10), F(603, 10), -F(31, 2), 33)
    assert (61-54+62-100, 61-54+62, 54 < 62) == (-31, 69, True)
    assert 61-54 == 7 and base <= 50 < 70 <= full


def check_b9_constraints():
    def conditional(noise, error_cov):
        vb, va, cross = 2+noise, 1+noise, 1+error_cov
        single = 1-1/vb
        return single, single-(cross/vb)**2/(va-cross**2/vb)
    b, both = conditional(F(1), 0)
    assert (b, both, b-both, (b-both)/2) == (F(2, 3), F(3, 5), F(1, 15), F(1, 30))
    assert 2**2-(-1)**2 == 3 and conditional(F(2), -1) == (F(3, 4), F(3, 4))
    gb, gab = (1-b)**2/2, (1-both)**2/2
    costs = (F(1, 100), F(3, 50))
    values = (0, -costs[0], gb-costs[1], gab-sum(costs))
    assert (gb, gab) == (F(1, 18), F(2, 25)) and values == (0, -F(1, 100), -F(1, 225), F(1, 100))
    assert values[-1]-F(1, 50) == -F(1, 100) and max(values[:3]) == 0
    def capped(z):
        n = min(1, positive(z))
        return n, n*z-F(n*n, 2)
    prior, good, bad = capped(2-1), capped(2+3), capped(2-3)
    assert prior == (1, F(1, 2)) and good == (1, F(9, 2)) and bad == (0, 0)
    assert (F(good[0]+bad[0], 2), (good[1]+bad[1])/2) == (F(1, 2), F(9, 4))
    step = F(1, 4)
    for z, curvature in ((-1, 0), (F(1, 2), 1), (2, 0)):
        assert (capped(z+step)[1]-2*capped(z)[1]+capped(z-step)[1])/step**2 == curvature


def check_b10_external():
    onboard = outside = F(1, 4)
    setup = F(1, 8)
    for gain in (F(0), onboard, F(3, 4)):
        assert positive(gain-onboard)-positive(gain-outside)-setup == -F(1, 8)
    outside = F(3, 4)
    for gain in (F(1, 8), F(1, 2), F(1)):
        assert 0 <= positive(gain-onboard)-positive(gain-outside) <= outside-onboard


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for check in (check_b1_timing, check_b2_tariffs, check_b3_windows, check_b4_investigation,
                  check_b5_buyout, check_b6_vintages, check_b7_sensing, check_b8_portfolio,
                  check_b9_constraints, check_b10_external):
        check()
    print("PASS: exact Paper 2 witnesses B1–B10")
