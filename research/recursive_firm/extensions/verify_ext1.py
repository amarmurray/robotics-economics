"""Exact synthetic normalized witnesses for the multigeneration stopping note."""
from fractions import Fraction as F


BETA = F(2, 3)
EXPIRY = F(1, 4)
A = BETA * (1 - EXPIRY)
STAKE = F(4)
SLOT = F(1)
CASH_FEE = F(1)
HARDENING = F(1, 2)
COST_FACTOR = F(1, 4)
FRESH_PASS = F(1, 2)


def denominator(rate):
    return 1 - A + A * rate


def arrival_weight(rate):
    return rate / denominator(rate)


def protocol_margin(rate, setup=F(0), event=F(0), flow=F(0)):
    return (STAKE - event) * arrival_weight(rate) - setup - flow / denominator(rate)


def charge(stage):
    return SLOT + CASH_FEE * COST_FACTOR**stage


def renewed_margin(old_rate, setup, fresh_access, supplier_fee):
    fresh_rate = (1 - old_rate) * fresh_access * FRESH_PASS
    combined_rate = old_rate + fresh_rate
    return (
        protocol_margin(combined_rate, setup=setup)
        - supplier_fee * fresh_rate / denominator(combined_rate)
    )


def minimum_access(supplier_fee):
    return SLOT * (1 - A) / (FRESH_PASS * (STAKE - supplier_fee - A * SLOT))


def check_fixed_donors():
    margins = [
        protocol_margin(HARDENING**n, setup=charge(n)) for n in range(4)
    ]
    assert margins == [F(2), F(17, 12), F(43, 80), F(-73, 576)]
    # Arrival weights decrease thereafter while setup stays above this floor.
    rate = HARDENING**3
    assert STAKE * arrival_weight(rate) == F(8, 9) < SLOT
    assert protocol_margin(rate, event=charge(3)) == F(191, 288)
    assert protocol_margin(rate, flow=charge(3)) == F(-11, 12)
    supplier_equivalent = charge(3) / arrival_weight(rate)
    assert protocol_margin(rate, event=supplier_equivalent) == margins[3]
    # A qualifying arrival ends the stage; an expired attempt can be retried.
    advance = BETA * arrival_weight(rate)
    retry = BETA * EXPIRY * (1 - rate) / denominator(rate)
    assert (advance, retry) == (F(4, 27), F(7, 27))
    assert advance / (1 - retry) == F(1, 5) <= BETA
    assert CASH_FEE * COST_FACTOR < CASH_FEE == F(1)


def check_profitable_first_loss():
    initial_cost = F(5)
    first_margin = protocol_margin(F(1), setup=initial_cost)
    next_rate = HARDENING
    next_margin = protocol_margin(next_rate, setup=initial_cost * COST_FACTOR)
    retry = BETA * EXPIRY * (1 - next_rate) / denominator(next_rate)
    prefix = first_margin + BETA * next_margin / (1 - retry)
    assert (first_margin, next_margin, retry, prefix) == (F(-1), F(17, 12), F(1, 9), F(1, 16))
    assert initial_cost > STAKE  # All stages of the frozen program lose.


def check_fresh_sources():
    assert minimum_access(F(0)) == F(2, 7)
    assert minimum_access(F(1)) == F(2, 5)
    # Zero old-rate evaluates the analytical limit, not a finite-generation proxy.
    assert renewed_margin(F(0), SLOT, F(1, 4), F(0)) == F(-1, 9)
    assert renewed_margin(F(0), SLOT, F(2, 7), F(0)) == 0
    assert renewed_margin(F(0), SLOT, F(1, 3), F(0)) == F(1, 7)
    assert F(1, 3) * FRESH_PASS == F(1, 6)
    assert renewed_margin(F(0), SLOT, F(2, 5), F(1)) == 0
    for fee in (F(0), F(1)):
        threshold = minimum_access(fee)
        limiting_rate = threshold * FRESH_PASS
        # Exact coefficients of the concavity bound for all n in the proof.
        slope_bound = (STAKE - fee) * (arrival_weight(F(1)) - arrival_weight(limiting_rate))
        assert slope_bound == STAKE - fee - SLOT > CASH_FEE
        assert COST_FACTOR <= HARDENING
        assert renewed_margin(HARDENING**3, charge(3), threshold, fee) > 0
        assert CASH_FEE + fee <= (F(1) if fee == 0 else F(2))


if __name__ == "__main__":
    check_fixed_donors()
    check_profitable_first_loss()
    check_fresh_sources()
    print("PASS Ext-1 | fixed stop 3 | fresh minimum 2/7 | fee-adjusted minimum 2/5")
    print("At fresh access 1/3: limiting prepaid margin 1/7, speed 1/6")
