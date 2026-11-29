"""Exact declared identities/witnesses; no solver, archive replay or parameter sweep."""
from fractions import Fraction as F

checks = []


def ck(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    checks.append(label)


def fund(b, k, transfer=F(0)):
    return b[0] >= k[0] and b[1] + transfer >= k[1] and sum(b) >= sum(k)


def threshold(deficits, loads):
    if any(d > 0 and l == 0 for d, l in zip(deficits, loads)):
        return None
    return max([F(0)] + [F(d, l) for d, l in zip(deficits, loads) if l > 0])


for marginal, cost, curvature, optimum in ((3, 1, 4, F(1, 2)), (0, 1, 4, F(0)), (8, 1, 4, F(1))):
    ck('F.COL', min(F(1), max(F(0), F(marginal-cost, curvature))), optimum)
ck('F.VALUE', F(1, 2)**2 * 3 / (1-F(1, 2)*(1-F(1, 3)))-1, F(1, 8))
ck('F.VALUE', F(0)/(1-F(1, 2))-1, F(-1))
ck('B1.CUT', (fund((5, 1), (2, 2)), fund((2, 2), (2, 2)), fund((5, 1), (2, 2), F(1))), (False, True, True))
D = (-3, 1, -2)
ck('B1.LEARN', threshold(D, (1, 0, 1)), None)
ck('B1.LEARN', (threshold(D, (0, 1, 1)), threshold(D, (F(1, 2), F(1, 2), 1))), (F(1), F(2)))
ck('B1.LEARN', threshold(D, (F(1, 2), F(1, 2), 1)) > 1, True)
for bills in ((1, 2), (2, 1), (F(3, 2), F(3, 2))):
    ck('B1.LEARN', (fund((5, 1), bills, F(1)), F(6)-sum(bills)+10), (True, F(13)))
H = (F(5)-2+5, F(1)+1-2+5)
L = (F(2)-2+5, F(2)-2+5+1)
ck('B1.INVOICE', (H, L, sum(H)-1, sum(L)-1, F(1)-1), ((F(8), F(5)), (F(5), F(6)), F(12), F(10), F(0)))
ck('B1.INVOICE', (H[0] > 5, H[1] > 2, H[1] < L[1]), (True, True, True))
ck('B2.MENU', (F(1)+1 >= 2, F(3, 2)-2, F(1) < 2), (True, F(-1, 2), True))
ck('B2.MENU', (F(3, 2)-1, F(4)-1-1), (F(1, 2), F(2)))
bonus = F(3, 4)
ck('B2.MENU', (F(3, 2)+bonus-2, 1+F(3, 2)+bonus-2, 4-1-1-bonus), (F(1, 4), F(5, 4), F(5, 4)))
ck('B2.MENU', F(5)-1-1 >= bonus, True)
gap, need, cap = F(3, 4)-F(5, 8), F(1, 2), F(2)
ck('B2.SIGNAL', (gap, need/gap, F(3, 4)*need/gap), (F(1, 8), F(4), F(3)))
ck('B2.SIGNAL', F(3, 4)*need/gap > cap, True)
ck('B3.RENEW', F(2, 3)*F(1, 2)/(1-F(2, 3)), F(1))
ck('B3.RENEW', F(1, 2)/(1-F(1, 2)), F(1))
ck('B3.RENEW', (F(1) > F(1, 2), F(4)-1-1 > 0), (True, True))


def prices(p1, p2):
    return (p1*(7-2*p1+p2), (p2-1)*(7-2*p2+p1))


ck('B4.PRICE', tuple(prices(F(a), F(b)) for a, b in ((4, 4), (4, 2), (2, 4), (2, 2))), ((12, 9), (4, 7), (14, 3), (10, 5)))
ck('B4.PRICE', (7-2*2+4 > 4, 7-2*2+2 > 4, 7 <= 8), (True, True, True))
ck('B4.PRICE', (14 > 12, 10 > 4, 9 > 7, 5 > 3, 10-12, 14-12), (True, True, True, True, -2, 2))
profits = []
for K, q1, q2 in ((4, F(4), F(7, 2)), (8, F(22, 5), F(17, 5))):
    ck('B4.QUANTITY', (min(F(K), (21-q2)/4), min(F(8), (18-q1)/4)), (q1, q2))
    profits.append((7-(2*q1+q2)/3)*q1)
ck('B4.QUANTITY', (tuple(profits), profits[1]-profits[0]), ((F(38, 3), F(968, 75)), F(6, 25)))
first1 = tuple(F(b-1) if b < 4 else F(0) for b in range(5))
first2 = tuple(F(b-3) if b <= 3 else F(0) for b in range(5))
ck('B4.AUCTION', (first1, first2), ((-1, 0, 1, 2, 0), (-3, -2, -1, 0, 0)))
ck('B4.AUCTION', (all(x <= 2 for x in first1), all(x <= 0 for x in first2), 4 < 6 <= 8, 3-1), (True, True, True, 2))
ck('B4.VICKREY', tuple(F(24)-3*(8-k)-k for k in (4, 8)), (F(8), F(16)))
ck('B5.PRIVATE', (12+2*F(1, 4), 4+6*F(3, 4), 12+2*F(1, 2), 4+6*F(1, 2)), (F(25, 2), F(17, 2), F(13), F(7)))
ck('B5.PRIVATE', (2-4*F(1, 2), 14-12, 10-4), (0, 2, 6))
for q, change in ((F(3, 4), F(1, 5)), (F(11, 12), F(-1, 5)), (F(5, 6), F(0))):
    def report_value(p):
        return p*(14-4*q)+(1-p)*(4+8*q)
    ck('B5.NOISE', report_value(F(3, 5))-report_value(F(2, 5)), change)
    for p in (F(2, 5), F(3, 5), 1-q, q):
        plus = p*q/(p*q+(1-p)*(1-q))
        minus = p*(1-q)/(p*(1-q)+(1-p)*q)
        ck('B5.NOISE', (plus > F(1, 2), minus > F(1, 2)), (p > 1-q, p > q))
    ck('B5.NOISE', (1-q < F(2, 5) < F(3, 5) < q, (14-4*q)-(4+8*q)), (True, 10-12*q))

for mask in range(64):
    H, L, T, S, w0, w1 = ((mask >> k) & 1 for k in range(6))
    if w0 > w1:
        continue
    R = H*(1-L)*T
    vals = [F(2, 3)*c-F(1, 4)*g+F(3, 2)*H*(w1 if c else w0)*int(bool(L or c*S or g*T)) for c, g in ((0, 0), (0, 1), (1, 0), (1, 1))]
    pos, neg = F(3, 2)*R*(w1-w0)*(1-S), F(3, 2)*R*w0*S
    ck('B6.IDENTITY', vals[3]-vals[2]-vals[1]+vals[0], pos-neg)
    ck('B6.IDENTITY', (pos >= 0, neg >= 0), (True, True))
    if S == 0 or w1 == w0:
        ck('B6.IDENTITY', (pos-neg >= 0 if S == 0 else pos-neg <= 0), True)


def world(n, w0, w1, S):
    means = (F(0), F(len(w0), n), F(len(w1 & S), n), F(len(w1), n))
    pos, neg = F(len((w1-w0)-S), n), F(len(w0 & S), n)
    return means, pos, neg


a, b, s = F(1, 2), F(3, 4), F(3, 8)
for S, expected in (({1, 7, 8}, F(1, 8)), ({1, 2, 3}, F(-1, 8))):
    means, pos, neg = world(8, {1, 2, 3, 4}, {1, 2, 3, 4, 5, 6}, S)
    ck('B6.MARGINALS', (pos-neg, b-a-F(len(S & {1, 2, 3, 4, 5, 6}), 8)), (expected, expected))
ck('B6.MARGINALS', b-a-b*s, F(-1, 32))
ck('B6.MARGINALS', tuple(tuple(8*x-(4 if g else 0) for x, g in zip(world(8, {1, 2, 3, 4}, {1, 2, 3, 4, 5, 6}, S)[0], (0, 1, 0, 1))) for S in ({1, 7, 8}, {1, 2, 3})), ((0, 0, 1, 2), (0, 0, 3, 2)))
ck('B6.THRESH', (b-a-F(1, 8) > 0, b-a-F(3, 8) < 0, b-a-(b-a), F(0)*(b-a-s)), (True, True, F(0), F(0)))
for j in (max(F(0), b+s-1), min(b, s)):
    for h in (max(F(0), a+j-b), min(a, j)):
        cells = (h, a-h, j-h, b-j-a+h, s-j, 1-b-s+j)
        ck('B6.BOUNDS', (min(cells) >= 0, sum(cells), sum(cells[:2]), sum(cells[:4]), cells[0]+cells[2]+cells[4]), (True, F(1), a, b, s))
cancel = world(4, {1, 2}, {1, 2, 3}, {1})
zero = world(4, {1, 2}, {1, 2, 3}, {3})
ck('B6.CANCEL', (cancel[0], zero[0]), ((F(0), F(1, 2), F(1, 4), F(3, 4)),)*2)
ck('B6.CANCEL', (cancel[1:], zero[1:]), ((F(1, 4), F(1, 4)), (F(0), F(0))))
ck('B6.BOUNDS', (max(F(0), a+F(1, 4)-b), min(a, F(1, 4))), (F(0), F(1, 4)))
for S, full in (({1}, cancel), ({3}, zero)):
    routine = world(4, {1, 2}, {1, 2}, S)[0]
    contrast = routine[3]-routine[2]-(full[0][1]-full[0][0])
    ck('B6.EXTRA', (contrast, full[1]-full[2]-contrast), (-full[2], full[1]))
ck('B7.SLOT', (max(0, 1, 2)-2-1, (0, 1, 2, max(1, 2))), (-1, (0, 1, 2, 2)))
parity = {(u, v): u ^ v for u in (0, 1) for v in (0, 1)}
ck('B7.XOR', tuple({parity[u, v] for v in (0, 1)} for u in (0, 1)), ({0, 1}, {0, 1}))
ck('B7.XOR', tuple({parity[u, v] for u in (0, 1)} for v in (0, 1)), ({0, 1}, {0, 1}))
ck('B7.XOR', (sum(F(1, 4) for _ in parity), 1-0-0+0, 1-1-1+1), (F(1), 1, 0))

for starts, w, d, expected in (((1, 2), F(1), 2, F(3, 2)), ((1,), F(2), 1, F(1))):
    occupancy = tuple(w*sum(starts[(t-lag) % len(starts)] for lag in range(d)) for t in range(len(starts)))
    rate = F(sum(starts), len(starts))
    ck('B8.CASH', (max(occupancy) <= 3, sum(occupancy)/F(len(starts)), rate, F(3//w, d)), (True, rate*w*d, expected, expected))
    ck('B8.CASH', (w*d, F(1, 4)*w*d), (F(2), F(1, 2)))
ck('B8.CASH', (2*F(2) > 3, F(3, 2) > 1), (True, True))
ck('B8.NET', tuple(F(method)+cash for method, cash in ((1, 0), (0, 1))), (F(1), F(1)))
U, C, B, L, P, R = F(1, 7), F(2, 3), F(3, 5), F(4, 5), F(5, 7), F(1, 2)
dk, dh, dw = F(1, 2), F(1, 3), F(1, 4)
mh, mw = L/dh, (P+R*L/dh)/dw
ck('B8.NET', ((U+C*mh+B*mw)/dk, (U+C*L/dh+B*P/dw+B*R*L/(dw*dh))/dk), (F(2218, 175),)*2)
ck('B9.ACCOUNTS', (500+72, 500+272+136, 908-572, 60+360-360, 572-272-136), (572, 908, 336, 60, 164))
ck('B9.ACCOUNTS', (336+100-100, 336+100-500, 8+6), (336, -64, 14))
ck('B10.ARCHIVE', (120 > 4*23, 413584+239456, F(321, 2)+159), (True, 653040, 240+F(153, 2)+3))
ck('B10.ARCHIVE', ((F(3, 4)-F(1, 2))*(42-45), (F(3, 4)-F(1, 2))*(50-45)), (F(-3, 4), F(5, 4)))
print('PASS:', len(checks), 'exact assertions;', len(set(checks)), 'named groups; zero solver/oracle/NumPy runs.')
print('Groups:', ', '.join(dict.fromkeys(checks)))
