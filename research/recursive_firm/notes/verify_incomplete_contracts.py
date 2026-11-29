"""Exact synthetic normalized witness for Ext-3. Run with ordinary Python 3."""

from fractions import Fraction as F


beta = alpha = F(1, 2)
q = F(1)
receipt, reserve = F(8), F(6)
routine_receipt, routine_cost = F(3), F(2)
high, low = F(3, 4), F(1, 4)
margin = q * receipt - reserve
specialization = routine_receipt - routine_cost
developer_open, specialist_open = F(12), F(16)


def private_gains(unknown, continuation_gain):
    qualified_unknown = q * unknown
    integrated = margin + beta * qualified_unknown * continuation_gain
    outsourced = (integrated -
                  (1 - alpha) * qualified_unknown * (receipt + beta * continuation_gain))
    return integrated, outsourced


def joint_values(unknown, unresolved_next, portable_next):
    continuation_gain = portable_next - unresolved_next
    i_gain, p_gain = private_gains(unknown, continuation_gain)
    # In this witness no private effort is indifferent.
    assert i_gain != 0 and p_gain != 0
    active_gain = margin + beta * q * unknown * continuation_gain
    common_future = beta * unresolved_next
    integrated = common_future + (active_gain if i_gain > 0 else 0)
    outsourced = common_future + specialization + (active_gain if p_gain > 0 else 0)
    return integrated, outsourced


def cash_check(continuation_gain, title, prepares, release, does_routine, fixed_fee):
    """One epoch with separate payers, starting each at a conservative epoch reserve."""
    developer, specialist = developer_open / 2, specialist_open / 2
    developer -= reserve * prepares
    specialist -= routine_cost * does_routine
    assert developer >= 0 and specialist >= 0  # No receipt yet.
    developer += receipt * prepares  # q = 1. On an unprepared path there is no receipt.
    specialist += routine_receipt * does_routine
    if title == "P" and prepares and release:
        payment = (1 - alpha) * (receipt + beta * continuation_gain)
        assert payment <= receipt
        developer -= payment
        specialist += payment
    elif title == "I" and does_routine:
        payment = alpha * routine_receipt  # Developer's Nash share of the routine use.
        specialist -= payment
        developer += payment
    assert min(developer, specialist) >= 0
    specialist -= fixed_fee
    developer += fixed_fee
    assert min(developer, specialist) >= 0
    assert developer + specialist == ((developer_open + specialist_open) / 2
                                     + prepares * margin + does_routine * specialization)


assert (1 - alpha) * routine_receipt < routine_cost < routine_receipt
assert margin > specialization > 0
static_cutoff = margin / ((1 - alpha) * q * receipt)
early_cutoff = margin / (q * ((1 - alpha) * receipt - alpha * beta * specialization))
assert (static_cutoff, early_cutoff) == (F(1, 2), F(8, 15))
assert low < static_cutoff < early_cutoff < high
high_terminal = joint_values(high, F(0), F(0))
low_terminal = joint_values(low, F(0), F(0))
assert high_terminal == (2, 1) and low_terminal == (2, 3)
assert private_gains(high, F(0)) == (2, -1)
assert private_gains(low, F(0)) == (2, 1)
gain = max(low_terminal) - max(high_terminal)
assert private_gains(high, gain) == (F(19, 8), F(-13, 16))
assert joint_values(high, max(high_terminal), max(low_terminal)) == (F(27, 8), 2)
assert private_gains(static_cutoff, F(0))[1] == 0
assert private_gains(early_cutoff, gain)[1] == 0
between = (static_cutoff + early_cutoff) / 2
assert private_gains(between, F(0))[1] < 0 < private_gains(between, gain)[1]

# Fixed P fee equals expected specialist rent for the anticipated effort, paid after cash.
low_fee = specialization + q * low * (1 - alpha) * receipt
initial_p_fee = specialization  # Developer abstains, so there is no release rent.
assert low_fee == 2
max_payment = (1 - alpha) * (receipt + beta * gain)
assert max_payment == F(17, 4)
assert developer_open >= 2 * reserve
assert specialist_open >= 2 * (routine_cost + specialization + max_payment)
cash_check(gain, "I", True, True, False, F(0))
cash_check(gain, "P", False, False, True, initial_p_fee)
cash_check(gain, "P", True, True, True, initial_p_fee)  # Off-path preparation.
cash_check(F(0), "P", True, True, True, low_fee)
cash_check(F(0), "P", True, False, True, low_fee)
cash_check(F(0), "I", True, False, True, F(0))  # Off-path specialist effort.
# Under complete contracts route cash identically under both titles. No release toll.
for title in ("I", "P"):
    # The enforceable routine entitlement gives the specialist its whole receipt.
    # Each title has the same required orders, separate reserves and final transfers.
    developer, specialist = developer_open, specialist_open
    value = F(0)
    for date in range(2):
        developer -= reserve
        specialist -= routine_cost
        assert min(developer, specialist) >= 0
        developer += receipt
        specialist += routine_receipt
        specialist -= specialization  # Fixed fee after both collections.
        developer += specialization
        assert min(developer, specialist) >= 0
        value += beta**date * (receipt + routine_receipt - reserve - routine_cost)
    assert value == F(9, 2) and specialist == specialist_open

print(f"Ext-3 PASS | cutoffs {static_cutoff}, {early_cutoff} | "
      f"initial I/P 27/8, 2 | post-codification I/P 2, 3 | complete I/P 9/2, 9/2")
