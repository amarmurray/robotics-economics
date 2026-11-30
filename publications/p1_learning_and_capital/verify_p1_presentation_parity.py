"""Recheck the frozen Paper 1 record and the displayed cuts in both publication tracks."""
import ast, hashlib, json, re, runpy
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from unittest import TestCase
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = HERE / "learning_and_capital_working_paper.tex"
PLATES = HERE / "figures/p1_regime_maps.tex"
ESSAY = ROOT / "publications/web/p1_learning_and_capital_essay.html"
CORE = "papers/learning_and_capital/"
STYLE = "publications/templates/robonomics-wp.sty"
PACKETS = ("research/portfolio/empirical_target_symbotic.json", "research/evidence/greenbox_exol_jv.json",
           "research/evidence/tender_west_bengal_surgical_robot.json")
# Blob contents from 147eed06e0816bb7cb18d939cc183b059e411079, independent of the current Git ref.
FROZEN = {
    CORE+"README.md": "df6aeff782b451bd8b13a1eb5bbce056c82e6a3e187f61bb5a6404ef3f63f189",
    CORE+"PROOFS.md": "627aa38b1c17c9ff12cd04b75c720bf79c7df578372b151c7eddd2912d8b485e",
    CORE+"verify_paper1_core.py": "9434a4d7df795edc22dd99dd8f7884c136caafb158bc82603297a5be1e801779",
    CORE+"verify_p1_journal.py": "df49c292369e5891c8f77df830f526760b7008a50ad8c5ea5684e4e24d3bb3a6",
    STYLE: "df2147daf04f97b66e585eeb845389bf2b7a5cdecb5464bd3721014000f7fd0b",
    PACKETS[0]: "83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958",
    PACKETS[1]: "d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e",
    PACKETS[2]: "95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70",
}
BADGE = "[SYNTHETIC NORMALIZED WITNESS — EXACT RATIONAL REGIME CUTOFFS, NOT AN EMPIRICAL CALIBRATION]"
BOUNDARY = "[PUBLIC INSTITUTIONAL BOUNDARY — 41 EXPLICIT PARAMETER NULLS]"
DIGESTS = {  # Reviewed proof bodies, graphic contents and figure-local scope statements.
    "paper-proofs": "2061d926a3892c852aebdf6b916c07c26556d4a857ede9340b7e95ea412d2f81",
    "web-proofs": "33b93d28aa5981e9348de10b3a1c3ba6e0d2723adc9d31ecac667b2bc5a6f113",
    "cuts-tikz": "08ee44169f5688f8d60d50b94a678fcc5a7f8a41f26bf13fed43559cf5d65799",
    "cuts-svg": "053f10bc38995a9c29866e6b52b1e21d4152511117f8e8b2bbc9d8732b19610e",
    "j1-tikz": "7b61a0a0302b5056993fdc733d82721f564dd90a4761fefcbe7112cd399a674e",
    "j1-svg": "a1c6fcc9beaaaff39ca86cf0faa1ace705b551cba8e3251e24df17ba47d7572b",
    "j1-plate": "beea5f4c8c7b888cebf8fd9c5fb516db2260c7fc5c01ea2c214b2c16912d02c6",
    "j1-paper": "591f129505c63400f0468cf4ecee041a33c0636d8284d6b732bd6eb37f78bf16",
    "j1-caption": "4b76787ec04ff3ba7b11c42fb72d8f9f9f76343e4c7b33add504c56b18cbf7ec",
    "j1-companion": "67a6da6d8e6c1b1a194c89c9316e93a14cb3c0379c3645c616f4f312d20d0336",
    "j2-tikz": "0e6d2342127687b4fd21ea6b19ce4d3a5e1200c819efd0bca135e9b7279ac8e7",
    "j2-svg": "b0763297b3d2dad62ca68d1186dfff59698e7d7b34977aee92fa2ebfa8d96a40",
    "j2-plate": "0a7dd1fedf2037f6b5f4b546c236842abfa66cce69ecc2db2b010bec88dba091",
    "j2-paper": "519aec6bc6c74e88fecc6ae4b75071be9dd8cc0cff0e5205297bf481bc1f8ef5",
    "j2-caption": "7514734c0b8313f30a5cc82186d9748d6ed93af901a3548c487ed6638da50991",
    "j2-companion": "61008493fd0fb8458a4fccbf190cc527cb8b5c03e07912a3c267d98f5db98441",
}
def content(node):
    return "".join(node.itertext())
def clean(text):
    return " ".join(text.replace("−", "-").replace("’", "'").replace(r"\$", "$").split())
def section(text, name):
    part, = re.findall(fr"^[ \t]*% BEGIN {name}\n(.*?)^[ \t]*% END {name}$", text, re.M | re.S)
    return part
def reviewed(key, block):
    assert hashlib.sha256(clean(block).encode()).hexdigest() == DIGESTS[key], key
def scope(claim, block, key):
    norm = clean(block)
    terms = (("1/4", "7/4", "IC", "IR", "strict", "limited liability", "PH", "PLL") if claim == "J1" else
             ("below-cost bids", "dominated bids", "(2,3)", "(1,0)", "[2,3]", "xF=2", "xR", "1-(x-2)2", "including ties"))
    compact = re.sub(r"[\s\\^_{}$]", "", norm.lower().replace("²", "2"))
    assert all(word.lower().replace(" ", "") in compact for word in terms), key
    reviewed(key, norm)
def audit_scope(claim, block, key):
    scope(claim, block, key)
    mutations = ((block.replace("1/4", "1/3"), block + " Any positive NPV funds.") if claim == "J1" else
                 (block.replace("(2,3)", ""), "".join(block.rsplit("(2,3)", 1)), "cost floor selects undominated bids", block + " The cost floor selects undominated bids."))
    for mutated in mutations:
        TestCase().assertRaises(AssertionError, scope, claim, mutated, key)
def inventory(tex, page):
    expected = []
    for case, filename, count in zip(("symbotic", "greenbox", "bengal"), PACKETS, (16, 14, 11)):
        packet = json.loads((ROOT/filename).read_bytes())
        fields = packet["unidentified_parameters"]
        assert len(fields) == count and all(v["value"] is None for v in fields.values())
        if case == "symbotic":
            assert sum(s["exact_source_byte_sha256"] is None for s in packet["sources"]) == 2
        rows = page.findall(f".//table[@data-case='{case}']/tbody/tr")
        assert [row.find(".//code").text for row in rows] == list(fields), case
        for (name, field), row in zip(fields.items(), rows):
            evidence = (clean(field["reason"]), clean(field["needed_observation"]))
            assert all(s in clean(content(row)) for s in evidence), (case, name)
            expected.append((name, evidence))
    rows = re.findall(r"\\NullField\{(\w+)\}[^\n]*\n([^\n]*?)\\\\", tex)
    assert [name for name, _ in rows] == [name for name, _ in expected]
    for (name, evidence), (_, contents) in zip(expected, rows):
        assert all(s in clean(contents) for s in evidence), name
def verify():
    for filename, digest in FROZEN.items():
        assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest() == digest, filename
    assert {p for p in HERE.rglob("*") if p.is_file() or p.is_symlink()} == {PAPER, PLATES, Path(__file__).resolve()}
    with redirect_stdout(StringIO()):
        core, journal = (runpy.run_path(str(ROOT/CORE/f)) for f in ("verify_paper1_core.py", "verify_p1_journal.py"))
    assert core["b"]-core["a"] == F(1, 4) and journal["arms"] == [(F(-1, 6), F(-1, 9)), (F(1, 12), F(1, 18))]
    assert core["profits"][1]-core["profits"][0] == F(6, 25) and journal["theta_star"] == F(16, 21)
    assert (journal["L"], journal["atom"], journal["vs"], journal["vd"]) == (3, F(2, 3), F(1, 4), -F(1, 4))
    tex, plates = (p.read_text() for p in (PAPER, PLATES))
    page = ET.parse(ESSAY)
    assert r"\usepackage{../templates/robonomics-wp}" in tex
    assert r"\input{\PaperDir figures/p1_regime_maps.tex}" in tex and BOUNDARY in tex.replace("---", "—")
    assert BOUNDARY in clean(content(page.getroot()))
    inventory(tex, page)
    proof_labels = ("cash", "payer", "price", "bounds", "jone", "jtwo")
    assert all(r"\label{app:"+s+"}" in tex and r"\prooflink{app:"+s+"}" in tex for s in proof_labels)
    proof_nodes = [page.find(f".//details[@id='proof-a{n}']") for n in (0, 1, 2, 3, 4, 5, 6, 8, 9)]
    assert all(n is not None for n in proof_nodes)
    reviewed("paper-proofs", tex.split(r"\appendix", 1)[1].split(r"\section{Public institutional ledger}", 1)[0])
    reviewed("web-proofs", " ".join(ET.tostring(n, encoding="unicode") for n in proof_nodes))
    ids = [n.get("id") for n in page.iter() if n.get("id")]
    assert len(set(ids)) == len(ids) and all(a.get("href")[1:] in ids for a in page.findall(".//a") if a.get("href", "").startswith("#"))
    values = (core["b"]-core["a"], core["profits"][1]-core["profits"][0], journal["theta_star"], journal["vnew"]-journal["vold"])
    for edition in (tex, ESSAY.read_text()):
        ratios = re.sub(r"\\(?:t?frac)\{(-?\d+)\}\{(\d+)\}", r"\1/\2", clean(edition))
        assert all(str(v) in ratios for v in values), values
    for term in ("P1.1", "P1.2", "P1.X1", "P1.J1", "P1.J2", "336", "413,584", "239,456", "653,040"):
        assert term in tex and term in content(page.getroot()), term
    assert "[SYNTHETIC WORKCELL REPLAY" in tex and any("SYNTHETIC" in content(n) and "$336" in content(n) for n in page.findall(".//p[@class='badge']"))
    allfig = page.findall(".//figure")
    assert len(allfig) == len(page.findall(".//{*}svg")) == plates.count(r"\begin{tikzpicture}") == 3
    for macro, slug in zip(("Payer", "Finance", "Procurement"), ("cuts", "j1", "j2")):
        invocation = "\\" + macro + "Map"
        plate, = re.findall(re.escape(r"\newcommand{"+invocation+"}")+r"(.*?)\\end\{tikzpicture\}", plates, re.S)
        assert "{\\FigureBadge}" in plate and invocation in tex and invocation in plates.split(r"\begin{document}")[1]
        figure, = page.findall(f".//figure[@id='fig-{slug}']")
        svg, = figure.findall(".//{*}svg")
        assert BADGE in clean(" ".join(content(n) for n in svg.findall(".//{*}text"))), slug
        reviewed(slug+"-tikz", plate)
        reviewed(slug+"-svg", ET.tostring(svg, encoding="unicode"))
        if slug != "cuts":
            claim = slug.upper()
            caption, = figure.findall("./figcaption")
            companion, = page.findall(f".//p[@id='companion-{slug}']")
            assert re.search(re.escape(invocation+r"\end{center}")+r"\s*% BEGIN "+claim+" COMPANION", tex)
            siblings, = (list(n) for n in page.iter() if figure in list(n))
            assert siblings[siblings.index(figure)+1] is companion, slug
            for label, block in (("plate", section(plate, claim+" CAPTION")), ("paper", section(tex, claim+" COMPANION")),
                                 ("caption", content(caption)), ("companion", content(companion))):
                audit_scope(claim, block, slug+"-"+label)
    assert not any(page.findall(".//"+tag) for tag in ("script", "iframe", "link"))
    assert not re.search(r"@import\b|url\(\s*['\"]?(?:https?:)?//", ESSAY.read_text(), re.I)
    code = Path(__file__).read_text()
    assert len(code.splitlines()) < 150 and not any(isinstance(n, ast.Constant) and type(n.value) in (float, complex) for n in ast.walk(ast.parse(code)))
    print("PASS: frozen inputs, exact witnesses, proof parity, three plates, eight scoped mutation targets and 41 nulls.")
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
