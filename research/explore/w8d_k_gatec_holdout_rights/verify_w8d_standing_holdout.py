"""Exact synthetic checks for the standing protected-test contract."""
from fractions import Fraction as F
from itertools import combinations

ZERO, ONE, HALF = F(0), F(1), F(1, 2)
STEP = F(1, 240)

def crossing(margin, cutoff):
    assert margin(cutoff - STEP) < ZERO == margin(cutoff) < margin(cutoff + STEP)

def remove_cover(p):
    return ONE - (ONE - p) * 4

def launch(p):
    return 2*p - 3*(ONE-p)

def acting_value(p):
    return max(ZERO, remove_cover(p)) + max(ZERO, launch(p))

# A decisive protected disposition reveals the common state in this example.
prior = HALF
assert (ONE-prior)*4 == 2 and ONE < 2
crossing(remove_cover, F(3, 4))
crossing(launch, F(3, 5))
assert (remove_cover(prior), launch(prior)) == (-ONE, -HALF)
gross = prior*acting_value(ONE) + (ONE-prior)*acting_value(ZERO) - acting_value(prior)
setup, late_cost = F(1, 4), ONE
test_cost = setup + (ONE-prior)*late_cost
net = gross - test_cost
assert (gross, test_cost, net) == (F(3, 2), F(3, 4), F(3, 4))

# Individual participation and the full signed-transfer interval.
default = (-F(1, 8), F(3, 8), HALF)
for host, vendor, buyer in (default, (-F(1, 8), -F(1, 8), ONE), (-F(1, 8), ZERO, F(7, 8))):
    assert host + vendor + buyer == net
    if vendor >= -host:
        assert (host+setup, vendor-setup, buyer) == (F(1, 8), F(1, 8), HALF)
        crossing(lambda x: host+x, -host)
        crossing(lambda x: x-vendor, vendor)
    else:
        assert -host > vendor and -(host+vendor) == buyer-net
        assert host+vendor == (-F(1, 4) if buyer == ONE else -F(1, 8))

# Accept on a tie. Between reservation costs the acceptance mass is constant.
low, high, value = F(1, 8), F(5, 8), F(3, 4)
def offer_profit(price):
    accepted_mass = HALF*(price >= low) + HALF*(price >= high)
    return accepted_mass*(value-price)

assert offer_profit(low-STEP) == ZERO < offer_profit(low) == F(5, 16)
assert offer_profit(low) > offer_profit(low+STEP) and offer_profit(high) == F(2, 16)
assert offer_profit(high-STEP) < offer_profit(low) and offer_profit(high+STEP) < offer_profit(high)
assert offer_profit(low) > offer_profit(high) and value-high == F(1, 8) > ZERO

# Expected participation, dated draws and state-specific takeout.
good_receipt, face = ONE, F(1, 4)
assert face <= good_receipt and default[0] + prior*face == ZERO
payroll = late_cost/2
bills = (setup, setup, setup+payroll)  # booking, good release, bad rollback
good_only = (ZERO, face, ZERO)
def funded(balance, cumulative_credit):
    return all(balance + credit >= bill for credit, bill in zip(cumulative_credit, bills, strict=True))

assert bills == (F(1, 4), F(1, 4), F(3, 4)) and prior*face < setup
assert not funded(ZERO, good_only) and not funded(setup, good_only)
assert funded(ZERO, bills) and not funded(ZERO, (setup, setup, bills[2]-STEP))
assert funded(setup, (ZERO, ZERO, payroll)) and not funded(setup, (ZERO, ZERO, payroll-STEP))
def repaid(good_cash, bad_cash):
    return good_cash >= bills[1] and bad_cash >= bills[2]

assert not repaid(face, ZERO) and not repaid(face, bills[2]-STEP)
assert repaid(face, bills[2])  # requires separate, pledgeable bad-state takeout
assert ONE + F(13, 4) == F(17, 4) and ONE + 4 - F(17, 4) == F(3, 4)  # W8C-1

def posterior(p, like_good, like_bad):
    mass = p*like_good + (ONE-p)*like_bad
    assert mass > ZERO
    return p*like_good/mass

assert posterior(prior, HALF, HALF) == prior
flag_good, flag_bad = F(3, 4), F(1, 4)
assert posterior(prior, flag_good, flag_bad) == F(3, 4)
assert posterior(prior, ONE-flag_good, ONE-flag_bad) == F(1, 4)
# Equal flag rates with unequal conditional settlement laws still distinguish states.
assert posterior(prior, HALF*flag_good, HALF*flag_bad) != prior
# Marginal inclusion identifies the protected roster mean even with fixed-quota draws.
outcomes = (ZERO, ONE, ONE, ZERO)
for quota in (1, 2, 4):
    h = F(quota, len(outcomes))
    draws = list(combinations(range(len(outcomes)), quota))
    estimates = [sum(outcomes[i]/h for i in draw)/len(outcomes) for draw in draws]
    assert sum(estimates)/len(draws) == sum(outcomes)/len(outcomes) == HALF
# All assigned jobs are caught in both worlds; no-catcher outcomes differ unseen.
worlds = [(("caught", "late"), ZERO), (("caught", "late"), ONE)]
assert worlds[0][0] == worlds[1][0] and worlds[0][1] != worlds[1][1]

# K4 turnkey comparison. h is a job inclusion share, independent of this pilot rate.
admission = F(1, 3)
receipt = 7*admission/(ONE-HALF+HALF*admission)
fixed, captive_cost, cash, supplier_cost = F(2), ONE, F(3), F(3, 4)
captive = receipt-fixed-captive_cost
def external(price):
    return receipt-fixed-price

crossing(lambda price: price-supplier_cost, F(3, 4))
crossing(lambda price: captive-external(price), ONE)
price = F(5, 6)
assert receipt == F(7, 2) and price-supplier_cost == F(1, 12)
assert fixed+price == F(17, 6) < cash and external(price) == F(2, 3) > captive == HALF
assert fixed+ONE == cash and external(ONE) == captive and fixed+ONE+STEP > cash
def can_procure(fee, authority, funding):
    return authority and fee >= supplier_cost and fixed+fee <= funding and external(fee) >= captive

assert can_procure(price, True, cash) and not can_procure(price, False, cash)
assert not can_procure(price, True, fixed+price-STEP) and not can_procure(supplier_cost-STEP, True, cash)

# Ext-3: codification changes continuation value only above the terminal cutoff.
def outside_gain(omega, continuation):
    return F(2) - 4*omega + HALF*HALF*omega*continuation

crossing(lambda omega: -outside_gain(omega, ZERO), HALF)
crossing(lambda omega: -outside_gain(omega, ONE), F(8, 15))
interior = (HALF+F(8, 15))/2
assert outside_gain(interior, ZERO) < ZERO < outside_gain(interior, ONE)
assert outside_gain(F(3, 4), ONE) == -F(13, 16) and (ONE+HALF)*(2+ONE) == F(9, 2)

# One decision slot; both options include retaining cover after an adverse outcome.
replay_cost = F(1, 4)
a_live = gross-test_cost
b_replay = gross/2-replay_cost
assert a_live == F(3, 4) > b_replay == HALF > ZERO
assert remove_cover(ONE) > ZERO > remove_cover(ZERO)
assert gross-replay_cost == F(5, 4) > a_live  # same stakes and eligible live alternative

print("[SYNTHETIC NORMALIZED WITNESS] Standing holdout, participation, cash, observation and ownership checks passed.")
