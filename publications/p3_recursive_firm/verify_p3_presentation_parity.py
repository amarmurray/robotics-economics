"""R1 restores PJ.R. R2 scopes each plate. R3 credits STOP, AIDE² and Luo and corrects the P3.5 payoff key.
R4 checks ticks, null/observation pairs and proof links. P3B-M1/M2 bind Figure 3 regimes to each caption and paragraph."""
import ast, hashlib, json, re, runpy, subprocess
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "2174595ea204edfba0f19b27c021a4989e1f280b"
PILOT = "b74b88571a13d14ade9f3639cfc76e89ae310749"
CORE = ROOT / "research/recursive_firm"
PAPER, MAPS = HERE / "recursive_firm_working_paper.tex", HERE / "figures/p3_regime_maps.tex"
ESSAY, STYLE = ROOT / "publications/web/p3_recursive_firm_essay.html", ROOT / "publications/templates/robonomics-wp.sty"
FILES = (PAPER, MAPS, ESSAY, STYLE, Path(__file__).resolve())
PACKETS = {"Robin": CORE/"operational_anchor_robin.json", "Waymo": ROOT/"research/evidence/fleet_telemetry_waymo.json",
           "Symbotic": ROOT/"research/portfolio/empirical_target_symbotic.json"}
CLAIMS = {f"P3.{i}" for i in range(1, 7)} | {"A.COST", "A.TAKEOFF", "P3.J"}
TOKEN = r"\\Witness\{([\w.]+)\}\{(-?\d+(?:/\d+)?)\}"
ROW = r"^\\RatioRow\{([^}]+)\}\{(\w+)\}\{([^}]+)\}\{(.+)\}$"
BADGE = "[SYNTHETIC NORMALIZED WITNESS — EXACT RATIONAL REGIME CUTOFFS, NOT AN EMPIRICAL CALIBRATION]"
def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])
def blob(ref, path):
    return git("show", f"{ref}:{path.relative_to(ROOT)}")
def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()
def content(node): return "".join(node.itertext())
def check_market(block, signature):
    text = " ".join(re.sub(TOKEN, r"\2", block).replace("$", "").replace(r"\gamma", "γ").replace("^*", "*").split())
    assert all(term in text for term in ("Bertrand", "two paid studies", "At equality", "three studies"))
    assert "At the low fee, for γ in [49/100, 1/2], split and mixed equilibria return below γ* and both firms skip above it." in text
    assert "Cournot quantity competition reverses the baseline comparison. The fee cut restores pilots." in text
    assert "Binding delivery capacity of 1/20 per seller leaves zero recursive and zero conventional starts at both fees." in text
    assert digest(text) == signature, "Unexpected wording in the checked block, including any contradictory addition"
def verify():
    scope = {str(path.relative_to(ROOT)) for path in FILES}
    assert set(git("diff", "--name-only", BASE).decode().splitlines()) == scope
    assert set(git("ls-files", "--others", "--exclude-standard").decode().splitlines()) <= scope
    signed = {}
    for name in ("p35_dormancy", "a_takeoff", "p36_duopoly", "p3_journal"):
        path = CORE / f"verify_{name}.py"
        assert path.read_bytes() == blob(BASE, path)
        with redirect_stdout(StringIO()):
            signed[name] = runpy.run_path(str(path), run_name="__main__")
    tex, fig, style = (p.read_text() for p in (PAPER, MAPS, STYLE))
    page, original = ET.parse(ESSAY).getroot(), ET.fromstring(blob(PILOT, ESSAY))
    reviewed = re.findall(ROW, blob(PILOT, PAPER).decode(), re.M)
    assert re.findall(ROW, tex, re.M) == reviewed and len(reviewed) == 61
    web_rows = page.findall(".//tr[@data-row]")
    assert len(web_rows) == len(reviewed)
    expected, values = {}, {}
    for (claim, key, label, body), row in zip(reviewed, web_rows):
        assert (claim, key, label) == (row.get("data-id"), row.get("data-row"), row[1].text) and row[0].text == claim
        tokens = re.findall(TOKEN, body)
        assert tokens == [(n.get("data-w"), n.text) for n in row[2]]
        expected.update(tokens)
        values[key] = tuple(F(number) for _, number in tokens)
    for key, number in re.findall(TOKEN, tex + fig) + [(n.get("data-w"), n.text) for n in page.findall(".//*[@data-w]")]:
        assert expected[key] == number == str(F(number)), key
    market, core, takeoff, game = (signed[n] for n in ("p3_journal", "p35_dormancy", "a_takeoff", "p36_duopoly"))
    assert values["high"] == (*market["high"][:2], market["mix"]) and values["low"][:2] == market["low"][:2]
    assert values["restored"] == market["restored"][:2] and values["market"][-1] == market["pm"]
    assert values["freeze"] == market["roots"](market["CH"],market["HI"],freeze=True)[:2]
    assert values["withdraw"] == market["roots"](market["CL"],market["HI"],withdraw=True)[:1]
    assert values["prepaid"][2:] == tuple(core["boundary"](core["h"],core["a"],c) for c in values["prepaid"][:2])
    assert values["access"][:2] == tuple(takeoff["minimum_access"](F(c)) for c in (0,1))
    assert values["reduced"][2:] == game["high_gains"] and values["reducedlow"][:2] == game["low_gains"]
    controls = tex.split(r"\textbf{Isolation controls.}")[1].split(r"\par")[0]
    control_web = next(n for n in page.iter("p") if "Freeze only the successor" in content(n))
    assert {k for k,_ in re.findall(TOKEN,controls)} == {"freeze.0","freeze.1","withdraw.0"} == {n.get("data-w") for n in control_web}
    guides = re.findall(r"\\Claim\{([^}]+)\}.*?\\ClaimGuide\{[^}]+\}\{[^}]+\}\{([^}]+)\}\{([^}]+)\}", tex, re.S)
    assert len(guides) == 9 and {c for c,_,_ in guides} == CLAIMS == {n.text for n in page.findall(".//*[@data-claim]")}
    for claim,target,aid in guides:
        assert re.search(r"\\(?:sub)?section\*\{"+re.escape(aid)+r" [^}]+\}\\label\{"+re.escape(target)+r"\}",tex)
        slug = claim.lower().replace(".", "-")
        assert page.find(f".//a[@href='#proof-{slug}']") is not None and page.find(f".//li[@id='proof-{slug}']") is not None
    assert r"\hyperref[#3]{Proof #4}" in style and r"\ClaimGuide{Differentiated Bertrand, PJ.R}" in tex
    section = tex.split(r"\subsection*{A.J.3 ",1)[1].split(r"\subsection*{A.J.4 ",1)[0]
    inequalities = (r"\pi_{CC}>c_H>\pi_{CP}>c_L>0",r"I_C<c_L",r"I_P^D<k_L<k_H<I_P^M<c_L",r"k_j=c_j-\Delta>0",
                    r"x_H>0>y_H",r"x_L<0",r"y_L<0",r"x_H^{F}=r-c_H+\beta(\pi_P^M-\pi_{CC}+c_H)<0",r"r_{\min}<r<r_{\max}")
    assert all(term in section for term in inequalities) and r"\tag{PJ.R}" in section
    assert digest(tex.split("% BEGIN FROZEN PROOFS\n")[1].split("% END FROZEN PROOFS")[0]) == "009f4b62009f8a40f8e3bbc21741f9c3931380d83901b6ac62c187d0f88864c7"
    caption, = re.findall(r"^\\newcommand\{\\MarketScope\}\{(.+)\}$", fig, re.M)
    assert digest(fig.replace(caption, "")) == "3fb5ab04df207df24eeb187b8563c1dbf8f8a541b58f20909f5384aed0299e47" and r"\newcommand{\FigureBadge}{"+BADGE+"}" in style
    assert r"\usepackage[plate]" in fig and r"\input{\PaperDir figures/p3_regime_maps.tex}" in tex
    figures = page.findall(".//figure")
    assert len(figures) == 3 and len(page.findall(".//svg")) == 3
    for i,(name,figure) in enumerate(zip(("Activation","Evidence","Market"),figures),1):
        plate = fig.split(r"\newcommand{\%sMap}"%name)[1].split(r"\end{tikzpicture}")[0]
        invocation = r"\%sMap{\%sScope}"%(name,name)
        assert invocation in tex and invocation in fig.split(r"\begin{document}")[1]
        assert r"{\FigureBadge};" in plate and rf"\textbf{{Figure {i}.}} #1" in plate and figure[0].text == BADGE
        assert figure[1].tag == "figcaption" and figure[2].find("svg") is not None
        if i < 3:
            assert ET.tostring(figure[2].find("svg")) == ET.tostring(original.findall(".//svg")[i-1])
    paragraph, = re.findall(r"\\MarketMap\{\\MarketScope\}\\end\{center\}\s*\\par\\textbf\{Isolation controls\.\}[^\n]*\s*\\par (.*?)\s*\\BoundaryLedger\{P3\.J\}", tex, re.S)
    web_caption, = page.findall(".//section[@id='entry']/figure/figcaption")
    web_paragraph, = page.findall(".//section[@id='entry']/p[@id='market-boundary']")
    for block, signature in ((caption, "246884709c8f4f0f98af31a9fcdeade801040ca47aecb48d9b5e4d70d9af61fc"),
                             (paragraph, "f5c971e0617e774d573a2cdbb744a4c6822a6c596475a229ea48d2a9d35d0418"),
                             (content(web_caption), "d41b8a787725aff8ddef04068fedf9f49d866d0b7f2555f205f37af3c5121d05"),
                             (content(web_paragraph), "0c156685a8adde3aedf26f334ac86b16e86dbd110ea521d862ecd193c0811cc5")):
        check_market(block, signature)
        TestCase().assertRaises(AssertionError, check_market, block + " Under binding capacity both studies persist.", signature)
    links = [a.get("href") for a in page.iter("a")]
    ids = [n.get("id") for n in page.iter() if n.get("id")]
    assert len(ids) == len(set(ids)) and all(h[1:] in ids for h in links if h.startswith("#"))
    for href in (h for h in links if not h.startswith(("#","https://"))):
        filename, _, fragment = href.partition("#")
        target = ESSAY.parent / filename
        assert target.is_file()
        if fragment:
            assert fragment in {re.sub(r"[^\w -]","",s.lstrip("# ").lower()).replace(" ","-") for s in target.read_text().splitlines() if s.startswith("#")}
    nodes = re.findall(r"\\node\b[^\n]*? at .*? \{(.*)\};", fig)
    assert not re.search(r"\d/\d|\d\.\d", re.sub(TOKEN,"","\n".join(nodes)))
    for node in [page]+page.findall(".//svg"):
        plain = "".join(s or "" for n in node.iter() for s in (n.text if not n.get("data-w") else "", n.tail))
        assert not re.search(r"\d/\d" if node is page else r"\d/\d|\d\.\d", plain)
    counts = {"Robin":"22","Waymo":"14","Symbotic":"16","unknown Waymo posting date":"1"}
    assert dict(re.findall(r"\\NullCount\{([^}]+)\}\{(\d+)\}",tex)) == counts == {n.get("data-count"):n.text for n in page.findall(".//*[@data-count]")}
    ledger = re.findall(r"\\BoundaryLedger\{([^}]+)\}\{([^}]+)\}\{(\w+)\}\{(\w+)\}",tex)
    assert len(ledger)==9 and {entry[0] for entry in ledger}==CLAIMS
    for case,path in PACKETS.items():
        packet = json.loads(path.read_bytes())
        fields = packet["unidentified_parameters"]
        assert len(fields)==int(counts[case]) and all(f["value"] is None for f in fields.values())
        if case == "Waymo":
            assert sum(s["publication_date"] is None for s in packet["sources"]) == 1
        inventory = tex.split(f"% INVENTORY {case}\n")[1].split("% END INVENTORY")[0]
        pairs = [(k,v.get("needed_observation") or v["identifying_observation_needed"]) for k,v in fields.items()]
        assert re.findall(r"^\\NullField\{([^}]+)\} & (.+?)\\\\\[\d+pt\]$",inventory,re.M) == pairs
        assert [(n[0][0].text,n[1].text) for n in page.findall(f".//table[@data-case='{case}']/tbody/tr")] == pairs
        for claim,observed,source,key in (e for e in ledger if e[2]==case):
            item = page.find(f".//aside[@data-ledger='{claim}']")
            assert key in fields and item.find("code").text==key and observed in content(item)
    boundary = "None of the three institutional records supplies a causal field estimate."
    assert boundary in tex and boundary in content(page) and "[PUBLIC INSTITUTIONAL BOUNDARY — 52 EXPLICIT NULLS]" in content(page)
    assert all(tag in tex[:tex.index(r"\subsection*{What it does not claim}")] and tag in content(page) for tag in ("STOP","AIDE","Luo"))
    assert r"best signed initiation payoff is \Witness{dormant.2}{-1/4}" in tex and r"\PublicBoundary" in tex and r"\Synthetic" in tex
    assert all(not page.findall(".//"+tag) for tag in ("script","iframe","link"))
    assert len((code := FILES[-1].read_text()).splitlines())<150 and not any(isinstance(n,ast.Constant) and type(n.value) in (float,complex) for n in ast.walk(ast.parse(code)))
    print("PASS: PJ.R, nine proof targets, 61 exact witness rows, controls, three scoped plates, 52 field/observation pairs, date, frozen scripts and scope.")
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
