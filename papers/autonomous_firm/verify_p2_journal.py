"""Named exact P2.J1/J2 witnesses; analytical proofs cover the parameter regions."""
from fractions import Fraction as F


def secondary(d, b, h=F(1), mass=F(1), s=F(1), slope=F(1, 6)):
    assert 0 <= d <= 1 and 0 <= b <= 1 and 0 <= h <= 1
    assert mass > 0 and s > 0 and slope > 0
    e, cost, salvage = h*b, d*s, (1-d)*s
    if e == 0 or cost >= 1:
        return None, F(0), salvage, None
    price = max((slope+e*cost)/(slope+e), 1-mass*e)
    quantity = 1-price
    assert 0 < quantity <= mass*e and cost < price < 1
    assert quantity == e*min(max(F(0), price-cost)/slope, mass)
    assert (quantity == mass*e) == (1-cost >= mass*(slope+e))
    assert (price <= F(1, 2)) == (slope <= e*(1-2*cost) and mass*e >= F(1, 2))
    return price, quantity, salvage, price+salvage


def site(price, access=F(1)):
    retained = access if price is None else access-max(F(0), access-price)
    info = (2+retained)/2-max(F(0), (retained-2)/2)
    gap = info/2-F(5, 8)
    assert gap == min(retained, F(2))/4-F(1, 8)
    return gap


def check_j1():
    ample = secondary(F(1, 8), F(1))
    assert ample == (F(1, 4), F(3, 4), F(7, 8), F(9, 8))
    assert site(ample[0]) == -F(1, 16)
    interior_tie = secondary(F(5, 12), F(1))
    assert interior_tie == (F(1, 2), F(1, 2), F(7, 12), F(13, 12))
    scarce = secondary(F(1, 8), F(1, 4))
    assert scarce == (F(3, 4), F(1, 4), F(7, 8), F(13, 8))
    assert secondary(F(1, 8), F(1), h=F(1, 4)) == scarce
    capacity_tie = secondary(F(1, 8), F(1), mass=F(1, 2))
    assert capacity_tie == (F(1, 2), F(1, 2), F(7, 8), F(11, 8))
    branch_join = secondary(F(1, 8), F(1), mass=F(3, 4))
    assert branch_join == ample
    for quote in (interior_tie, capacity_tie):
        assert site(quote[0]) == 0
    assert site(scarce[0]) == F(1, 16)
    for quote in (ample, interior_tie, scarce, capacity_tie, branch_join):
        price, quantity, salvage, gross = quote
        assert gross-salvage == price and price+salvage-gross == 0
        assert site(price, F(0)) == -F(1, 8)
    price, quantity, salvage, gross = ample
    cutoff = price-F(1, 8)
    assert cutoff == F(1, 8) and gross-(1+cutoff) == 0
    assert gross-1 > 0 > gross-(1+F(1, 6))
    assert F(1, 8)-price < 0 < F(1, 2)-price  # Buyer choices.
    assert scarce[3]-(1+F(1, 6)) == F(11, 24) > 0  # All eligible owners sell.
    for d, b, h in ((F(1, 8), F(0), F(1)), (F(1), F(1), F(1)),
                    (F(1, 8), F(1), F(0))):
        p, q, s, gross = secondary(d, b, h)
        assert p is None and gross is None and q == 0
        assert site(p) == F(1, 8) and site(p, F(0)) == -F(1, 8)
    assert secondary(F(1), F(1), s=F(2))[:2] == (None, F(0))
    first_change = F(3, 4)*F(1, 2)-F(1, 4)*F(1, 2)
    assert first_change == F(1, 4)
    assert first_change-F(1, 16) == F(3, 16) > 0
    assert first_change-F(1, 3) == -F(1, 12) < 0
    assert first_change-F(1, 4) == 0
    def licensed(q):  # Aggregate corollary: reprice a mass-one focal cohort.
        focal_demand = (1-q)/2
        total_price = (F(1, 6)*(1+focal_demand)+F(1, 4))/F(7, 6)
        quantity = 1-total_price+focal_demand
        assert total_price == (6-q)/14 and quantity == (15-6*q)/14
        assert quantity == (total_price-F(1, 4))/F(1, 6) < 1
        assert F(1, 8) < total_price < F(1, 2) < 1
        return total_price, quantity, quantity*F(1, 8)
    routine, waived = licensed(F(1, 4)), licensed(F(3, 4))
    assert routine == (F(23, 56), F(27, 28), F(27, 224))
    assert waived == (F(3, 8), F(3, 4), F(3, 32))
    assert waived[0] < licensed(F(1, 2))[0] < routine[0]
    assert site(routine[0]) == -F(5, 224) and site(waived[0]) == -F(1, 32)
    assert routine[0]-F(1, 8)+F(7, 8) == F(65, 56)
    assert waived[0]-F(1, 8)+F(7, 8) == F(9, 8)
    assert first_change-routine[2] == F(29, 224)
    assert first_change-routine[2]-F(1, 16) == F(15, 224) > 0
    assert first_change-routine[2]-F(1, 3) == -F(137, 672) < 0


def menu(gain, low, high, q, xl, xh):
    assert 0 < low < high and 0 < q < 1 and 0 <= xh <= xl <= 1
    th, tl = high*xh, low*xl+(high-low)*xh
    ul, uh = tl-low*xl, th-high*xh
    assert ul >= 0 and uh >= 0  # Both IR constraints.
    assert ul >= th-low*xh and uh >= tl-high*xl  # Both IC constraints.
    profit = q*(gain*xl-tl)+(1-q)*(gain*xh-th)
    coefficient = (1-q)*(gain-high)-q*(high-low)
    cutoff = high+q*(high-low)/(1-q)
    assert coefficient == (1-q)*(gain-cutoff)
    assert profit == q*(gain-low)*xl+coefficient*xh
    return profit, (tl, th), (ul, uh), cutoff, coefficient


def check_j2():
    low, high, q = F(1), F(2), F(3, 4)
    screen = menu(F(3), low, high, q, F(1), F(0))
    pool = menu(F(3), low, high, q, F(1), F(1))
    assert screen == (F(3, 2), (F(1), F(0)), (F(0), F(0)), F(5), -F(1, 2))
    assert pool[0] == 1 and pool[2] == (F(1), F(0))
    assert high < 3 < screen[3] and screen[0] > pool[0] > 0
    assert q > (3-high)/(3-low) and (1-q)*(3-high) == F(1, 4)
    informed = q*(3-low)+(1-q)*(3-high)
    assert informed == F(7, 4) and informed-screen[0] == F(1, 4)
    changed_prior = menu(F(3), low, high, F(1, 4), F(1), F(1))
    assert changed_prior[0] == 1 and changed_prior[3:] == (F(7, 3), F(1, 2))
    boundary = menu(F(5), low, high, q, F(1), F(1, 2))
    assert boundary == (F(3), (F(3, 2), F(1)), (F(1, 2), F(0)), F(5), F(0))
    assert menu(F(5), low, high, q, F(1), F(0))[0] == boundary[0]
    assert menu(F(5), low, high, q, F(1), F(1))[0] == boundary[0]
    clears = menu(F(6), low, high, q, F(1), F(1))
    assert clears[0] == 4 and clears[4] == F(1, 4) > 0
    assert menu(F(1), low, high, q, F(1, 2), F(0))[0] == 0
    assert menu(F(1, 2), low, high, q, F(0), F(0))[0] == 0
    assert menu(F(1, 2), low, high, q, F(1), F(0))[0] < 0
    efficient_low = menu(F(3, 2), low, high, q, F(1), F(0))
    assert efficient_low[0] == F(3, 8) > 0 and efficient_low[4] < 0
    epsilon = F(1, 4)
    assert low < low+epsilon < high and q*(3-low-epsilon) == F(21, 16) > pool[0]
    assert 3-(high+epsilon) == F(3, 4) > 0 and high+epsilon-high > 0
    assert high < F(5, 2) < 3  # Profitable post-rejection renegotiation, if allowed.


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_j1()
    check_j2()
    print("PASS: P2.J1 resale clearing, access cutoffs and conditional OEM policy")
    print("PASS: P2.J2 IC/IR, private-cost exclusion, clearance and boundary lotteries")
    print("Scope: exact synthetic witnesses; independent scoped Gate B+C remains pending")
