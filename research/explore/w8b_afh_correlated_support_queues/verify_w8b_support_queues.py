"""Exact synthetic normalized witnesses for a two-job deadline window."""
from fractions import Fraction as F

ZERO, ONE, TWO = F(0), F(1), F(2)
W, LOSS, H = ONE, F(4), F(2, 3)


def ledger(p, joint, collision, staff, credit=ZERO):
    """Expected misses, breached windows, payroll, economic cost and accepted jobs."""
    assert max(ZERO, TWO*p-ONE) <= joint <= p <= ONE
    assert ZERO <= collision <= joint and credit >= ZERO
    # Requests and misses by state: none, either single, serial pair, tight pair.
    states = ((ONE-TWO*p+joint, ZERO, ZERO), (TWO*(p-joint), ONE, ZERO),
              (joint-collision, TWO, ZERO), (collision, TWO, ONE))
    misses = breaches = wages = ZERO
    for mass, calls, one_miss in states:
        unserved = (calls, one_miss, ZERO)[staff]
        misses += mass * unserved
        breaches += mass * (unserved > ZERO)
        wages += mass * (calls-unserved) * W
    payroll = wages + (H if staff == 2 else ZERO)
    return misses, breaches, payroll, payroll+LOSS*misses+credit*breaches, TWO-misses


def menu(p, joint, collision, credit=ZERO):
    return [ledger(p, joint, collision, staff, credit) for staff in range(3)]


def face(rows, per_job=False):
    """Zero excess coefficients certify every optimal ex ante mixture."""
    values = [cost/accepted if per_job else cost for _, _, _, cost, accepted in rows]
    return tuple(i for i, v in enumerate(values) if v == min(values))


old_p, new_p = F(1, 3), F(1, 4)
old_x = old_p**2
old = menu(old_p, old_x, old_x)
new = menu(new_p, new_p, new_p)
assert [r[3] for r in old] == [F(8, 3), ONE, F(4, 3)]
assert [r[3] for r in new] == [TWO, F(5, 4), F(7, 6)]
assert face(old) == face(old, True) == (1,)
assert face(new) == face(new, True) == (2,)
assert old[1][:3] == (old_x, F(1, 9), F(5, 9))
assert new[2][:3] == (ZERO, ZERO, F(7, 6))
old_unit = old[1][3]/old[1][4]
assert (old_unit, new[2][3]/new[2][4]) == (F(9, 17), F(7, 12))
assert new[2][3]/new[2][4] - old_unit == F(11, 204)
assert new[2][2]-old[1][2] == F(11, 18)
assert old[0][1] == F(5, 9) and new[1][1] == F(1, 4)
assert face(menu(ZERO, ZERO, ZERO)) == (0, 1)
for tolerance, minima in ((ZERO, (2, 2)), (old_x, (1, 2)), (new_p, (1, 0))):
    assert tuple(next(i for i, row in enumerate(rows) if row[1] <= tolerance)
                 for rows in (old, new)) == minima

staff_tie = H/(LOSS-W)
cost_tie = (old[1][3]-TWO*W*new_p)/(LOSS-W)
unit_tie = (TWO*old_unit-TWO*W*new_p)/(LOSS-W+old_unit)
reserve_unit = new[2][3]/TWO
ratio_staff_tie = (TWO*reserve_unit-TWO*W*new_p)/(LOSS-W+reserve_unit)
assert (staff_tie, cost_tie, unit_tie, ratio_staff_tie) == (
    F(2, 9), F(1, 6), F(19, 120), F(8, 43))
for x in (cost_tie, unit_tie):
    assert face(menu(new_p, new_p, x)) == (1,)
assert menu(new_p, new_p, cost_tie)[1][3] == old[1][3]
unit_row = menu(new_p, new_p, unit_tie)[1]
assert unit_row[3] == old_unit*unit_row[4]
assert face(menu(new_p, new_p, staff_tie)) == (1, 2)
assert face(menu(new_p, new_p, ratio_staff_tie), True) == (1, 2)
overhead_tie = (new[2][3]*old[1][4]-old[1][3]*TWO)/(TWO-old[1][4])
assert overhead_tie == F(11, 6)


def joint_at(rho):
    return new_p**2 + rho*new_p*(ONE-new_p)


for x, rho in ((unit_tie, F(23, 45)), (cost_tie, F(5, 9)), (staff_tie, F(23, 27))):
    assert joint_at(rho) == x
assert joint_at(F(-1, 3)) == ZERO and joint_at(ONE) == new_p
independent = menu(new_p, joint_at(ZERO), joint_at(ZERO))
serial = menu(new_p, new_p, ZERO)
assert face(independent) == face(serial) == (1,)
assert independent[1][3:] == (F(11, 16), F(31, 16))
assert serial[1][3:] == (F(1, 2), TWO)
assert independent[1][3] < new[2][3] < new_p*(W+LOSS) == F(5, 4)
assert new_p*F(4, 9) == old_x and new_p+F(1, 12) == old_p
assert menu(old_p, new_p, old_x)[1] == old[1]
assert staff_tie/new_p == F(8, 9)
# Local + remote cover both unless both jobs require hands on site.
for both, single, neither, residual, change in (
    (F(7, 8), F(1, 8), ZERO, F(7, 32), F(1, 96)),
    (F(15, 16), ZERO, F(1, 16), F(15, 64), -F(7, 192)),
):
    assert both+single+neither == ONE and both+single/TWO == F(15, 16)
    assert new_p*both == residual and H-(LOSS-W)*residual == change
    rows = menu(new_p, new_p, residual)
    assert rows[2][3]-rows[1][3] == change
assert H-(LOSS-W)*new_p*F(8, 9) == ZERO
clearance, traversal, deadline = F(3, 4), F(1, 2), ONE
assert all(max(ready, clearance)+traversal > deadline for ready in (ZERO, F(1, 2)))
half_slack = ONE/TWO
assert TWO*half_slack == ONE < TWO*(half_slack+F(1, 12))

delta_b = old[1][1]-new[2][1]
delta_cost = new[2][3]-old[1][3]
assert (delta_b, delta_cost) == (F(1, 9), F(1, 6))
assert delta_cost/delta_b == F(3, 2) and (new[2][2]-old[1][2])/delta_b == F(11, 2)
assert (old[2][3]-old[1][3])/old[1][1] == F(3)
for k, old_face in ((ZERO, (1,)), (F(3, 2), (1,)), (F(3), (1, 2)), (F(4), (2,))):
    billed_old = menu(old_p, old_x, old_x, k)
    billed_new = menu(new_p, new_p, new_p, k)
    assert face(billed_old) == old_face and face(billed_new) == (2,)
    gain = min(r[3] for r in billed_old)-min(r[3] for r in billed_new)
    assert gain == min(k*delta_b-delta_cost, F(1, 6))

k, fee, cash, transfer = TWO, F(8), F(1, 2), F(3, 2)
# On a tight pair, compare refusing both with serving the feasible job.
assert (TWO*LOSS+k) - (W+LOSS+k) == F(3)
vendor_serve, vendor_refuse = W+k, k
assert vendor_serve-vendor_refuse == ONE
assert new_p*(vendor_serve-vendor_refuse) == F(1, 4)
payroll_increase = new[2][2]-old[1][2]
remedy_saving = LOSS*(old[1][0]-new[2][0])
for alpha, beta, net in ((ONE, ONE, F(1, 18)), (ONE, ZERO, -F(7, 18)),
                         (ZERO, ZERO, -F(11, 18))):
    assert alpha*k*delta_b+beta*remedy_saving-payroll_increase == net
assert k*delta_b-delta_cost == F(1, 18)
assert cash-H == -F(1, 6) and cash+transfer-k == ZERO
assert fee-W-LOSS >= ZERO
assert payroll_increase < F(5, 8) < H and H-F(5, 8) == F(1, 24)
tight_wages = TWO*W
assert H+tight_wages == F(8, 3)
def support_balances(opening_cash, wages_due):
    booked = opening_cash-H
    return booked, booked-wages_due


assert support_balances(H, tight_wages) == (ZERO, -TWO)
assert support_balances(H+tight_wages, tight_wages) == (tight_wages, ZERO)
prior = F(1, 2)
assert ONE-H >= ZERO > ONE-H-prior and ONE-prior+transfer-k == ZERO
assert ONE-H+transfer+fee-prior-TWO*W >= ZERO
print("PASS | synthetic normalized witnesses | staffing, deadlines, accepted jobs,"
      " policy-specific credits and dated cash")
