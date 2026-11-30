"""Run with python3 publications/p3_recursive_firm/verify_p3_presentation_parity.py."""
import ast
import hashlib
import json
import re
import runpy
import subprocess
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "2174595ea204edfba0f19b27c021a4989e1f280b"
CORE = ROOT / "research/recursive_firm"
PINS = {
    "p35_dormancy": "1aac8471752a0d8ce231eadd5ac4bcb0edd3ed4b3c5fc1198f47fdad6ac5f2ff",
    "a_takeoff": "0b802a0ac76a4fe1346f855d63b91e52d69a85e55ddea489efb6a4b3f9abb6dd",
    "p36_duopoly": "f0b0d573cad97c9b1ab65a4b7954a948189d4799d31e4cb692bc357b892fe428",
    "p3_journal": "4dd850793ca2fe5ad8a9b723eb6149db8fb41f09cc3a6675aa77d94c27c027c6",
}
PACKETS = {"Robin": CORE / "operational_anchor_robin.json",
           "Waymo": ROOT / "research/evidence/fleet_telemetry_waymo.json",
           "Symbotic": ROOT / "research/portfolio/empirical_target_symbotic.json"}
CLAIMS = {f"P3.{i}" for i in range(1, 7)} | {"A.COST", "A.TAKEOFF", "P3.J"}
TOKEN = r"\\Witness\{([\w.]+)\}\{(-?\d+(?:/\d+)?)\}"
# Independent transcription of the frozen, labeled payoff/threshold register.
REFERENCE = """availability:3/4 1/4 1 1/2|quality:2/3 1/2 -1/2 1/2|receiver:1 0|stages:2 17/12 43/80 -73/576|joint:1/2 1/2 0 1/2 1/5|filter:3/8 7/11 1/8 -1/3
gate:1/3 -1 1|ownership:1/2 8/15 9/2|title:-13/16 19/8 2 27/8|protocol:81/100 243/20 1/2 1215/119|prepaid:7 12 133/648 76/81|surplus:382/119 -213/119 103/20 3/20
hybrid:1/10 1/5 1/20 13/30|trigger:1/8 1/4 9/2|billing:-1/3 4/9 1/5 -2/5|expiry:-1/45 1/4 1/8|invoice:0 -1 0|dormant:45/64 3/4 -1/4
fresh:3/4 1/2 1/4 1/4|escapes:1/4 3/16 -1/16 1/2|first:-1/2 3/2 0 1/4|clocks:1 1/8 9/16 1/16|inherited:-1/4 1/4 1/8|probes:3 1 4 3/2
ordinal:3/5 3/4 3/8|delay:2/3 1/2 1/15 -1/10|finance:2 4 7/3 10000/6561 3122/6561|solvency:16244/6561 18|renewal:729/1100 5/11 420200/44149|tail:1/4 1/8 1/2
rare:1/1024 4/1025|cost:3/4 5/4 17/4 35/4|stopping:2 17/12 43/80 -73/576 3|timing:8/9 191/288 -11/12 4/27 7/27 1/5|prefix:-1 17/12 1/9 1/16|equivalent:65/64 585/128 -73/576
access:2/7 2/5 1/3 1/7 1/6|floor:1/4 -1/9 0|reduced:5 4 1/16 -5/4|reducedlow:-35/32 -23/32 1/21 2/21 40/441|oldgame:-5/4 -1/4 9/8 31/8 3/4|terminal:-3/8 5/8 15/8 23/8
responses:-43/32 -5/4 17/16 43/45|capture:61/16 1/16 7/64 2|demand:11/10 13/10 1/5 3/4 11/100|fees:7/50 13/100 119/5000 581/5000 531/5000|rents:4/27 361/1875 256/1875 121/675 1936/16875|entry:3/25 1792/16875 1/135000
high:581/360000 -197/2250 581/32101|low:-7309/90000 -7421/90000 0|counts:2 2 2 2|freeze:-89/72000 -197/2250|withdraw:4181/360000|market:49/100 1/2 72504539/614426619
restored:1377586241/135893960000 -64353247/849337250|interior:17/80 1/80 -340766716/10703799795|prices:41/40 3/2 -41/500 291/500 68/25|cournot:-1243/15000 -1259/15000 109/40000 -167/2500 109/2781|quantities:4/25 1156/5625 841/5625 121/625 81/625|quantitygains:608/5625 592/5625 544/5625
cap:1/20 13/200 0"""
EXPECTED = {key: values.split() for key, values in (line.split(":") for line in REFERENCE.replace("|", "\n").splitlines())}

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def digest(data):
    return hashlib.sha256(data).hexdigest()

def values(key):
    return tuple(map(F, EXPECTED[key]))

def check_numbers(tokens):
    for name, number in tokens:
        key, index = name.split(".")
        assert number == EXPECTED[key][int(index)] == str(F(number)), (name, number)

def verify():
    assert __debug__, "Run without optimization"
    scope = {'publications/templates/robonomics-wp.sty',
             'publications/p3_recursive_firm/recursive_firm_working_paper.tex',
             'publications/p3_recursive_firm/figures/p3_regime_maps.tex',
             'publications/web/p3_recursive_firm_essay.html',
             'publications/p3_recursive_firm/verify_p3_presentation_parity.py'}
    changed = git("diff", "--name-only", BASE, "--").decode().splitlines()
    extra = git("ls-files", "--others", "--exclude-standard").decode().splitlines()
    assert (set(changed) | set(extra)) <= scope, "diff outside presentation scope"
    signed = {}
    for name, pin in PINS.items():
        path = CORE / f"verify_{name}.py"
        assert digest(path.read_bytes()) == pin == digest(git("show", f"{BASE}:{path.relative_to(ROOT)}"))
        with redirect_stdout(StringIO()):
            signed[name] = runpy.run_path(str(path), run_name="__main__")
    source = signed["p3_journal"]
    for key, actual in (("high", (*source["high"][:2], source["mix"])), ("restored", source["restored"][:2]),
                        ("freeze", source["roots"](source["CH"], source["HI"], freeze=True)[:2]),
                        ("withdraw", source["roots"](source["CL"], source["HI"], withdraw=True)[:1])):
        assert values(key) == actual, key
    assert values("low")[:2] == source["low"][:2] and values("market")[-1] == source["pm"]
    core, stages, game = (signed[name] for name in ("p35_dormancy", "a_takeoff", "p36_duopoly"))
    assert values("prepaid")[2:] == tuple(core["boundary"](core["h"], core["a"], c) for c in values("prepaid")[:2])
    assert values("access")[:2] == tuple(stages["minimum_access"](F(c)) for c in (0, 1))
    assert values("reduced")[2:] == game["high_gains"] and values("reducedlow")[:2] == game["low_gains"]
    tex = (HERE / "recursive_firm_working_paper.tex").read_text()
    fig = (HERE / "figures/p3_regime_maps.tex").read_text()
    page = ET.parse(ROOT / "publications/web/p3_recursive_firm_essay.html").getroot()
    visible = " ".join(page.itertext())
    assert set(re.findall(r"\\Claim\{([^}]+)\}", tex)) == CLAIMS == {n.text for n in page.findall(".//*[@data-claim]")}
    tex_rows = re.findall(r"^\\RatioRow\{([^}]+)\}\{(\w+)\}\{([^}]+)\}\{(.+)\}$", tex, re.M)
    web_rows = [(n.get("data-id"), n.get("data-row"), n[1].text, n[2]) for n in page.findall(".//tr[@data-row]")]
    assert len(tex_rows) == len(web_rows) == len(EXPECTED)
    labels = []
    for (claim, key, label, body), (wc, wk, wl, cell) in zip(tex_rows, web_rows):
        assert (claim, key, label) == (wc, wk, wl) and claim in CLAIMS
        tokens = [(f"{key}.{i}", v) for i, v in enumerate(EXPECTED[key])]
        assert re.findall(TOKEN, body) == tokens == [(n.get("data-w"), n.text) for n in cell]
        labels.append((claim, key, label))
    assert digest(json.dumps(labels, ensure_ascii=False).encode()) == "9ccabdcf9b8c521ad944d7847f520d2e1e039d117ea70cb3750a57c703f5cb6e"
    check_numbers(re.findall(TOKEN, tex + fig))
    check_numbers([(n.get("data-w"), n.text) for n in page.findall(".//*[@data-w]")])
    control_text = tex.split(r"\textbf{Isolation controls.}")[1].split(r"\par")[0]
    control_web = next(p for p in page.findall(".//p") if "Freeze only the successor" in "".join(p.itertext()))
    needed = {"freeze.0", "freeze.1", "withdraw.0"}
    assert {k for k, _ in re.findall(TOKEN, control_text)} == needed == {n.get("data-w") for n in control_web}
    assert not re.search(r"\d/\d", "".join(s or "" for n in page.iter() for s in (n.text if not n.get("data-w") else "", n.tail)))
    # Ratios in diagrams must be labeled exact witnesses, including their signs.
    diagrams = page.findall(".//svg")
    assert len(diagrams) == 3
    for svg in diagrams:
        plain = "".join(s or "" for n in svg.iter() for s in (n.text if not n.get("data-w") else "", n.tail))
        assert not re.search(r"\d/\d|\d\.\d", plain)
    nodes = re.findall(r"\\node\b[^\n]*? at .*? \{(.*)\};", fig)
    assert not re.search(r"\d/\d|\d\.\d", re.sub(TOKEN, "", "\n".join(nodes)))
    for svg, origin, width, domain, cuts in ((diagrams[0], 24, 648, F(1), values("prepaid")[2:]),
                                             (diagrams[1], 24, 640, F(1, 2), values("joint")[-1:])):
        active = svg.findall("rect[@class='active']")
        assert [(F(n.get("x")) - origin) * domain / width for n in active] == list(cuts)
    assert digest(fig.encode()) == "48efd5203c018a05cab7b2eaac5a4dbe4422709c6a721fb4a65d702b987737da"  # pins plotted TikZ coordinates as well as labels
    assert digest(tex.split("% BEGIN FROZEN PROOFS\n")[1].split("% END FROZEN PROOFS")[0].encode()) == "26e6531041578e0f8be105925ec3e558fcc713165e7dc4182d10e062c0d17d15"
    expected_counts = {"Robin": "22", "Waymo": "14", "Symbotic": "16", "unknown Waymo posting date": "1"}
    assert dict(re.findall(r"\\NullCount\{([^}]+)\}\{(\d+)\}", tex)) == expected_counts
    assert {n.get("data-count"): n.text for n in page.findall(".//*[@data-count]")} == expected_counts
    for case, path in PACKETS.items():
        packet = json.loads(path.read_bytes())
        if case == "Waymo":
            assert sum(s["publication_date"] is None for s in packet["sources"]) == 1
        fields = packet["unidentified_parameters"]
        assert len(fields) == int(expected_counts[case]) and all(f["value"] is None for f in fields.values())
        inventory = tex.split(f"% INVENTORY {case}\n")[1].split("% END INVENTORY")[0]
        web_fields = [n.text for n in page.findall(f".//table[@data-case='{case}']//code")]
        assert sorted(fields) == sorted(re.findall(r"\\NullField\{([^}]+)\}", inventory)) == sorted(web_fields)
    ledgers = re.findall(r"\\BoundaryLedger\{([^}]+)\}\{([^}]+)\}\{(\w+)\}\{(\w+)\}", tex)
    assert set(x[0] for x in ledgers) == CLAIMS and len(ledgers) == len(CLAIMS)
    for claim, observed, case, field in ledgers:
        item = page.find(f".//aside[@data-ledger='{claim}']")
        assert observed in "".join(item.itertext()) and item.find("code").text == field
        assert field in json.loads(PACKETS[case].read_bytes())["unidentified_parameters"]
    boundary = "None of the three institutional records supplies a causal field estimate."
    assert boundary in tex and boundary in visible and "[PUBLIC INSTITUTIONAL BOUNDARY — 52 EXPLICIT NULLS]" in visible
    assert r"\PublicBoundary" in tex and r"\Synthetic" in tex and "[SYNTHETIC NORMALIZED WITNESS]" in visible
    assert all(not page.findall(".//" + tag) for tag in ("script", "iframe", "link"))
    code = Path(__file__).read_text()
    assert len(code.splitlines()) < 150 and not any(isinstance(n, ast.Constant) and type(n.value) in (float, complex) for n in ast.walk(ast.parse(code)))
    print("PASS: nine claims, signed exact witness registers, three maps, both controls, 52 nulls plus date, four frozen verifiers and five-path scope.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    verify()
