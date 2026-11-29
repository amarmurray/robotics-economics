"""P1.J exact declared certificates and witnesses; no search, solver or sweep."""
from fractions import Fraction as F

checks = []


def ck(label, actual, expected=True):
    assert actual == expected, (label, actual, expected)
    checks.append(label)


def finance(I, W, C, h, ph=F(3, 4), pl=F(1, 4), R=F(4)):
    I, W, C, h = map(F, (I, W, C, h))
    gap, D = ph-pl, I-W
    bmin = h/gap
    PH, N, N0 = ph*(R-bmin), ph*R-I-h, pl*R-I
    omega, M = pl*bmin, W+C+ph*(R-bmin)-I
    d = min(C, D)
    b = R-(D-d)/ph
    theta = -N0/(N-N0)
    PLL = max(PH, pl*R+theta*(PH-pl*R))
    ck('J1.PRIMITIVES', 0 <= W < I and 0 <= pl < ph <= 1 and gap*R > h > 0)
    ck('J1.WEDGE', M, N+W+C-omega)
    ck('J1.MENU', (d+ph*(R-b)-D, -(I-D)-d+ph*b-h), (F(0), N))
    ck('J1.CASH-LL', W+D == I and 0 <= d <= C and 0 <= b <= R)
    return D, bmin, PH, N, N0, M, b, gap*b-h, PLL


arms = []
for I, h, expected in (
    (F(5, 3), F(1), (F(1, 3), F(-2, 3), F(3, 2), F(-1, 6), F(16, 9), F(-1, 9))),
    (F(13, 6), F(1, 2), (F(1, 3), F(-7, 6), F(9, 4), F(1, 12), F(10, 9), F(1, 18))),
):
    D, bmin, PH, N, N0, M, b, ic, PLL = finance(I, 0, 0, h)
    ck('J1.EQUAL-SAVING', (N, N0, PH, M, b, ic), expected)
    ck('J1.LOTTERY-DOMINANCE', PLL == PH and PH >= 1 and N > 0 > N0)
    arms.append((M, ic))
ck('J1.SIGN-FLIP', arms[0][0] < 0 < arms[1][0] and arms[0][1] < 0 < arms[1][1])
ck('J1.INCIDENCE', (F(1, 2), F(3, 4)/F(1, 2)*F(1, 2)), (F(1, 2), F(3, 4)))
for C, bonus, margin, ic in (
    (F(7, 4), F(4), F(3, 2), F(1)),
    (F(1, 2), F(7, 3), F(1, 4), F(1, 6)),
    (F(0), F(5, 3), F(-1, 4), F(-1, 6)),
    (F(1, 4), F(2), F(0), F(0)),
):
    result = finance(F(7, 4), 0, C, 1)
    ck('J1.REGIONS-TIE', (result[6], result[5], result[7]), (bonus, margin, ic))
    ck('J1.REGIONS-TIE', (result[3], result[4], result[8]), (F(1, 4), F(-3, 4), F(3, 2)))
no_false = finance(F(7, 4), 0, 0, 1, pl=F(0))
ck('J1.ZERO-FALSE-PASS', no_false[5] == no_false[3] > 0)
ph, pl, h, R, excess = F(3, 4), F(1, 4), F(1), F(4), F(5, 7)
bmin, PH, D = h/(ph-pl), ph*(R-h/(ph-pl)), F(7, 4)
ck('J1.EXCESS-ADVANCE', PH+excess-(D+excess), PH-D)
u0, spread = F(1, 7), bmin+F(1, 9)
ck('J1.RESIDUAL-BOUND', u0+ph*spread > ph*bmin)
theta, pq = F(3, 4), pl+F(3, 4)*(ph-pl)
ck('J1.FIXED-MIX', pq*(R-bmin) <= PH)
ck('J1.MIX-VS-LOTTERY', pl*R+theta*(PH-pl*R)-pq*(R-bmin), (1-theta)*pl*bmin)
D, bmin, PH, N, N0, M, b, ic, PLL = finance(F(8, 3), F(3, 2), 0, 1, pl=F(1, 2), R=F(5))
theta_ir, theta_star = -N0/(N-N0), (F(5, 2)-D)/(F(5, 2)-PH)
ck('J1.LOTTERY-ENVELOPE', (PH, D, M, PLL, theta_ir, theta_star), (F(3, 4), F(7, 6), F(-5, 12), F(4, 3), F(2, 3), F(16, 21)))
ck('J1.LOTTERY-OPTIMUM', (F(5, 2)+theta_star*(PH-F(5, 2)), N0+theta_star*(N-N0)), (D, F(1, 42)))
lottery_b, lottery_t = F(109, 27), F(3, 4)
high_net, low_net = F(3, 4)*(5-lottery_b)-D, F(5, 2)-D
ck('J1.LOTTERY-STRICT', (high_net, low_net, F(1, 4)*lottery_b-1), (F(-4, 9), F(4, 3), F(1, 108)))
ck('J1.LOTTERY-STRICT', (lottery_t*high_net+(1-lottery_t)*low_net, N0+lottery_t*(N-N0)), (F(0), F(1, 48)))
ck('J1.LOTTERY-BOUNDARY', theta_ir < lottery_t < theta_star < 1 and PH < D < PLL and 0 < bmin < lottery_b < F(5) and N > 0 > N0)

cF, cR, cap, p, k = F(1), F(2), F(4), F(1, 2), F(3, 4)
m, g = cap-cR, cR-cF
ur = (1-p)*m
L, uf = cR+ur, g+ur
atom = uf/(cap-cF)


def focal_cdf(x):
    return (1-ur/(x-cR))/p


def rival_continuous_cdf(x):
    return 1-uf/(x-cF)


ck('J2.SUPPORT', 0 <= cF < cR < L < cap and ur > 0 and uf > 0 and 0 < atom < 1)
ck('J2.ENDPOINTS', (focal_cdf(L), focal_cdf(cap), rival_continuous_cdf(L)), (F(0), F(1), F(0)))
ck('J2.ATOM', (atom, rival_continuous_cdf(cap)+atom), (F(2, 3), F(1)))
ck('J2.DERIVATIVE-SIGNS', ur/p > 0 and uf > 0 and L-cR > 0 and L-cF > 0)
for x in (L, F(7, 2), cap):
    ff, fr = focal_cdf(x), rival_continuous_cdf(x)
    ck('J2.FOCAL-BR', (x-cF)*(1-fr), uf)
    ck('J2.RIVAL-BR', (x-cR)*(1-p*ff), ur)
ck('J2.INTERIOR', (focal_cdf(F(7, 2)), rival_continuous_cdf(F(7, 2))), (F(2, 3), F(1, 5)))
ck('J2.RESERVE-TIE', ((cap-cF)*atom, (cap-cR)*(1-p)), (uf, ur))
ck('J2.BELOW-SUPPORT', (L-cF, L-cR), (uf, ur))
for x in (cF, cR, F(5, 2)):
    ck('J2.FOCAL-LOWER', x-cF < uf)
for x in (cR, F(5, 2)):
    ck('J2.RIVAL-LOWER', x-cR < ur)
ck('J2.REJECT-ABSTAIN', F(0) < min(uf, ur))
ck('J2.PUBLIC-BR', cR-cF == g > 0 and F(0) == cR-cR)
ck('J2.PUBLIC-MIX', F(1, 4)*(cap-cF) <= g)


def public_pair(x, y):
    if x is not None and (y is None or x <= y):
        return x-cF, F(0)
    return F(0), F(0) if y is None else y-cR


def public_uniform(x):
    if x is None or x > 3:
        return F(0)
    return x-cF if x < cR else (x-cF)*(3-x)


ck('J2.PUBLIC-POLYNOMIAL', (-F(1), 3+cF, -3*cF), (-F(1), 2*cR, g-cR*cR))
for x, value in ((cF, F(0)), (F(3, 2), F(1, 2)), (cR, g), (F(5, 2), F(3, 4)), (F(3), F(0)), (cap, F(0)), (None, F(0))):
    ck('J2.PUBLIC-UNIFORM', public_uniform(x), value)
for y in (cR, F(5, 2), F(3), cap, None):
    ck('J2.PUBLIC-RIVAL-INDIFFERENCE', public_pair(cR, y), (g, F(0)))
    ck('J2.FOCAL-FLOOR-DOMINANCE', (public_pair(cF, y)[0], public_pair(cR, y)[0]), (F(0), g))
for x in (cF, cR, F(3), cap, None):
    ck('J2.RIVAL-FLOOR-DOMINANCE', public_pair(x, F(3))[1] >= public_pair(x, cR)[1] == 0)
ck('J2.RIVAL-DOMINANCE-WITNESS', (public_pair(cap, cR)[1], public_pair(cap, F(3))[1]), (F(0), F(1)))
ck('J2.PUBLIC-MIXED-DEVIATION', (public_uniform(cR)+public_uniform(F(5, 2)))/2, F(7, 8))
ck('J2.PUBLIC-MIXED-INDIFFERENCE', sum(w*public_pair(cR, y)[1] for w, y in ((F(1, 3), cR), (F(2, 3), F(5, 2)))), F(0))
ck('J2.DISCLOSURE', uf-g, (1-p)*m)
vs, vd = p*uf-k, p*g-k
ck('J2.SIGN-FLIP', (vs, vd, max(F(0), vs), max(F(0), vd)), (F(1, 4), F(-1, 4), F(1, 4), F(0)))
ck('J2.ATTEMPT-INTERVAL', p*g < k < p*uf)
ck('J2.ATTEMPT-TIES', (p*g-p*g, p*uf-p*uf), (F(0), F(0)))
ck('J2.NO-DISCLOSURE-RENT', ((1-F(1))*m, (1-p)*F(0)), (F(0), F(0)))
old, new = F(3, 4), F(7, 8)
vold, vnew = old*(g+(1-old)*m), new*(g+(1-new)*m)
ck('J2.ANNOUNCED', (vold, vnew, vnew-vold), (F(9, 8), F(35, 32), F(-1, 32)))
ck('J2.ANNOUNCED', vnew-vold, (new-old)*(g+(1-old-new)*m))
ck('J2.FIXED-INFO', (new-old)*(g+(1-old)*m), F(3, 16))
print('PASS:', len(checks), 'exact assertions;', len(set(checks)), 'named groups; zero solver/oracle/NumPy runs.')
print('Groups:', ', '.join(dict.fromkeys(checks)))
