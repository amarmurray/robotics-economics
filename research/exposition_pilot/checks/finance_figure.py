"""Reproduce one specified comparison and its figure. No search or solver.

Run python3 checks/finance_figure.py from research/exposition_pilot/.
Use --check for a read-only comparison to the stored SVG.
"""
from fractions import Fraction as Q
from html import escape
from pathlib import Path
from sys import argv

p1, p0, R, W, C = Q(3, 4), Q(1, 4), Q(4), Q(1, 4), Q(0)
I, delta, saving = Q(5, 4), Q(3, 2), Q(1, 10)
gap = p1 - p0
K = W + C


def contract_limits(bill, effort):
    """Direct repayment calculation from the two fixed efforts."""
    assert 0 <= W < bill and 0 < effort < gap * R
    n0 = p0 * R - bill
    n1 = p1 * R - bill - effort
    assert n0 < 0 < n1
    theta_min = -n0 / (n1 - n0)
    high = p1 * (R - effort / gap)
    low = p0 * R
    maximum = max(high, theta_min * high + (1 - theta_min) * low)
    return n1, theta_min, bill - maximum, bill - high


setup = contract_limits(I - saving, delta)
effort = contract_limits(I, delta - saving)
assert setup == (Q(7, 20), Q(3, 10), Q(9, 40), Q(2, 5))
assert effort == (Q(7, 20), Q(5, 12), Q(7, 24), Q(7, 20))
assert (K - setup[3], K - effort[3]) == (Q(-3, 20), Q(-1, 10))
assert (K - setup[2], K - effort[2]) == (Q(1, 40), Q(-1, 24))
assert setup[3] - effort[3] == p0 * saving / gap
t, k, alpha = I - p0 * R, gap * R - delta, p0 / gap
omega = alpha * delta
assert omega - k > (1 + alpha) * saving
assert setup[2] - effort[2] == alpha * saving * (gap * R * t - delta * (k + saving)) / (k * (k + saving))
assert setup[2] - effort[2] == Q(-1, 15)

# Implement a strict allocation below the largest weakly feasible share.
theta, bonus = Q(1, 3), Q(46, 15)
advance = I - saving - W
assert W + advance == I - saving and advance == Q(9, 10)
assert 0 <= bonus <= R
assert gap * bonus - delta == Q(1, 30) and 0 < delta
assert C + theta * p1 * (R - bonus) + (1 - theta) * p0 * R == advance
assert theta * (p1 * bonus - delta) - K == Q(1, 60)
assert (K - (I - saving - p0 * R)) / (omega - k) == Q(2, 5)

# Only drawing coordinates are rounded. All comparisons use exact fractions.
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="565" viewBox="0 0 1100 565" role="img" aria-labelledby="title desc">
<title id="title">A setup saving can finance a lottery when an equal effort saving cannot</title>
<desc id="desc">Synthetic thresholds in money units. The setup saving permits a project at 9/40 and high effort in every draw at 2/5. The effort saving permits a project at 7/24 and high effort in every draw at 7/20. At 1/4, only the setup saving funds a project. Thresholds allow weak implementation.</desc>
<defs><pattern id="mix" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
<rect width="12" height="12" fill="#F7DEAF"/><rect width="3" height="12" fill="#B77722"/></pattern></defs>
<rect width="1100" height="565" fill="#FFFFFF"/>
<g font-family="Liberation Sans, Arial, sans-serif" fill="#172D37">''']


def label(x, y, value, size=24, align="start", bold=False, color="#172D37"):
    weight = 700 if bold else 400
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')


def xcoord(amount):
    return round(float(240 + (amount - Q(3, 20)) * 2700), 3)


def rect(x, y, w, h, color):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')


def mark(x, y, y2, color="#546872", dotted=False):
    dash = ' stroke-dasharray="7,6"' if dotted else ''
    svg.append(f'<path d="M{x} {y} V{y2}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')


gray, amber, teal = "#DEE4E6", "url(#mix)", "#166555"
label(32, 45, "Which saving lets the operator start?", 35, bold=True)
label(32, 84, "Each raises the return under high effort by 1/10 in this model.", 26)
for x, color, title in [(32, gray, "No project"), (290, amber, "Lottery only"), (605, teal, "High effort in every draw feasible")]:
    rect(x, 111, 40, 25, color)
    label(x + 53, 132, title, 24)

left, right = xcoord(Q(3, 20)), xcoord(Q(9, 20))
for y, name, (_, _, start, high) in [(232, "Setup saving", setup), (339, "Effort saving", effort)]:
    lo, hi = xcoord(start), xcoord(high)
    label(32, y + 29, name, 26, bold=True)
    for a, b, color in [(left, lo, gray), (lo, hi, amber), (hi, right, teal)]:
        rect(a, y, b-a, 40, color)
    for point, amount in [(lo, start), (hi, high)]:
        mark(point, y - 7, y + 47, "#172D37")
        label(point, y - 14, str(amount), 25, "middle", True)

marker = xcoord(K)
mark(marker, 181, 399, "#7F2341", True)
label(marker, 173, "Available funds = 1/4", 25, "middle", True, "#7F2341")
rect(left, 402, right-left, 2, "#52636A")
for tick in range(3, 10):
    x = xcoord(Q(tick, 20))
    mark(x, 403, 412)
    label(x, 441, f"{tick/20:.2f}", 23, "middle")
label((left + right)/2, 482, "Cash plus assignable collateral, in model money units", 25, "middle", True)
label(32, 525, "Exact model illustration. Each threshold admits the option to its right at a tie.", 23)
label(32, 553, "The contract draw follows irrevocable setup and precedes hidden effort.", 23)
svg.append('</g></svg>\n')
output = Path(__file__).resolve().parents[1] / "figures" / "finance.svg"
content = "\n".join(svg)
if argv[1:] == ["--check"]:
    if output.read_text(encoding="utf-8") != content:
        raise SystemExit("The stored figure differs from the checked arithmetic.")
elif not argv[1:]:
    output.write_text(content, encoding="utf-8")
else:
    raise SystemExit("Use --check or no arguments.")
print("Setup and effort cutoffs agree with the expected fractions. The strict allocation balances.")
