"""Exact synthetic normalized witnesses. All dates are illustrative relative days."""
from fractions import Fraction as F

p, idle = F(3, 4), F(1, 2)
default, zero, one = 1 - p, F(0), F(1)
I, W, C, A = F(65, 32), F(1, 16), F(1, 16), F(1, 4)
H, L = (F(13, 4), F(1, 4)), (F(49, 16), F(3, 16))
D, bid, bridge = I - W, F(9, 32), F(1, 32)
assert D == F(63, 32) > C + A and bid - bridge == A and p * H[0] - I > p * L[0] - I

def finance(stack, sale, fee=zero):
    R, burden = stack
    good, bad, need = C + A + R, C + sale, D + fee
    receipts, idle_cover = p * good + default * bad, idle * good + (1 - idle) * bad
    capacity = receipts - p * burden / (p - idle)
    outside = I + C + A + fee
    surplus, idle_npv = receipts - outside - burden, idle_cover - outside
    assert idle_cover < capacity and idle_npv < zero < surplus
    share_ir = -idle_npv / (surplus - idle_npv)
    assert zero < share_ir < one and idle_cover + share_ir * (capacity - idle_cover) < capacity
    face = (need - default * bad) / p
    assert C + A <= face <= good and p * face + default * bad == need and W + need == I + fee
    assert p * (good - face) - burden - (W + C + A) == surplus
    slack = capacity - need
    assert (p - idle) * (good - face) - burden == (p - idle) * slack / p
    if sale == A and fee == zero:
        assert capacity == C + A + p * (R - burden / (p - idle)) and surplus == p * R - I - burden
        assert idle_cover == C + A + idle * R and idle_npv == idle * R - I
    return slack, surplus, face

brick, portable, full = finance(H, zero), finance(L, A), finance(H, A)
idle_brick = idle * (C + A + H[0]) + (1 - idle) * C
assert idle_brick == F(29, 16) and idle_brick - (I + C + A) == -F(17, 32)
assert (brick[:2], portable[:2], full[:2]) == ((-F(1, 32), F(3, 32)), (F(5, 64), F(5, 64)), (F(1, 32), F(5, 32)))
assert tuple(D + x[0] for x in (brick, portable, full)) == (F(31, 16), F(131, 64), F(2))
assert brick[1] > portable[1] > zero and brick[0] < zero < portable[0] and portable[2] == F(121, 48)

scrap, toll, fee, rival_toll = zero, F(1, 16), F(3, 256), F(3, 32)
def rider(price=toll, up_front=zero, q=one):
    return finance(H, q * (A - price) + (1 - q) * scrap, up_front)

monopoly = A - scrap
assert monopoly == F(1, 4) and rider(monopoly) == brick and A - max(scrap, A - rival_toll) == rival_toll
def accepts(receipt, fallback, ties):
    return receipt > fallback or (ties and receipt == fallback)

assert accepts(A - monopoly, scrap, True) and not accepts(A - monopoly, scrap, False)
assert accepts(A - (monopoly - F(1, 64)), scrap, False) and not accepts(A - (monopoly + F(1, 64)), scrap, True)
lab, service, repair, setup = F(1, 64), F(1, 64), F(1, 8), F(1, 256)
exposure = F(1, 4) * repair
lab_t, oem_t, reserve = lab, service + exposure, service + repair
cost = lab + service + exposure
assert cost == lab_t + oem_t == toll and exposure == F(1, 32) and reserve == F(9, 64)
assert reserve - service == repair and lab + reserve == F(5, 32)
assert accepts(cost, cost, True) and not accepts(cost, cost, False) and accepts(F(5, 64), cost, False)
assert A - cost == F(3, 16) and rider(cost)[0] == F(1, 64) and rider(F(5, 64))[0] == F(3, 256)
for price, expense in ((lab_t, lab), (oem_t, service + exposure)):
    assert price == expense and fee / 2 - setup + default * (price - expense) == F(1, 512)
gain = (monopoly - cost) - (toll - cost)  # Renegotiation after closing; sunk fee cancels.
assert gain == F(3, 16) > monopoly - F(1, 64) - toll > zero
assert reserve - oem_t == F(3, 32)  # Known repair, refusal relieves all liability.
# Payments below are collectible from a capable refuser before the deviation pays.
for perform, deviate in ((toll - cost, monopoly - cost), (oem_t - reserve, zero)):
    penalty = deviate - perform
    assert not accepts(perform, deviate, True) and not accepts(perform, deviate - (penalty - setup), True)
    assert accepts(perform, deviate - penalty, True) and not accepts(perform, deviate - penalty, False)
    assert accepts(perform, deviate - (penalty + setup), False)
assert accepts(oem_t - service - exposure, zero, True) and not accepts(oem_t - reserve, zero, True)
assert accepts(oem_t - reserve, -repair, False)  # If liability survives refusal, service is privately worthwhile.

cured, rival = rider(toll, fee), rider(rival_toll)
floor = 2 * setup + default * (cost - toll)
fund_cap, gross_surplus, _ = rider()
choice_cap = gross_surplus - portable[1]
assert floor == F(1, 128) < fee < fund_cap == F(1, 64) < choice_cap == F(1, 16)
assert cured == (F(1, 256), F(33, 256), F(491, 192)) and gross_surplus == F(9, 64)
assert D + fund_cap == F(127, 64) and zero < portable[1] < cured[1] < rival[1]
assert rider(toll, fund_cap)[0] == zero > rider(toll, F(5, 256))[0] and rider(toll, choice_cap)[1] == portable[1]
stepin_cap = (full[0] - fee) / default
assert stepin_cap == F(5, 64) and rider(stepin_cap, fee)[0] == zero
assert toll + F(1, 32) == rival_toll and rider(rival_toll, fee)[0] == cured[0] - default * F(1, 32) == -F(1, 256)
assert rival[:2] == (F(1, 128), F(17, 128)) and rival[1] - cured[1] == fee - floor > zero
assert rider(toll, floor)[1] == rival[1] and floor / 2 == setup  # Weak zero-outside participation.
refusal_rent = default * (rival_toll - cost)  # Incumbent wins the tie after declining rider.
assert refusal_rent == F(1, 128) and floor + refusal_rent == fund_cap
assert fee - floor < refusal_rent and rider(toll, floor + refusal_rent)[0] == zero

for price, charge, cutoff in ((zero, zero, F(1, 2)), (toll, fee, F(11, 12)), (rival_toll, zero, F(4, 5))):
    assert (charge - brick[0]) / (default * (A - price - scrap)) == cutoff
    assert rider(price, charge, cutoff)[0] == zero
survives = one - F(1, 8)
assert F(4, 5) < survives < F(11, 12) and cured[0] - rider(toll, fee, survives)[0] == F(3, 512)
assert rider(toll, fee, survives)[0] == -F(1, 512) and rider(rival_toll, zero, survives)[0] == F(3, 1024)
old, new = F(1, 4) + F(3, 4), F(1, 4) + F(1, 3)  # Meta no-effort economy; q is unconditional.
assert F(3, 4) > (F(3, 4) - F(1, 4)) / one == F(1, 2) > F(1, 3)
assert old + F(1, 2) - one == F(1, 2) and new + one - one == F(7, 12)
assert new < F(3, 4) <= old and F(3, 4) - new == F(1, 6)
for theta, joint, baseline, exposed in ((F(7, 8), True, F(1, 8), F(3, 32)), (F(1, 2), True, F(3, 16), F(5, 32)),
                                       (F(1, 2), False, F(5, 16), F(9, 32))):
    open_quote = F(1, 8) + (one - theta) / 2
    outside = min(open_quote, F(1, 4)) if joint else open_quote
    assert outside - F(1, 16) == baseline and baseline - exposure == exposed

def evidence(written=None, signer=False, receipt=None, silence=None, request=None,
             agreed=None, award=None, effective=None, disputed=False):
    bid_day, window = F(4), F(2)
    if written is not None and signer and zero <= written <= bid_day:
        return True
    if award is not None and effective is not None and zero <= effective <= award <= bid_day:
        return True
    if receipt is None or silence is not True or disputed:
        return False
    end = receipt + window
    if request is not None and receipt <= request < end:
        end += one if agreed is None else agreed
    return end <= bid_day

assert evidence(written=F(3), signer=True) and not evidence(written=F(3)) and not evidence(written=F(5), signer=True)
assert evidence(receipt=one, silence=True) and not evidence(receipt=one) and not evidence(silence=True)
assert evidence(receipt=one, request=F(2), silence=True)
assert not evidence(receipt=one, request=F(2), agreed=F(2), silence=True)
assert not evidence(receipt=one, silence=True, disputed=True)
assert evidence(award=F(4), effective=F(3)) and not evidence(award=F(5), effective=F(3))

def workout(trigger="operator", trigger_day=one, run_day=F(2), support_day=F(2), prep_cash=bridge,
            parts=True, release_day=F(3), accepted=True, bid_day=F(4), settlement=F(5),
            independent=False, stay_cleared=True, price=toll):
    capable = trigger == "operator" or (trigger == "vendor" and independent)
    timely = (capable and trigger_day == one and trigger_day <= run_day <= F(2)
              and trigger_day <= support_day <= F(2) and prep_cash >= bridge and parts
              and F(2) <= release_day <= F(3) and accepted and stay_cleared
              and bid_day == F(4) and bid_day <= settlement <= F(5))
    return (bid - bridge - price, bridge) if timely else (scrap, zero)

assert workout() == workout(trigger="vendor", independent=True) == (A - toll, bridge)
assert workout(trigger="vendor", price=rival_toll) == workout(trigger="vendor") == (scrap, zero)
assert workout(trigger="vendor", independent=True, price=rival_toll) == (A - rival_toll, bridge)
assert workout(trigger="vendor", independent=True, parts=False) == (scrap, zero)
vendor_loss = workout(trigger="vendor")[0]
assert survives * workout()[0] + (1 - survives) * vendor_loss == survives * (A - toll)
for change in ({"trigger": "unconfirmed"}, {"run_day": F(3)}, {"support_day": F(3)}, {"trigger_day": F(2)},
               {"prep_cash": zero}, {"parts": False}, {"release_day": F(4)}, {"accepted": evidence()},
               {"bid_day": F(5)}, {"settlement": F(6)}, {"stay_cleared": False}):
    recovery, draw = workout(**change)
    assert (recovery, draw) == (scrap, zero) and finance(H, recovery, fee)[0] < zero
print("PASS — synthetic normalized witnesses for financing, participation, nesting and dated cure")
