"""Synthetic normalized Ext-2 witnesses. Run with python3 verify_ext2.py."""
from fractions import Fraction as F


ZERO, ONE = F(0), F(1)
BETA, BALANCE, RECEIPT, SHADOW = F(3, 4), F(10), F(6), F(9, 4)
STANDARD, INCUMBENCY, DROP = F(41, 8), F(1, 2), F(3)
STAKE = F(10)
MONOPOLY, DUOPOLY = F(31, 80) * STAKE, F(3, 40) * STAKE
HIGH, LOW = F(5), F(4)


def fee_margin(cost, qualified, captured):
    return captured - (cost - qualified * DROP)


def stage_gains(cost, duopoly=DUOPOLY, qualified_rate=ONE, pass_artifact=True,
                force_withdraw=False):
    base = STANDARD - cost
    challenged = base - INCUMBENCY
    # Holding the rival's policy fixed is a counterfactual, not a new SPE.
    enters = challenged > ZERO and not force_withdraw
    sole_stake = duopoly if enters else MONOPOLY
    improved = ONE if pass_artifact else ZERO
    follow_solo = max(ZERO, fee_margin(cost, improved, sole_stake))
    follow_both = max(ZERO, fee_margin(cost, improved, duopoly))
    waiting = max(ZERO, base)
    response = qualified_rate * max(ZERO, challenged) + (ONE - qualified_rate) * waiting
    first = RECEIPT - SHADOW - cost
    return (first + BETA * (qualified_rate * follow_solo - waiting),
            first + BETA * (qualified_rate * follow_both - response))


def audit_terminal(cost, duopoly, qualified_entry, solo_follow, dual_follow):
    # Follow-up actions exhaust old/improved x sole/dual after any launch history.
    assert BALANCE >= cost
    assert BALANCE - cost + RECEIPT >= cost
    assert BALANCE - cost >= cost  # even a standard entrant can pay an old probe
    assert RECEIPT - cost > ZERO
    assert STANDARD - cost > ZERO  # no qualified rival: enter
    assert (STANDARD - cost - INCUMBENCY > ZERO) == qualified_entry
    assert STANDARD - cost - INCUMBENCY != ZERO  # strict entry/withdrawal
    for captured, reduced_action in ((MONOPOLY, solo_follow), (duopoly, dual_follow)):
        assert fee_margin(cost, ZERO, captured) < ZERO  # old procedure: skip
        margin = fee_margin(cost, ONE, captured)
        assert (margin > ZERO) == reduced_action and margin != ZERO


def response_gap(gains, rival_mix):
    alone, challenged = gains
    return (ONE - rival_mix) * alone + rival_mix * challenged


# High cost: every terminal history, both asymmetric pure roots and mixed root.
audit_terminal(HIGH, DUOPOLY, False, True, False)
high_gains = stage_gains(HIGH)
assert high_gains == (F(1, 16), -F(5, 4))
assert fee_margin(HIGH, ONE, MONOPOLY) == F(15, 8)
assert response_gap(high_gains, ZERO) > ZERO > response_gap(high_gains, ONE)
mix = high_gains[0] / (high_gains[0] - high_gains[1])
assert mix == F(1, 21) and response_gap(high_gains, mix) == ZERO
assert 2 * mix == F(2, 21)  # expected industry pilot starts in mixed SPE
assert 2 * mix * (ONE - mix) == F(40, 441)  # improved probe iff exactly one pilot
assert (RECEIPT - SHADOW - HIGH, STANDARD - HIGH - INCUMBENCY) == (-F(5, 4), -F(3, 8))
assert stage_gains(HIGH, pass_artifact=False) == (-F(43, 32), -F(5, 4))
assert stage_gains(HIGH, qualified_rate=F(43, 45))[0] == ZERO

# Lower cost: strict dormancy at both endpoints; fixed-withdrawal control.
audit_terminal(LOW, DUOPOLY, True, True, False)
low_gains = stage_gains(LOW)
assert STANDARD - LOW == F(9, 8)
assert fee_margin(LOW, ONE, MONOPOLY) == F(23, 8)
assert RECEIPT - SHADOW - LOW == -F(1, 4)
assert STANDARD - LOW - INCUMBENCY == F(5, 8)
assert low_gains == (-F(35, 32), -F(23, 32))
assert response_gap(low_gains, ZERO) < ZERO and response_gap(low_gains, ONE) < ZERO
assert stage_gains(LOW, force_withdraw=True)[0] == F(17, 16)

# In a high-cost pure tipping SPE one pilot faces a potential standard entrant.
high_entry = F(STANDARD - HIGH - INCUMBENCY > ZERO)
high_stake = DUOPOLY if high_entry else MONOPOLY
high_studies = ONE + high_entry + F(fee_margin(HIGH, ONE, high_stake) > ZERO)
# In the low-cost dormant SPE both skippers can buy a standard study.
low_studies = 2 * F(STANDARD - LOW > ZERO)
assert high_studies == low_studies == F(2)

# With higher duopoly capture, both firms launch even against a launching rival.
rich_duopoly = F(61, 16)
audit_terminal(HIGH, rich_duopoly, False, True, True)
active_gains = stage_gains(HIGH, rich_duopoly)
assert active_gains == (F(1, 16), F(7, 64))
assert min(active_gains) > ZERO
print("PASS: high-cost roots (P,S), (S,P), p=1/21; low cost (S,S); high capture (P,P).")
print("Gain pairs:", *(f"({x},{y})" for x, y in (high_gains, low_gains, active_gains)))
