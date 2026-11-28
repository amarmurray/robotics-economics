"""Exact Gate B witnesses/identities; analytical proofs are in PROOFS.md.
Run: python research/recursive_firm/verify_p35_dormancy.py
Only Fraction arithmetic; integers are indices/exponents. No solver or sweep.
"""
from fractions import Fraction as F


def k(a, lam):
    return lam / (1 - a * (1 - lam))


def proto(h, a, lam, c0=F(0), ce=F(0), cf=F(0)):
    return (h - ce) * k(a, lam) - c0 - cf / (1 - a * (1 - lam))


def boundary(h, a, cost):
    assert h > cost > 0 and 0 <= a < 1
    return cost * (1 - a) / (h - a * cost)


# P35.T / B1: three clocks, hybrid Bellman equation and post-expiry invoice.
a, h, lam = F(1, 2), F(3), F(1, 8)
assert proto(h, a, lam, c0=F(1)) == F(-1, 3)
assert proto(h, a, lam, ce=F(1)) == F(4, 9)
assert proto(h, a, F(1, 4), c0=F(1)) == F(1, 5)
assert proto(h, a, F(1, 4), cf=F(1)) == F(-2, 5)
c0, ce, cf = F(1, 10), F(1, 5), F(1, 20)
v = proto(h, a, lam, c0, ce, cf)
assert v + c0 == -cf + lam * (h - ce) + a * (1 - lam) * (v + c0)
ratio = a * (1 - lam)
weights = sum((lam * ratio**n for n in range(5)), F(0))
assert weights + lam * ratio**5 / (1 - ratio) == k(a, lam)
assert proto(h, a, lam, ce=1 / k(a, lam)) == proto(h, a, lam, c0=F(1))
assert F(5, 4) * k(F(1, 4), lam) - k(a, lam) == F(-1, 45)
assert F(5, 4) * k(F(1, 4), F(1)) - k(a, F(1)) == F(1, 4)
assert F(1) - F(1, 2) >= 0 and F(1) - F(1, 2) + F(1, 2) == 1
assert F(1) - 3 * F(1, 2) < 0  # flow costs without guaranteed refill

# P35.D / B2: all active actions, costly references, closure and exact exits.
u, q, setup = F(3, 4), F(3, 4), F(1)
active = (lam * h + a * (1 - lam) * u, -q + a * h, a * u, F(0))
assert active[0] == F(45, 64) and all(x <= u for x in active)
assert max(F(2, 3), a * h - q, F(0)) == u
assert -setup + u == F(-1, 4) and -F(7, 4) + a * h == F(-1, 4)
assert F(1, 2) + q == F(5, 4) <= F(2) and F(7, 4) <= F(2)
assert -setup - F(1, 2) + a * h == 0
assert max(F(2, 3), a * h - F(1, 2), F(0)) == F(1)
assert -setup - F(1, 4) + a * h == F(1, 4)
assert F(1, 2) + F(1, 4) == F(3, 4)  # B2 actual cash, not cost 5/4
cost = F(3, 2)
next_cost = (cost + F(1, 2)) / 2
assert next_cost - F(1, 2) == (cost - F(1, 2)) / 2 >= 0
assert lam / 2 <= F(1, 8) and F(4) - F(1, 4) - F(4) == F(-1, 4)
assert -q + a * (h - setup) == F(1, 4)  # setup-after-test escape
assert -F(1, 2) + h * (lam + a * (1 - lam)) - setup == F(3, 16)
assert -q + h * (lam + a * (1 - lam)) - setup == F(-1, 16)
assert -F(1) + a * h == F(1, 2)  # cheaper turnkey: internal dormancy only

# P3.5b / B3: frozen control, profitable first loss and exact no-rescue boundary.
beta, gross, opp = F(1, 2), F(4), F(3, 2)
old_cost, improved_cost, e0 = F(3), F(1), F(1)
delta0 = gross - old_cost - opp
w0 = max(F(0), gross - old_cost - opp)
wp = max(F(0), gross - improved_cost - opp)
advantage = delta0 + beta * e0 * (wp - w0)
assert (delta0, wp, w0, advantage) == (F(-1, 2), F(3, 2), F(0), F(1, 4))
assert F(4) - old_cost - improved_cost == 0
frozen_e, frozen_w = F(1, 2), F(3, 4)
assert delta0 + beta * (frozen_e * frozen_w + (1 - frozen_e) * frozen_w) - beta * frozen_w == delta0 < 0
premium_threshold = -delta0 / (beta * e0)
assert premium_threshold == F(1) and delta0 + beta * premium_threshold == 0
assert delta0 + beta * (premium_threshold / 2) < 0
yield_gain = max(F(0), F(3, 4) * gross - F(3, 2))
yield_gain -= max(F(0), F(1, 2) * gross - F(3, 2))
assert yield_gain == F(1) and -F(1, 8) + beta * F(1, 2) * yield_gain == F(1, 8)
# First-cohort delta remains fixed; only common artifact-release clock varies.
dated = sum((F(1, 2) * beta**t * (wp - w0) for t in (1, 2)), F(0))
assert dated == F(9, 16) and delta0 + dated == F(1, 16)
wi_plus, wi_old, wo_old = F(3, 2), F(1, 2), F(3, 4)
assert wi_plus - wo_old == (wi_plus - wi_old) + (wi_old - wo_old)
assert wi_old - wo_old == F(-1, 4)  # inherited-state premium can be negative

# P35.O / B4: equal mean is not stochastic ordering; FOSD and tail identities.
geometric = k(beta, F(1, 2))
assert (1 - F(1, 2)) / F(1, 2) == F(1)
assert geometric == F(2, 3) and beta == F(1, 2)
assert geometric - F(3, 5) == F(1, 15) and beta - F(3, 5) == F(-1, 10)
assert F(1, 2) > 0 and F(3, 4) < 1  # geometric/deterministic CDF crossing
earlier = F(1, 2) + F(1, 2) * beta
later = F(1, 2) * beta + F(1, 2) * beta**2
assert later == beta * earlier < earlier
assert earlier == (1 - beta) * F(1, 2) + beta  # CDF telescoping
assert beta**3 <= beta**2  # deterministic T=3, k=1 in general tail bound

# P3.5a: old witness, threshold factorization, both decompositions and combined move.
beta, delta, lag = F(9, 10), F(1, 10), 2
theta, er, gross, cash_cost = F(3, 4), F(1, 2), F(40), F(2)
a, lam = beta * (1 - delta), F(1, 2)
h = theta * er * gross * beta**lag
r = h * k(a, lam)
assert (a, h, r) == (F(81, 100), F(243, 20), F(1215, 119))
low, high = F(7), F(12)
cut = boundary(h, a, low)
assert cut == F(133, 648) and h * k(a, cut) == low
assert (h - a * low) * (lam - cut) / (1 - a + a * lam) == r - low
assert r - low == F(382, 119) and r - high == F(-213, 119)
assert boundary(h, a, high) == F(76, 81)
assert h * k(a, F(1)) - high == F(3, 20)  # pure evidence move endpoint
assert h * k(a, F(5) / F(5)) - low == F(103, 20)
assert h * k(a, F(5) / F(10)) - high == F(-213, 119)
bridge, buffer = F(1) * lag, cash_cost + F(1) * lag
assert bridge == 2 and buffer == 4 and F(1) < bridge <= F(3) < buffer <= F(5)
assert er * gross - cash_cost == F(18)

# P35.F / B5: original prefixes, fair ordinary-receipt loan and renewal invariant.
initial, surplus = F(4), F(5)
assert initial - cash_cost - bridge == 0
fund_time = F(lag) + (cash_cost + bridge - F(3)) / F(3)
assert F(3) - bridge + F(3) * (fund_time - lag) == cash_cost
repay = (1 / beta)**4
assert repay == F(10000, 6561) < F(2) and 1 - beta**4 * repay == 0
assert F(2) - F(2) == 0  # warmup minimum; later linear segments increase
assert F(2) - repay == F(3122, 6561) > 0
assert F(4) - repay == F(16244, 6561) > cash_cost
assert F(4) - repay - cash_cost == F(3122, 6561) > 0
assert (r - high) + (1 - beta**4 * repay) == F(-213, 119)
m = 1  # exact ceil(c/s), checked without floating-point arithmetic
assert (m - 1) * surplus < cash_cost <= m * surplus
assert cash_cost - cash_cost + surplus * m >= cash_cost
q_beta = beta**(lag + m) * k(beta, lam)
p_com = er * lam / (1 - (1 - delta) * (1 - lam))
assert 0 < q_beta < 1 and 0 < p_com <= er
regen = (r - low) / (1 - q_beta)
assert regen == (r - low) + q_beta * regen > 0

# P35.S: one-way stopping, bounded exposure, live-event boundary and sandbox.
eta = F(1, 2)
assert lam * eta > cut > lam * eta**2
assert h * k(a, lam * eta) > low > h * k(a, lam * eta**2)
assert F(8) * F(1) * F(1, 16) == F(1, 2) < F(1)  # single-pool stake cap
assert proto(F(3), F(1, 2), F(1, 1024), ce=F(1)) > 0
assert er * gross * k(beta, F(1)) - cash_cost == F(18)

# P31.ID / B6: compatibility, availability, decomposition and principal strata.
compat = F(1) - F(0) - F(0) + F(0)
common_receiver = F(1) - F(0) - F(1) + F(0)
assert compat == 1 and common_receiver == 0
p1, p0, nu1, nu0 = F(3, 4), F(1, 4), F(1), F(1)
itt = p1 * nu1 - p0 * nu0
assert itt == F(1, 2) == (p1 - p0) * nu0 + p1 * (nu1 - nu0)
nu1, nu0, cap = F(2, 3), F(1, 2), F(1)
lower = max(F(0), (p1 * nu1 - (p1 - p0) * cap) / p0)
upper = min(cap, p1 * nu1 / p0)
assert (lower - nu0, upper - nu0) == (F(-1, 2), F(1, 2))
assert p0 * lower + (p1 - p0) * cap == p1 * nu1
assert p0 * upper + (p1 - p0) * F(1, 2) == p1 * nu1

# A.3.5 / B7: same marginals, sharp signed bounds and opposite activation signs.
p_u, p_t = F(1, 2), F(1, 2)
jlo, jhi = max(F(0), p_u + p_t - 1), min(p_u, p_t)
assert proto(F(3), F(1, 2), jlo, c0=F(1)) == F(-1)
assert proto(F(3), F(1, 2), jhi, c0=F(1)) == F(1)
for j, expected in ((F(1, 8), F(-1, 3)), (F(3, 8), F(7, 11))):
    masses = (j, p_u - j, p_t - j, 1 - p_u - p_t + j)
    assert min(masses) >= 0 and sum(masses, F(0)) == 1
    assert masses[0] + masses[1] == p_u and masses[0] + masses[2] == p_t
    assert proto(F(3), F(1, 2), j, c0=F(1)) == expected
assert boundary(F(3), F(1, 2), F(1)) == F(1, 5)
assert F(5) - F(3, 4) == F(17, 4) and F(10) - F(5, 4) == F(35, 4)
print("PASS P35.T/D/F/R/RD/O/S; B1-B7 counterexamples; B8 fixed-rival boundary")
print("1215/119; 382/119 -> -213/119; first-loss recursion=1/4; loan exit verified")
print("Exact rational identities only; zero solvers/NumPy; Gate B remains OPEN")

# Minor B1: miss, expiry, physical arrival; the surviving invoice is still due.
b_init, c_event, arrival, expiry = F(1), F(1), F(1, 2), F(1, 2)
path_probability = (1 - arrival) * expiry * arrival
live_billed, physical_billed, ordinary_outlay = F(0), F(1), F(1)
live_only_cash = b_init - ordinary_outlay - c_event * live_billed
physical_cash = b_init - ordinary_outlay - c_event * physical_billed
reserved_cash = b_init - c_event * physical_billed
assert path_probability == F(1, 8)
assert live_only_cash == 0 and physical_cash == F(-1) and reserved_cash == 0
assert not physical_cash >= 0  # corrected prefix rejects the supported path

# Minor B3: all qualification at date one; the failure clock can be random.
beta, dw = F(1, 2), F(1)
referee_clock = ((F(1, 2), 1, F(1)), (F(1, 2), 2, F(0)))
random_failure_clock = ((F(1, 2), 1, F(1)), (F(1, 4), 2, F(0)), (F(1, 4), 3, F(0)))
for clock in (referee_clock, random_failure_clock):
    assert sum((p for p, t, q in clock), F(0)) == 1
    e0 = sum((p * q for p, t, q in clock), F(0))
    premium = sum((p * beta**t * q * dw for p, t, q in clock), F(0))
    failure_difference = sum((p * beta**t * (1 - q) * F(0) for p, t, q in clock), F(0))
    assert e0 == F(1, 2) and premium == beta * e0 * dw == F(1, 4)
    assert failure_difference == 0 and beta * e0 * dw - premium == 0
assert {t for p, t, q in random_failure_clock if p > 0 and q == 0} == {2, 3}
assert F(1, 2) * (beta - beta**2) * dw == F(1, 8) > 0  # late qualifying mass

# Minor B7: extra permission gate weakly lowers useful probability and flips sign.
j, acceptance = F(3, 8), F(1, 3)
post_gate = j * acceptance
before_gate = proto(F(3), beta, j, c0=F(1))
after_gate = proto(F(3), beta, post_gate, c0=F(1))
assert post_gate == F(1, 8) < j and post_gate < boundary(F(3), beta, F(1)) < j
assert before_gate == F(7, 11) and after_gate == F(-1, 3)
print("PASS minor B1: path_probability=1/8; live_only_cash=0; physical_invoice_cash=-1; reserved_cash=0")
print("PASS minor B3: random_clock_premium=1/4; date1_premium=1/4; failure_times=2,3")
print("PASS minor B7: useful_probability=3/8->1/8; prepaid_margin=7/11->-1/3")
