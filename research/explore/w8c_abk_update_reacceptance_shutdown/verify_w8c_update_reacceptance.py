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

def draw(time):
    return k + (w + z) * (time + r)

def site(gain):
    return (I - p) * beta * v * gain - cost(t)

def lab(gain):
    return (I - p) * ((I - beta) * v + telemetry) * gain

assert (cost(t), draw(t), site(I), lab(I)) == (6, 5, F(-3, 2), 6)
crossing(lambda g: site(g) + lab(g), F(4, 7))
crossing(site, F(4, 3))
crossing(lambda g: site(g) + I, F(10, 9))  # mandatory vs funded human option
crossing(lambda b: b - draw(t), F(5))
assert site(I) < -I and draw(t) > cash and site(I) + lab(I) == F(9, 2)
assert site(F(6, 5)) > -I and site(F(6, 5)) < Z and site(F(2)) > Z
def mandate(gain, balance):
    return balance >= draw(t) and site(gain) >= -I

assert not mandate(I, F(5)) and not mandate(F(2), cash)
assert mandate(F(10, 9), F(5)) and not mandate(F(10, 9)-step, F(5))
assert mandate(F(6, 5), F(5)) and -F(1, 2) < Z < lab(I) + site(I)

def rider(up, late):
    return min(cash + up - draw(t), site(I) + up + late)

early, total = draw(t) - cash, -site(I)
assert (early, total) == (F(3, 4), F(3, 2)) and rider(Z, total) < Z
crossing(lambda x: rider(x, total), early)
crossing(lambda credit: rider(I, credit - I), total)
crossing(lambda room: room - early, early)  # lab's free booking cash
crossing(lambda room: room - total, total)  # lab's maximum total grant
crossing(lambda ask: ask - lab(I), lab(I))  # above ask rejected by funding lab
assert rider(early, total - early) == Z and lab(I) - total == F(9, 2)
assert rider(early, lab(I) - early) == Z and site(I) + lab(I) > Z
assert max(Z, draw(t) - F(3), -site(I)) == F(2)  # cash may set total grant
crossing(lambda price: price, Z)  # nonnegative activation royalty
crossing(lambda price: price - v, v)  # site veto above full increment
def proposer_rent(price):
    return price + telemetry if Z <= price <= v else Z

assert proposer_rent(v) > proposer_rent(v-step) > proposer_rent(v+step)
assert v > v-step and proposer_rent(Z) == telemetry  # site-proposed zero is accepted

shadow_fee = F(1, 4)
crossing(lambda time: cost(time) + shadow_fee - (I-p)*beta*v, F(9, 8))
crossing(lambda time: draw(time) + shadow_fee - cash, I)
crossing(lambda fee: fee - (cost(t) - cost(I)), F(2))
crossing(lambda fee: fee + cost(I) - (I-p)*(v+telemetry), F(13, 2))
assert cash == draw(I) + shadow_fee and site(I) + cost(t) - cost(I) - shadow_fee == F(1, 4)
assert cost(t) - cost(I) - shadow_fee == F(7, 4)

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
crossing(lambda time: draw(time) - F(6), F(3))  # early budget in cadence witness
assert early_margin(t+step, beta) == -F(109, 32)*step
assert continuation(beta, F(4), F(12)) - continuation(beta, Z, F(12)) == beta
for old, cutoff in [(Z, F(1, 3)), (F(4), F(2, 3))]:
    crossing(lambda b: major_margin(b, old, F(8)), cutoff)
assert continuation(beta, F(4), F(8)) - continuation(beta, Z, F(8)) == I
for old in (Z, F(4)):
    assert continuation(beta, old, F(12), F(3)-step) == beta*old < continuation(beta, old, F(12))
    assert continuation(beta, old, F(12), F(3)+step) == continuation(beta, old, F(12))

# Shrink every physical cost/clock; the expressions are exactly linear for fixed p.
for scale in (Z, step, I):
    assert scale*k + (m+w)*(scale*t+p*scale*r) == scale*cost(t)
    assert scale*k + (w+z)*(scale*t+scale*r) == scale*draw(t)
    scaled_cost = scale*k + (m+w)*(scale*t + scale*p*scale*r)
    assert beta*v - ((I-scale*p)*beta*v-scaled_cost) == scale*(p*beta*v+k+(m+w)*(t+scale*p*r))
for old in (Z, F(4)):
    assert continuation(beta, old, F(12), Z, Z, Z, Z) == beta*F(12)
assert beta*F(15, 4)*F(6) > Z  # frictionless minor earns live service before major
assert -step*draw(t) < Z == -Z*draw(t)  # zero available balance and vanishing bill
assert Z*v-cost(t) < Z == Z*v  # zero site share: costly refusal, free tie
quarter = F(1, 4)
crossing(lambda gap: gap + quarter + quarter - I, F(1, 2))
crossing(lambda auth: quarter + quarter + auth + quarter - I, quarter)
assert quarter + quarter + F(3, 8) + quarter == F(9, 8)

def positive(value):
    return max(Z, value)

floor, upper, rig = F(71, 72) - F(1, 2), F(5, 8) - F(1, 16), F(1, 16)
crossing(lambda fee: fee - rig - floor, F(79, 144))
crossing(lambda fee: fee - (upper-quarter*F(1, 18)), F(79, 144))
crossing(lambda face: floor + rig + quarter*face - upper, F(1, 18))
assert upper - floor == F(11, 144)
bill, local = F(1, 8), F(1, 9)
gap = 2 * positive(bill-local)
crossing(lambda pool: pool-gap, F(1, 36))
assert positive(gap - F(1, 36)) == Z and positive(bill-local) == F(1, 72)
first = gap - F(1, 72)
assert max(Z, first, first-F(1, 72)) == F(1, 72)
crossing(lambda line: line - max(Z, first, first-F(1, 72)), F(1, 72))
crossing(lambda debit: debit-F(13, 56), F(13, 56))
assert 2*bill-F(13, 56) == F(1, 56) and bill < F(13, 56)
crossing(lambda debit: debit-F(5, 14), F(5, 14))

def check_scope():
    root = Path(__file__).resolve().parents[3]
    def git(*arguments):
        return subprocess.check_output(["git", *arguments], cwd=root, text=True).splitlines()
    base = "c3c11b47868e3d45391687bfae9c4945ca890fac"
    here = Path(__file__).resolve().parent.relative_to(root)
    owned = {str(here / name) for name in (Path(__file__).name, "UPDATE_TRIGGERED_REACCEPTANCE_SHUTDOWN.md")}
    changed = set(git("diff", "--name-only", base, "--")) | set(git("ls-files", "--others", "--exclude-standard"))
    assert changed == owned and all((root / name).is_file() for name in owned)
    assert not (set(git("ls-tree", "-r", "--name-only", base)) & owned)

if __name__ == "__main__":
    if sys.argv[1:] == ["--scope"]:
        check_scope()
    elif sys.argv[1:]:
        raise SystemExit("Usage: verify_w8c_update_reacceptance.py [--scope]")
    print("[SYNTHETIC NORMALIZED WITNESS] All exact cutoff, deviation and nesting checks passed.")
