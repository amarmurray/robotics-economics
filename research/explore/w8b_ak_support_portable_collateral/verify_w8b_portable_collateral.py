"""Exact synthetic normalized witnesses. All dates are illustrative relative days."""
from fractions import Fraction as F

p, idle = F(3, 4), F(1, 2)
one, zero = F(1), F(0)
I, W, C, A = F(65, 32), F(1, 16), F(1, 16), F(1, 4)
H, L = (F(13, 4), F(1, 4)), (F(49, 16), F(3, 16))
D = I - W
assert D == F(63, 32) and p * H[0] - I > p * L[0] - I
assert idle * (C + A + H[0]) + (one - idle) * C == F(29, 16)
gross_bid, senior_bridge = F(9, 32), F(1, 32)
assert gross_bid - senior_bridge == A


def finance(stack, sale, fee=zero):
    R, burden = stack
    good, bad = C + A + R, C + sale
    need, outside = D + fee, C + A + I + fee
    receipts = p * good + (one - p) * bad
    idle_cover = idle * good + (one - idle) * bad
    bonus = burden / (p - idle)
    capacity = receipts - p * bonus
    surplus = receipts - outside - burden
    idle_npv = idle_cover - outside
    assert idle_cover < capacity and idle_npv < zero < surplus
    share_ir = -idle_npv / (surplus - idle_npv)
    assert zero < share_ir < one and idle_cover + share_ir * (capacity - idle_cover) < capacity
    face = (need - (one - p) * bad) / p
    assert C + A <= face <= good  # No residual to operator even at best default sale.
    assert p * face + (one - p) * bad == need and W + need == I + fee
    ic = (p - idle) * (good - face) - burden
    assert (ic > zero) == (capacity > need) and (ic == zero) == (capacity == need)
    assert p * (good - face) - burden - (W + C + A) == surplus
    return capacity, surplus, ic, face


brick, portable, full = finance(H, zero), finance(L, A), finance(H, A)
assert (brick[:2], portable[:2], full[:2]) == (
    (F(31, 16), F(3, 32)), (F(131, 64), F(5, 64)), (F(2), F(5, 32)))
assert brick[1] > portable[1] > zero and brick[0] < D < portable[0]
assert D - brick[0] == F(1, 32) and D > C + A  # Ordinary collateral alone cannot cover setup.
for stack, (cap, npv, _, _) in ((L, portable), (H, full)):
    R, burden = stack
    assert cap == C + A + p * (R - burden / (p - idle))
    assert npv == p * R - I - burden   # P1.J1 with preowned invoice C+A.

scrap, toll, fee = zero, F(1, 16), F(3, 256)
monopoly = A - scrap
assert monopoly == F(1, 4) and finance(H, A - monopoly) == brick
rival_toll = F(3, 32)
assert A - max(scrap, A - rival_toll) == rival_toll
rival = finance(H, A - rival_toll)
assert rival[0] - D == F(1, 128) and rival[1] == F(17, 128)
lab, service, face_loss, k = F(1, 64), F(1, 64), F(1, 8), F(1, 256)
exposure = F(1, 4) * face_loss
assert exposure == F(1, 32) and service + face_loss == F(9, 64)
lab_t, oem_t = lab, service + exposure
assert lab_t + oem_t == toll and service + face_loss > oem_t
assert A - monopoly == scrap > A - (monopoly + F(1, 64))
assert monopoly - (lab + service + exposure) == F(3, 16) > zero  # Exercised at lender tie.
for charge, cost in ((lab_t, lab), (oem_t, service + exposure)):
    assert charge >= cost and fee / 2 - k + (one - p) * (charge - cost) == F(1, 512)
floor = 2 * k + (one - p) * (lab + service + exposure - toll)
cured = finance(H, A - toll, fee)
stepin_cap = (full[0] - D - fee) / (one - p)
assert stepin_cap == F(5, 64) and finance(H, A - stepin_cap, fee)[2] == zero
fund_cap = finance(H, A - toll)[0] - D
choice_cap = finance(H, A - toll)[1] - portable[1]
assert floor == F(1, 128) < fee < fund_cap == F(1, 64) < choice_cap == F(1, 16)
assert rival[1] > cured[1] == F(33, 256) > portable[1] and cured[2] > zero
assert cured[0] - D - fee == F(1, 256)
assert cured[3] == F(491, 192) and portable[3] == F(121, 48)
assert finance(H, A - toll)[1] - rival[1] == floor
assert finance(H, A - toll, fund_cap)[2] == zero
assert finance(H, A - toll, choice_cap)[1] == portable[1]
assert fee / 2 >= k and lab_t + (service + face_loss) == F(5, 32)
reserve = F(9, 64)  # Dedicated OEM performance liquidity outside the SPV's collateral.
assert oem_t < service + face_loss <= reserve
assert reserve - service - face_loss == zero and reserve - service >= face_loss
assert finance(H, A - toll, F(5, 256))[2] < zero


def threshold(charge, up_front):
    return (D + up_front - brick[0]) / ((one - p) * (A - charge - scrap))


for charge, up_front, cutoff in ((zero, zero, F(1, 2)), (toll, fee, F(11, 12))):
    assert threshold(charge, up_front) == cutoff
    assert finance(H, cutoff * (A - charge), up_front)[2] == zero
assert F(3, 4) > F(1, 2) > F(1, 3)  # Meta §3.2, independent no-effort restriction.
old, new = F(1, 4) + F(3, 4), F(1, 4) + F(1, 3)
assert (F(3, 4) - F(1, 4)) / one == F(1, 2)
assert old + F(1, 2) - one == F(1, 2) and new + one - one == F(7, 12)
assert new < F(3, 4) <= old and F(3, 4) - new == F(1, 6)
for theta, joint, baseline, exposed in ((F(7, 8), True, F(1, 8), F(3, 32)),
                                       (F(1, 2), True, F(3, 16), F(5, 32)),
                                       (F(1, 2), False, F(5, 16), F(9, 32))):
    open_quote = F(1, 8) + (one - theta) / 2
    outside = min(open_quote, F(1, 4)) if joint else open_quote
    assert outside - F(1, 16) == baseline and baseline - exposure == exposed


def evidence(written=None, signer=False, receipt=None, silence=None, request=None,
             agreed=None, award=None, effective=None, disputed=False):
    """Earliest qualifying route usable at bid, with a proven nonresponse history."""
    bid, window = F(4), F(2)
    if written is not None and signer and zero <= written <= bid:
        return True
    if award is not None and effective is not None and zero <= effective <= award <= bid:
        return True
    if receipt is None or silence is not True or disputed:
        return False
    end = receipt + window
    if request is not None and receipt <= request < end:
        end += one if agreed is None else agreed
    return end <= bid


assert evidence(written=F(3), signer=True) and not evidence(written=F(3))
assert not evidence(written=F(5), signer=True) and not evidence(receipt=None, silence=True)
assert evidence(receipt=one, silence=True) and not evidence(receipt=one)
assert evidence(receipt=one, request=F(2), silence=True)
assert not evidence(receipt=one, request=F(2), agreed=F(2), silence=True)
assert not evidence(receipt=one, silence=True, disputed=True)
assert evidence(award=F(4), effective=F(3)) and not evidence(award=F(5), effective=F(3))


def qualifies(trigger, trigger_day, run_day, support_day, prep_cash, parts, release_day,
              accepted, bid_day, settlement):
    return (trigger in ("operator", "vendor") and trigger_day == one
            and trigger_day <= run_day <= F(2) and trigger_day <= support_day <= F(2)
            and prep_cash >= senior_bridge and parts and F(2) <= release_day <= F(3)
            and accepted and bid_day == F(4) and bid_day <= settlement <= F(5))


def sale_for(trigger="operator", trigger_day=one, run_day=F(2), support_day=F(2),
             prep_cash=senior_bridge, parts=True, release_day=F(3), accepted=True,
             bid_day=F(4), settlement=F(5)):
    ok = qualifies(trigger, trigger_day, run_day, support_day, prep_cash, parts, release_day,
                   accepted, bid_day, settlement)
    return gross_bid - senior_bridge - toll if ok else scrap


assert sale_for() == sale_for(trigger="vendor") == A - toll
for change in ({"trigger": "unconfirmed"}, {"run_day": F(3)}, {"support_day": F(3)},
               {"trigger_day": F(2)}, {"prep_cash": zero}, {"parts": False}, {"release_day": F(4)},
               {"accepted": evidence()}, {"bid_day": F(5)}, {"settlement": F(6)}):
    assert sale_for(**change) == scrap and finance(H, scrap, fee)[0] < D + fee
print("PASS — synthetic normalized witnesses for financing, participation, nesting and dated cure")
