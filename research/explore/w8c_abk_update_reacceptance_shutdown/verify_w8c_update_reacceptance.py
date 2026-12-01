"""Exact checks for a voluntary checkpoint installation. Use --scope on the author branch."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

Z, I = F(0), F(1)
step = F(1, 1440)
p, r, k, m, w, z = F(1, 4), F(2), I, F(3, 2), F(1, 2), F(1, 2)
t, beta, cash, v, telemetry = F(2), F(1, 2), F(17, 4), F(12), F(2)

def crossing(margin, threshold):
    values = [margin(threshold + shift) for shift in (-step, Z, step)]
    assert values[0] < Z == values[1] < values[2], (threshold, values)

def cost(time):
    return k + (m + w) * (time + p * r)

def bills(elapsed):
    return k + (w + z) * elapsed

def site(gain):
    return (I - p) * beta * v * gain - cost(t)

def lab(gain):
    return (I - p) * ((I - beta) * v + telemetry) * gain

assert (cost(t), bills(t+r), site(I), lab(I)) == (6, 5, F(-3, 2), 6)
crossing(lambda g: site(g) + lab(g), F(4, 7))
crossing(site, F(4, 3))
crossing(lambda g: site(g) + I, F(10, 9))  # mandatory vs funded human option
crossing(lambda b: b - bills(t+r), F(5))
surplus, quarter = site(I) + lab(I), F(1, 4)
assert (t + p*r, surplus, surplus - quarter) == (F(5, 2), F(9, 2), F(17, 4))
crossing(lambda fee: fee - quarter, quarter)  # signer compares fee net of effort to refusal
assert -quarter < Z and -F(1, 2) < Z < surplus  # unpaid signer, and lab rent lost on exit
def mandate(gain, balance, refusal_loss=I):
    return balance >= bills(t+r) and site(gain) >= -refusal_loss

assert not mandate(I, F(5)) and not mandate(F(2), cash)
assert mandate(F(10, 9), F(5)) and not mandate(F(10, 9)-step, F(5))
assert mandate(F(6, 5), F(5)) and -I < site(F(6, 5)) < Z < site(F(2))
for loss in (-site(I)-step, -site(I), -site(I)+step):
    assert mandate(I, bills(t+r), loss) == (loss >= -site(I)) and not mandate(I, cash, loss)

def rider(up, late):
    return min(cash + up - bills(t+r), site(I) + up + late)

early, total = bills(t+r) - cash, -site(I)
assert (early, total) == (F(3, 4), F(3, 2)) and rider(Z, total) < Z
crossing(lambda x: rider(x, total), early)
crossing(lambda credit: rider(I, credit - I), total)
for bound in (early, total, lab(I)):  # opening lab funds, total funds, site demand ceiling
    crossing(lambda offer: offer - bound, bound)
assert rider(early, total - early) == Z and lab(I) - total == F(9, 2)
assert rider(early, lab(I) - early) == Z and site(I) + lab(I) > Z
assert max(Z, bills(t+r) - F(3), -site(I)) == F(2)  # cash may set total grant
crossing(lambda u: bills(u)-cash, F(13, 4))
assert (bills(Z), cash-bills(t), bills(t+r)-cash) == (I, F(5, 4), early)
calls = tuple(max(Z, bills(u)-cash) for u in (t, t+r))
assert calls == (Z, early) and p*early == F(3, 16) and total-p*early == F(21, 16)
assert site(I)+total-p*early == -F(3, 16) and cash+early-bills(t+r)-early == -early
def repayable(takeouts):
    return all(payment >= called for payment, called in zip(takeouts, calls, strict=True))
assert repayable((Z, early)) and not repayable((early, Z)) and not repayable((Z, early-step))
def proposer_rent(price):
    return price + telemetry if Z <= price <= v else Z

assert proposer_rent(-step) == proposer_rent(v+step) == Z < proposer_rent(Z) == telemetry < proposer_rent(v-step) < proposer_rent(v)

shadow_fee = F(1, 4)
crossing(lambda time: cost(time) + shadow_fee - (I-p)*beta*v, F(9, 8))
crossing(lambda time: bills(time+r) + shadow_fee - cash, I)
crossing(lambda fee: fee - (cost(t) - cost(I)), F(2))
crossing(lambda fee: fee + cost(I) - (I-p)*(v+telemetry), F(13, 2))
shadow_site = site(I) + cost(t) - cost(I) - shadow_fee
assert cash == bills(I+r) + shadow_fee and shadow_site == F(1, 4)
assert shadow_site + lab(I) == F(25, 4) and shadow_site-site(I) == F(7, 4) > Z  # lab earnings agree across routes

def major_margin(b, incumbent, summit, failure=p, charge=F(2)):
    return b * (I-failure) * (summit-incumbent) - charge

def continuation(b, incumbent, summit, balance=F(3), peak=F(3), failure=p, charge=F(2)):
    gain = major_margin(b, incumbent, summit, failure, charge)
    return b*incumbent + (max(Z, gain) if balance >= peak else Z)

def early_margin(time, b, summit=F(12), rate=F(15, 4)):
    residual = continuation(b, F(4), summit) - continuation(b, Z, summit)
    return (I-p) * (b*rate*(F(6)-time) + residual) - cost(time)

for old, cutoff in [(Z, F(2, 9)), (F(4), F(1, 3))]:
    crossing(lambda b: major_margin(b, old, F(12)), cutoff)
crossing(lambda b: early_margin(t, b), beta)
crossing(lambda time: -early_margin(time, beta), t)
crossing(lambda time: time + r - F(6), F(4))  # rollback before next window
crossing(lambda time: bills(time+r) - F(6), F(3))  # early budget in cadence witness
for time, value in [(F(7, 4), F(109, 128)), (F(9, 4), F(-109, 128))]:
    assert early_margin(time, beta) == value and bills(time+r) <= F(6) and time+r <= F(6)
assert continuation(beta, F(4), F(12)) - continuation(beta, Z, F(12)) == beta
for old, cutoff in [(Z, F(1, 3)), (F(4), F(2, 3))]:
    crossing(lambda b: major_margin(b, old, F(8)), cutoff)
assert continuation(beta, F(4), F(8)) - continuation(beta, Z, F(8)) == I
for summit, margins in [(F(12), (F(5, 2), I)), (F(8), (I, F(-1, 2)))]:
    assert tuple(major_margin(beta, old, summit) for old in (Z, F(4))) == margins
for old in (Z, F(4)):
    assert continuation(beta, old, F(12), F(3)-step) == beta*old < continuation(beta, old, F(12))
    assert continuation(beta, old, F(12), F(3)+step) == continuation(beta, old, F(12))
    assert continuation(beta, old, F(12), Z, Z, Z, Z) == beta*F(12)  # frictionless major

for scale in (Z, step, I):  # shrink all physical bills and clocks
    assert scale*k + (m+w)*(scale*t+p*scale*r) == scale*cost(t)
    assert scale*k + (w+z)*(scale*t+scale*r) == scale*bills(t+r)
    scaled_cost = scale*k + (m+w)*(scale*t + scale*p*scale*r)
    assert beta*v - ((I-scale*p)*beta*v-scaled_cost) == scale*(p*beta*v+k+(m+w)*(t+scale*p*r))
assert beta*F(15, 4)*F(6) > Z  # frictionless minor earns live service before major
assert -step*bills(t+r) < Z == -Z*bills(t+r)  # zero available balance and vanishing bill
assert Z*v-cost(t) < Z == Z*v  # zero site share: costly refusal, free tie
crossing(lambda gap: gap + quarter + quarter - I, F(1, 2))
crossing(lambda auth: quarter + quarter + auth + quarter - I, quarter)
assert quarter + quarter + F(3, 8) + quarter == F(9, 8)

floor, upper, rig = F(71, 72) - F(1, 2), F(5, 8) - F(1, 16), F(1, 16)
crossing(lambda fee: fee - rig - floor, F(79, 144))
crossing(lambda fee: fee - (upper-quarter*F(1, 18)), F(79, 144))
crossing(lambda face: floor + rig + quarter*face - upper, F(1, 18))
assert upper - floor == F(11, 144)
bill, local = F(1, 8), F(1, 9)
gap = 2 * max(Z, bill-local)
crossing(lambda pool: pool-gap, F(1, 36))
assert max(Z, gap - F(1, 36)) == Z and max(Z, bill-local) == F(1, 72)
first = gap - F(1, 72)
crossing(lambda line: line - max(Z, first, first-F(1, 72)), F(1, 72))
crossing(lambda debit: debit-F(13, 56), F(13, 56))
assert 2*bill-F(13, 56) == F(1, 56) and bill < F(13, 56)
crossing(lambda debit: debit-F(5, 14), F(5, 14))

if __name__ == "__main__" and sys.argv[1:]:
    if sys.argv[1:] != ["--scope"]:
        raise SystemExit("Usage: verify_w8c_update_reacceptance.py [--scope]")
    script = Path(__file__).resolve()
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=script.parents[3], text=True).splitlines()
    base = "87386203b00f1d3836eea2fc664ce4f562e5081a"
    owned = [script.with_name("UPDATE_TRIGGERED_REACCEPTANCE_SHUTDOWN.md"), script]
    assert git("diff", "--name-status", base) == ["M\t" + str(p.relative_to(script.parents[3])) for p in owned]
    assert not git("ls-files", "--others", "--exclude-standard")

if __name__ == "__main__":
    print("[SYNTHETIC NORMALIZED WITNESS] All exact cutoff, deviation and nesting checks passed.")
