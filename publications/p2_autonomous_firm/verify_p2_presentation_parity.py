"""Verify the two presentation tracks against the frozen v1.0 sources and exact witnesses."""
import ast, hashlib, json, re
from fractions import Fraction as F
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = HERE / "autonomous_firm_working_paper.tex"
MAPS = HERE / "figures/p2_regime_maps.tex"
ESSAY = ROOT / "publications/web/p2_autonomous_firm_essay.html"
SIGNED = ROOT / "papers/autonomous_firm"
PACKET = ROOT / "research/evidence/installed_base_intuitive_surgical.json"
STYLE = ROOT / "publications/templates/robonomics-wp.sty"
# SHA-256 at main 147eed06e0816bb7cb18d939cc183b059e411079; independent of other publications.
PINS = {
    SIGNED / "The_Production_of_Capability.md": "fd1252c1ffd5df92e120b4c2a3aa98759a776618f688f5911f217c6510660a92",
    SIGNED / "verify_paper2_core.py": "89c056a27e2362ab449de3c5279adb1a21e03f59d8b19508d7ec7b52b3e7bd68",
    SIGNED / "verify_p2_journal.py": "43fd11b448b2c7ce599ca431ed9493538cb9c0e78affa3b8cfab1cac30f3c156",
    PACKET: "4495510e8541ebc87e435a7882ccefc1bd8cc5308fa9e09ed001d86407c9a486",
    STYLE: "df2147daf04f97b66e585eeb845389bf2b7a5cdecb5464bd3721014000f7fd0b",
}
BADGE = "[SYNTHETIC NORMALIZED WITNESS — EXACT RATIONAL REGIME CUTOFFS, NOT AN EMPIRICAL CALIBRATION]"
NULL_BADGE = "[PUBLIC INSTITUTIONAL BOUNDARY — 16 EXPLICIT PARAMETER NULLS]"
SCOPES = {
    "resale": ("binding contractual data/access rights", "commitment against coasean post-sale re-bundling or rival secondary-market supply"),
    "screen": ("firm-makes-final-offer", "without ex-post renegotiation", "customer-makes-offer or ex-post renegotiation alters screening rent extraction"),
}
RIVAL = "post-investment access pricing against an independently licensed rival is outside scope"
# Signatures bind the approved predictions and their qualifiers to individual reader-visible locations.
SIGNATURES = {
    "resale": ("9f0c450d37be6e437467be23395a12099177a99de1986fe300240fc6be1d89a2", "1f0079fa04bfd3f1a0f78b04a2c06a57a5e095d3e8b2b1e70f41b1d73c35ee09", "249880a1bfb86269835b6b20b3268e1bd6af210107c2f49b07181bfcad19d6a9", "3f28b95495b398633e6aa83eabe20bb06911f603eb70c79c21fd63d96cbec4e4"),
    "screen": ("ad9ac5d575e17d7db1a8c5ac12e944b6d44beafb862a207b255e7b9791150378", "e71fde03dccd7383c04c00d4e80e37f3c03dd352f6b0ecf65a93fa3cb25f8d84", "cf6519215197f2a4319f42500b9764e1955ea39e1cb587e478621b162b9cdfb1", "a01d23a269e4d94b20db1eff2b71ecab4c3ce74aa8de0fc8716816f704eeea13"),
}
PLATE_PINS = {
    "core": ("e104a000ae97b5d811efb16f51d2f012cb9b15707e8569a3708d2e359e71d7ae", "494c700d7c4b70ac2cb009e1b48aa911ababd586f66a8b7a9cf15a3e437dcf23"),
    "resale": ("754a90d4a91f40f55846ed6bddb1d141e39731b38a797ab4e4c8662866a779b7", "a2296505b408174f32fa635114c40306f01371f7ce2ddc840024f61714e3548f"),
    "screen": ("f7100b53c9e0f966a9555c84ba0747663e18eaf13e28ce6f367f078f5627c746", "47aea75036ad656f7e7a286acbb0bf975f9edf3b1cdc1a6c9da6946c2c7ef7ff"),
}
CLAIMS = {f"P2.{i}" for i in (1, 2, 3, 4, 5, "J1", "J2")}

def norm(text):
    return " ".join(text.split())

def visible(node):
    return norm("".join(node.itertext()))

def one(pattern, text):
    matches = re.findall(pattern, text, re.S)
    assert len(matches) == 1, pattern
    return matches[0]

def checksum(text):
    return hashlib.sha256(norm(text).encode()).hexdigest()

def checked_scope(block, kind, signature):
    text = norm(block).lower()
    assert all(term in text for term in (*SCOPES[kind], RIVAL)), kind
    assert checksum(text) == signature, (kind, "scoped prediction changed")

def exact_labels():
    low, high = F(1, 4), F(3, 4)
    fleet = []
    for trace, later in ((low, low), (high, high)):
        specialized = trace / 2
        chance = (1-specialized)*low + specialized*later
        fleet.extend((specialized, 1-chance/2, 2*chance))
    cost, slope = F(1, 8), F(1, 6)
    price = max((slope+cost)/(slope+1), F(0))
    def gap(access):
        return min(F(2), F(access))/4 - F(1, 8)
    resale = (gap(0), gap(1), gap(price), price, price+1-cost, 1-cost, 1-price, F(1, 2))
    prior, gain, cheap, dear = F(3, 4), 3, 1, 2
    cutoff = dear + prior*(dear-cheap)/(1-prior)
    screen = (prior, cheap, dear, gain, cutoff, prior*(gain-cheap), gain-dear, (1-prior)*(gain-dear))
    return dict(core=fleet, resale=resale, screen=screen)

def verify():
    assert {p for p in HERE.rglob("*") if p.is_file() or p.is_symlink()} == {PAPER, MAPS, Path(__file__).resolve()}
    for path, expected in PINS.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    tex, maps = PAPER.read_text(), MAPS.read_text()
    page = ET.parse(ESSAY).getroot()
    assert r"\usepackage{../templates/robonomics-wp}" in tex and "figures/p2_regime_maps" in tex
    assert all(page.find(".//"+tag) is None for tag in ("script", "iframe", "link"))
    assert not re.search(r"@import|url\(\s*['\"]?(?:https?:)?//", ESSAY.read_text(), re.I)
    assert set(re.findall(r"\\Claim\{(P2\.\w+)\}", tex)) == CLAIMS == {e.get("data-claim") for e in page.iter() if e.get("data-claim")}
    guides = re.findall(r"\\ClaimGuide\{[^{}]*\}\{[^{}]*\}\{([^}]+)\}\{[^}]+\}", tex)
    assert guides == ["pr:"+c.split(".")[1].lower() for c in re.findall(r"\\Claim\{(P2\.\w+)\}", tex)]
    proofs = re.findall(r"\\subsection\*\{A\.(\w+)\\enspace [^}]+\}\\label\{([^}]+)\}", tex)
    assert proofs == [(target[3:].upper(), target) for target in guides] and len(proofs) == 7
    ids = [e.get("id") for e in page.iter() if e.get("id")]
    assert len(ids) == len(set(ids)) and all(a.get("href")[1:] in ids for a in page.iter("a") if a.get("href", "").startswith("#"))
    proof_ids = {"proof-"+c.lower().replace(".", "-") for c in CLAIMS}
    assert proof_ids <= set(ids) and {"#"+i for i in proof_ids} <= {a.get("href") for a in page.iter("a")}
    fields = json.loads(PACKET.read_bytes())["unidentified_parameters"]
    assert len(fields) == 16 and all(d["value"] is None for d in fields.values())
    pairs = [(key, d["needed_observation"]) for key, d in fields.items()]
    assert re.findall(r"\\NullField\{([^}]+)\}\s*&\s*\\texttt\{null\}\s*&\s*([^\n]*?)\s*\\\\", tex) == pairs
    rows = page.findall(".//tr[@data-null]")
    assert [r.get("data-null") for r in rows] == list(fields)
    for (key, observation), row in zip(pairs, rows):
        assert row.find(".//code").text == key and visible(row[1]) == "null" and visible(row[2]) == observation
    assert NULL_BADGE in norm(tex.replace("---", "—")) and NULL_BADGE in visible(page)
    figures = re.findall(r"\\begin\{figure\}(.*?)\\end\{figure\}", tex, re.S)
    assert len(figures) == len(page.findall(".//figure")) == len(page.findall(".//svg")) == 3
    labels = exact_labels()
    for kind, macro in zip(labels, ("Core", "Resale", "Screen")):
        command = r"\Ptwo"+macro+"Plate"
        plate = one(re.escape(r"\newcommand{"+command+r"}")+r"(.*?)\\end\{tikzpicture\}", maps)
        printed, = [f for f in figures if r"\label{fig:"+kind+"}" in f]
        assert r"{\FigureBadge};" in plate and printed.count(command) == maps.split(r"\begin{document}")[-1].count(command) == 1
        figure, = page.findall(f".//figure[@id='{kind}']")
        svg, = figure.findall(".//svg")
        ticks = [visible(n) for n in svg.iter("text")]
        assert BADGE in norm(" ".join(ticks))
        nodes = " ".join(re.findall(r"\\node\[[^\]]*\] at \([^)]*\) \{(.*?)\};", plate, re.S))
        assert r"\usepackage[plate]" in maps and r"\begin{document}" in maps
        for layer in (nodes, " ".join(ticks)):
            numbers = set(re.findall(r"(?<![\d/])[-+]?\d+(?:/\d+)?(?![\d/])", layer.replace("−", "-")))
            assert set(labels[kind]) <= {F(n) for n in numbers}, (kind, "missing exact tick")
        for drawing, pin in zip((plate, ET.tostring(svg, encoding="unicode")), PLATE_PINS[kind], strict=True):
            assert checksum(drawing) == pin, (kind, "plate order, labels or geometry changed")
        if kind in SCOPES:
            assert all(t in norm(nodes).lower() for t in (*SCOPES[kind], RIVAL))
            caption = one(r"\\caption\{(.*?)\}\s*\\label", printed)
            companion = one(re.escape(printed+r"\end{figure}")+r"\s*% companion:"+kind+r"\s*\n(.*?)\n% end:"+kind+r"\s*\\clearpage", tex)
            adjacent, = [b for p in page.iter() for a,b in zip(p, p[1:]) if a is figure]
            assert adjacent.tag == "p" and len(adjacent) == 0 and adjacent.attrib == {"id": "companion-"+kind, "class": "companion"}
            blocks = (caption, companion, visible(figure.find("figcaption")), visible(adjacent))
            for block, signature in zip(blocks, SIGNATURES[kind], strict=True):
                checked_scope(block, kind, signature)
                for term in (*SCOPES[kind], RIVAL):
                    TestCase().assertRaises(AssertionError, checked_scope, norm(block).lower().replace(term, ""), kind, signature)
                addition = " Hold-up is unconditional under customer-makes-offer or unrestricted renegotiation."
                TestCase().assertRaises(AssertionError, checked_scope, block+addition, kind, signature)
    theory = one(r"\\section\{From one accepted job to the next design\}(.*?)\\section\{Intuitive Surgical evidence inventory\}", tex)
    assert checksum(theory) == "cf1c863733244db3e2a467208ce670168b38fce806a4341e6bceb650ad67d04e", "Working-paper claims or proofs changed"
    sections = " | ".join(visible(section) for section in page.iter("section"))
    assert checksum(sections) == "ee0f894636a0277ae78c32ee92f8632d6f75ef889092013612a83477df5a92aa", "Essay section claims or witnesses changed"
    code = Path(__file__).read_text()
    assert len(code.splitlines()) < 150 and not any(isinstance(n, ast.Constant) and type(n.value) in (float, complex) for n in ast.walk(ast.parse(code)))
    print("PASS: seven propositions, three exact synthetic plates, journal scope mutations, sixteen null pairs and five frozen inputs.")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify()
