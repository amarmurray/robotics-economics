# Paper 1 dual-track independent referee report

**Verdict — MINOR REVISION.** Hold the presentation rollout for the corrections below. The frozen contract and auction proofs survive, the three figures carry their classification in both editions, and all 41 current structural nulls match their evidence packets. The web essay overstates two equilibrium properties and depicts a spurious shaded region in Figure 3. The parity checker also accepts a displayed zero in place of a registered null. Each defect has a local repair and a recheck on the existing evidence.

W8-P1R reviewed *Deploying to Learn, Learning to Deploy* independently of its author. A separately invoked Astra 6.2 referee compared the original author's tree with the frozen sources and reviewed the visual finding. The execution and layout checks below used the published candidate itself. This ruling concerns the dual-track presentation. The signed v1.0 result and the institutional scope of its Gate C sign-off stand.

## Source and access receipt

| Check | Observed result |
| --- | --- |
| Authenticated GitHub account | `amarmurray` on `amarmurray/robotics-economics`. The repository response reports `push=true` and the collaborator lookup reports `admin`. |
| Target | `GET git/ref/heads/review/w8-p1-dual-track-audit` returned HTTP 404 at preflight. |
| Non-mutating Git check | `GIT_TERMINAL_PROMPT=0 git -c credential.interactive=false push --dry-run --porcelain https://github.com/amarmurray/robotics-economics.git 147eed06e0816bb7cb18d939cc183b059e411079:refs/heads/review/w8-p1-dual-track-audit` exited **128** with `fatal: unable to get password from user`. `gh auth status --hostname github.com` exited **1**. |
| Disposition under NEON-JANE-20261130-W7C-003 | Local branch `review/w8-p1-dual-track-audit` starts at the verified main commit. Jane receives a Git bundle with that sole prerequisite for byte-identical remote publication. The delivery receipt carries the resulting commit, tree and file digest outside the commit. |
| Base | GitHub main at preflight and assigned local base `147eed06e0816bb7cb18d939cc183b059e411079`, tree `316d7d14c31161facc708a6937fc7eca33a57190`, 730 paths. |
| Candidate | GitHub `pub/w8-p1-dual-track` resolved to `bb56fb63d001f8f5a1b6585e75ae85aed9d27fe5`, tree `21ad51f46f2bddbb88f005759ee9bc71df48aea4`, 734 paths. Original author commit `201879e6367436e3c3418873ed1be253e8fbe356` has the same tree and sole parent as the published commit. |
| Signed comparison | Candidate README, PROOFS and both verifier blobs match `bef448e8c6dddf977f255af082337287fb95d4c0`. The independent referee record matches `31a97c8c0877a9131d91a452ed3ff6894da26a89` (blob `d20cdf8e18634b80c2b2620098149585656bc0c8`). |
| Isolation | Detached published checkout for execution, out-of-tree render products, disposable copies for mutations and a separate detached merge. The only path in the referee commit is `reviews/w8_p1_presentation_referee.md`. |

The requested `git diff 147eed06e0816bb7cb18d939cc183b059e411079..bb56fb63d001f8f5a1b6585e75ae85aed9d27fe5 --name-only` returned the four paths below. Name-status marked every path `A`. An independent recursive tree-entry comparison found all 730 baseline modes and object IDs identical. The style blob is `5a1b8c419a56841b250955d5062579445f39a056`, SHA-256 `df2147daf04f97b66e585eeb845389bf2b7a5cdecb5464bd3721014000f7fd0b`, in both trees.

```text
publications/p1_learning_and_capital/figures/p1_regime_maps.tex
publications/p1_learning_and_capital/learning_and_capital_working_paper.tex
publications/p1_learning_and_capital/verify_p1_presentation_parity.py
publications/web/p1_learning_and_capital_essay.html
```

## Claim, figure and badge audit

Line numbers refer to the candidate above. “Paper” means the working-paper TeX file, “plates” the shared TikZ source and “web” the essay. The web proof IDs identify the expandable proof a reader can open in the essay itself.

| Claim or location | Independent check | Ruling |
| --- | --- | --- |
| Opening experiment, paper pp. 1–3 and web 15–21 | The certain first-period fee is 3/4. At success probability 1/2, conditional rents 2 and 1 give attempt values +1/4 and −1/4. The disclosed bidder declines for zero. The versioned record, preserved failures, human fallback, occupied crew slot, machine, trace rights and dated cash make the distinction from a copyable SaaS trial immediate. | Arithmetic and framing pass. Align experimental assignment under P1R-5. |
| P1.1 and Figure 1, paper 51–57, 113–134, plates 18–41, web 26–39 and proof-a3 | Every payer subset needs enough cash and authorized inbound transfers at commitment. A positive deficit with zero learning loading cannot be repaired. The supplier-only, operator-only and split thresholds are infinite, 1 and 2 at the stated cash/bill vector. The transfer of 1 restores combined cash 13. The appendix derives IC and both participation inequalities for direct lab payment, ordinary invoice and contingent bonus and gives the renewal boundary. | Pass |
| Peak cash and the three networks, paper 91–95, 136–153, web 22–25 and proof-a1/a2 | Every sliding window contains at most Q = floor(W/w) starts. Repeating d integer residues summing to Q attains Q/d with full principal returned before new commitments and ample applicants and crews. Equal balance area 2 permits rates 3/2 and 1. The mean identity states its carryover condition. The four first-generation paths keep recovered principal out of new cash. | Pass |
| P1.2, paper 69–73, 155–180, web 56–57 and proof-a4 | The public price game moves focal profit from 12 to 10. Holding the old rival price gives 14. Private information, posterior ties and the middle-region noisy-signal slope 10−12q are preserved. The quantity comparator gives +6/25. | Core passes. Restore the eight-unit Vickrey premise under P1R-6. |
| P1.X1 and four-arm identification, paper 82–90, 182–219, web 70–77 and proof-a5 | For positive vρ, I = vρ(b−a−j) with max(0,b+s−1) ≤ j ≤ min(b,s). Conditional on j, max(0,a+j−b) ≤ h ≤ min(a,j), D₋ = vρh and D₊ = vρ(b−a−j+h). The six nonnegative cells construct every feasible point. Randomized catchments identify the net interaction with positive assignment, consistency, full follow-up and no inter-catchment interference. Identical means (0,1/2,1/4,3/4) allow cancellation at (1/4,1/4) or both channels zero. | Pass |
| P1.J1 theorem and proof, paper 59–67, 221–269, web 40–55 and proof-a8 | Limited liability gives u₀,u₁ ≥ 0. IC gives Δp(u₁−u₀) ≥ δ. With advance D+s, lender IR gives C+p₁R+s−E₁u ≥ D+s and borrower IR gives E₁u−δ ≥ W+C. Thus E₁u ≥ p₁δ/Δp, D ≤ C+P_H and N ≥ 0. The construction d=min(C,D), b=R−(D−d)/p₁ verifies each state and both IR constraints. The revealed-lottery proof derives θ_IR, P_LL and θ* = 16/21 in the separate rescue example. | Appendix passes. Complete the front-of-paper statement and clarify web wording under P1R-2. |
| J1 local captions and companions, plates 71–73, paper 64–66, web 50–51 | Both editions print the LL and IC inequalities, borrower IR and the pledgeable-income limits. In the plate example P_H=P_LL=3/2 and D=7/4. C<1/4 is unfundable despite N=1/4, C=1/4 ties effort, C>1/4 permits strict effort and C≥7/4 permits ordinary factoring. The general full trap D>C+P_LL is separately scoped to N>0>N₀. | Web caption needs the lender's expectation operator, P1R-2. |
| P1.J2, paper 74–80, 271–305, web 58–69 and proof-a9 | The sealed game gives the qualified focal firm g+(1−p)m and the disclosed game gives g. The proof derives both CDFs, the reserve atom and payoff uniqueness, prices pure deviations, and integrates for mixed deviations. The attempt fee lies strictly between pg and p[g+(1−p)m] for strict reversal. | Proof passes. Correct the two web generalizations under P1R-1. |
| J2 local captions and companions, plates 103–105, paper 78–80, web 65–66 | Each location permits dominated bids under the floor. At focal cost 1, bids 1 and 2 both meet it. Bid 2 wins including ties for 1 against every feasible rival action. Bid 1 earns 0. Against uniform rival draws on (2,3), focal payoff is x−1 below 2, (x−1)(3−x)=1−(x−2)² on [2,3], and zero above 3 or on abstention. Only x_F=2 maximizes at 1. Against 2 every rival action earns zero. | Local mathematics passes. Repair the web graphic under P1R-3. |
| Epistemic badges | Each printed figure on pp. 3–5, each of three standalone plates and each of three inline SVGs contains the local header **[SYNTHETIC NORMALIZED WITNESS — EXACT RATIONAL REGIME CUTOFFS, NOT AN EMPIRICAL CALIBRATION]**. The graphic includes the header even when detached from its surrounding prose. | All nine figure instances pass on the candidate. |
| Automotive replay and FUNDED_EMBODIED, paper 102–108, web 78–81 | The $336 is locally badged synthetic and equals 908−572 for twelve matched kits. Six of fourteen comparisons retain null bounds. At funded cap 2, each of two ranked pure selectors has 413,584 gains, 239,456 ties and zero losses among 653,040 retained comparisons including off-path actions. The selected cap-0/1/2 roots have zero successor attempts. Cash 120 exceeds the four-date maximum outlay 92. The cash-16 run ended at its budget. | Pass within the replay window and selected archive. Neither exercise identifies an actual financing need. |
| Gate C inventory, paper 308–431, web institutional appendix | **[PUBLIC INSTITUTIONAL BOUNDARY — 41 EXPLICIT PARAMETER NULLS]** appears in both tracks. Independent parsing matched every ordered field, its reason and required observation to the three frozen JSON packets. The web displays a literal null in each row. Print declares every field null at the start of each case. Symbotic–Walmart has 16, GreenBox/Exol 14 and West Bengal 11. Two additional Symbotic source-byte-hash nulls concern provenance. Agreements and tender rules locate decisions. Actual site balances, effort and pre-lock rival information remain unidentified. | Current ledger passes. Rejection of a corrupted displayed value needs P1R-4. |

## Executable and visual checks

Each command used a fresh Python subprocess with assertions enabled and `-B` on the detached published SHA. Timings include interpreter startup. Physical source lines and numeric literals were counted independently with `splitlines()` and a Python AST walk.

| Entry point | Physical lines | Float / complex literals | Wall time | Exit and evidence |
| --- | ---: | ---: | ---: | --- |
| `publications/p1_learning_and_capital/verify_p1_presentation_parity.py` | 149 | 0 / 0 | 142.159 ms | 0, all candidate checks passed |
| `papers/learning_and_capital/verify_paper1_core.py` | 140 | 0 / 0 | 25.107 ms | 0, 217 assertions in 26 groups |
| `papers/learning_and_capital/verify_p1_journal.py` | 139 | 0 / 0 | 23.450 ms | 0, 111 assertions in 47 groups |

The verifier was inspected line by line. Lines 10–49 identify inputs and approved block digests. Lines 50–89 normalize text, test local scope and reconstruct the source inventory. Lines 90–120 pin eight inputs, run the frozen scripts and check proof sections, anchors and witness tokens. Lines 121–140 find graphics and each adjacent companion and test the contents independently. Lines 141–149 check web dependencies, the verifier's source budget and that assertions are enabled. There is no Git subprocess or repository-wide diff assertion. Line 93 inventories the Paper 1 source directory itself. An in-place TeX build leaves auxiliary files that fail this check, confirmed with a disposable `.aux` file. Rendering into a separate directory preserves the intended source-only check.

For a merged-main control, a detached local octopus merge combined the candidate with actual Lane 4 `4a33ded7183bb543115fa89e73b19ceeec119a0e` and Paper 2 `5c2e917581d6534e07d156cd64f254d29a7dae03`. It incorporated ten changed paths outside the candidate's four. Paper 1 parity exited **0** at merge `41d3d375eb319d5d5f6aa3ecd926106800ed016c`, tree `45780fb57cb6c33d846baac7d3e990c039abb9ad`.

Remote main advanced during the audit to `a7543aad50bed531ff513efe2e1b08070f76ea80` when Lane 4 PR #40 merged. A second detached control merged the published candidate into that actual main tip. The verifier exited **0** at `1c0757db8be5190d3bcbc77c6528abb0fb64fe54`, tree `a100d85337fa9741720e87c816c653c82058e4a2`. The assigned review parent remains the preflight base.

Each mutation ran the entire unmodified verifier in a new process against disposable file copies. The companion-only tests preserved the full caption and diagram byte for byte. Both the unmodified and restored controls exited 0.

| Mutation | Location | Actual outcome |
| --- | --- | --- |
| Replace the true floor sentence with “Cost floor selects undominated bids.” | J2 companion in each edition | Exit 1, `AssertionError: j2-paper` and `AssertionError: j2-companion` respectively |
| Remove the rival distribution and its open support | Same two companions, separately | Exit 1, same respective assertions |
| Remove only the explicit open-support phrase, keeping U(2,3) | Same two companions, separately | Exit 1, same respective assertions |
| Append the false floor sentence while retaining every correct token | Same two companions, separately | Exit 1, same respective assertions |
| Change 1/4 to 1/3 | J1 companion in each edition | Exit 1, `j1-paper` and `j1-companion` assertions |
| Change the J1 cutoff or the J2 distribution in the caption only | TikZ and HTML, both figures | Four exits 1, failing respectively at the TikZ block hash or HTML caption assertion |
| Change the displayed value from null to 0 for `realized_commissioning_duration` | First Symbotic web row, JSON and both evidence cells intact | **Exit 0**, false negative |
| Prefix the printed FinanceMap invocation line with a TeX comment character | Paper 63, leaving the macro, caption source and companion intact | **Exit 0**, false negative |
| Change L=c_R+u_R to L=c_R−u_R | Web 60, leaving the proof and locally checked figure intact | **Exit 0**, false negative |

Two pdfLaTeX passes produced a 24-page manuscript and three standalone plate pages using the frozen style. Page rasters, plate text, printed figure captions, equality labels, appendix pagination and continued ledger tables were inspected. Final logs contained no overfull or underfull boxes or unresolved references. On Chrome for Testing 141.0.7390.78 the essay had no document overflow at 1280, 390 or 320 CSS pixels with proofs closed or open. Each chart uses its own horizontal scroll on narrow screens. All three SVGs kept text within their viewboxes, the J2 proof opened, all 41 values displayed as null and the local page made zero HTTP requests. Repository-relative source links resolved. The visible SVG defect under P1R-3 survived all those structural checks.

## Objections and acceptance tests

1. **P1R-1 — Distinguish profitable bids from equilibrium bids.** Web 60 calls L the rival's lowest profitable bid. With c_R=2 and L=3, bidding 5/2 wins for certain against the sealed focal strategy and earns 1/2. L is the smallest bid that can earn the rival's equilibrium payoff of 1. State the domain of the CDFs from L to the reserve, with the rival's atom at the reserve. Web 67 assigns common upper support to both regimes. The public witness immediately above it has essential upper endpoints 2 and 3. Confine the common-endpoint result to the sealed proof and the public proof's hypothetical positive-rival-payoff case. Recheck the two statements against the known deviation and the displayed public equilibrium.
2. **P1R-2 — State what the loan funds and when it breaks even.** Paper 60–62 defines the variables in the J1 proposition box. Add the general all-high result under N>0, including strict IC for D<C+P_H and the weak boundary at equality. In web 50 specify *expected* lender collections d+p₁(R−b) ≥ D, with equality at competitive break-even. At C=1/4 the lender can lawfully receive just 1/4 on failure and still break even on its 7/4 advance. The borrower gains N=1/4 and effort is indifferent there. Qualify “only weak effort” at web 52 with “in an all-high contract.” When P_H<P₀ a revealed lottery at D=C+P_H can induce strict high effort in some draws, as paper 264 explains. Preserve the full D>C+P_LL trap on N>0>N₀.
3. **P1R-3 — Remove the spurious triangle from web Figure 3.** The dashed guide in web 63 has an L-shaped subpath. The CSS at web 9 leaves its computed fill black. SVG closes the shape for filling, painting the interval between bids 1 and 2 with a triangular wedge crossed by the payoff line. The actual rival draws lie between 2 and 3. In a browser-only control, adding `fill:none` to `svg .guide` reduced pure-black pixels in the desktop SVG from 13,509 to zero with the guide stroke and payoff path unchanged. Apply the CSS declaration and render the figure again at desktop and mobile widths.
4. **P1R-4 — Verify what readers see.** At verifier 72–89, assert the value cell of each matched HTML row is exactly the packet's displayed null. At 121–140, locate active manuscript map invocations after excluding TeX comments and check each appears exactly once in the body. Guard the local J2 lower-endpoint equation in the web introduction to the auction. Re-run the three false negatives in the table and require an assertion at the edited location. Retain the under-150-line budget and the successful unrelated-merge control. The candidate's current 41 values and its rendered figure count are correct.
5. **P1R-5 — Align the proposed treatment across media.** Paper 35 varies lender access to an enforceable record. Web 19 varies the buyer's right to enforce a validation payment. The buyer's enforcement right establishes a financeable claim only with the requisite ownership, assignment, priority and settlement terms. Specify the same actor and treatment in both editions, separately crossing it with rival access before the last editable quote. Keep the original-offer cohort, failed tests and competent fallback in place.
6. **P1R-6 — Restore a premise of the Vickrey comparator.** Paper 180 uses 24 as the cost of supplying eight units without the focal bidder. State the rival's capacity of at least eight there, as in the frozen README at line 198 and web proof-a4. If the rival can supply only four and outside units cost 4, that counterfactual costs 28. The resulting 3k payment needs the original capacity premise.

A future Lane 4 sync could link the trilogy with one static HTML table. Give each paper a row with its reader question, web essay and formal proof or working-paper link. Native links suffice on all three pages. This navigation change is separate from the acceptance tests above.

No solver, oracle, archive replay or NumPy sweep was run.

## Final independent re-review — PASS

W8-P1R closes P1R-1 through P1R-6 on published repair `6cc907a8ff856027308f8a4750a6924bdc3ac510`. The six dispositions below supersede the original presentation verdict for this candidate. The repair preserves the signed theory, all 41 institutional nulls and the scope of the archived results.

1. **P1R-1 — PASS.** Web 60 now gives L = c_R + u_R as the least bid capable of earning the rival's equilibrium payoff. At c_R = 2 and L = 3, bidding 5/2 earns 1/2, below the equilibrium payoff of 1. Both sealed CDFs vanish below L. The focal formula extends through P and the rival's continuous formula stops below its atom at P. Web 67 restricts the common upper endpoint to the sealed game and the positive-rival-payoff hypothesis in the public proof. The displayed public equilibrium has upper endpoints 2 and 3, with payoffs (1,0).
2. **P1R-2 — PASS.** The printed proposition on p. 4 (TeX 61) states that with N > 0, all-high financing is feasible iff D ≤ C + P_H. Strict slack permits strict IC and equality requires choosing high effort at indifference. Web 50 gives expected collections d + p₁(R−b) ≥ D and competitive break-even at equality. At C = 1/4 the failure and success collections are 1/4 and 9/4. Their probability-weighted mean is (1/4)(1/4) + (3/4)(9/4) = 7/4. The borrower gains 1/4. Web 52 preserves strict high effort in some revealed-lottery draws at the all-high boundary when P_H < P₀. The full trap remains D > C + P_LL on N > 0 > N₀.
3. **P1R-3 — PASS.** In Chromium 141.0.7390.78 the repaired guide computes to `fill: none`. At viewport widths 1280, 390 and 320 CSS pixels the old SVG contained 13,509, 7,031 and 7,026 pure-black pixels respectively. Each repaired capture contained zero. The payoff path data were identical before and after. The rising branch, maximum at 2, quadratic branch through 3 and zero tail display correctly, with the caption and badge present.
4. **P1R-4 — PASS.** Replayed all three original false negatives. The verifier rejected the visible zero at the offending case and field, the commented-out FinanceMap at the J1 manuscript invocation, and the sign reversal at the auction introduction's endpoint. It also rejected those field and invocation mutations across all three cases and all three maps. The TeX check counts command tokens within the document body after stripping line comments. Separate compilation verified what this candidate actually prints. The HTML check resolves the equation within the auction paragraph even though the correct relation also appears elsewhere.
5. **P1R-5 — PASS.** TeX 35 and web 19 now use the same two assignments. One varies whether the lender may take an enforceable assignment of the validation payment, specifying ownership, priority and settlement. The other independently varies rival access before the last editable quote. Both retain original offers, refusals and failed tests, with competent fallback. The field design remains proposed.
6. **P1R-6 — PASS.** TeX 180 restores the rival's ability to supply at least eight units at cost 3 each. With outside supply at 4 the no-focal procurement costs 24. The externality payment is 24−3(8−k) = 3k, giving focal profit 2k at unit cost 1. The rival-capacity condition agrees with frozen README 198 and web proof-a4.

### Execution and scope receipt

| Designated entry point on published repair | Physical lines | Float / complex literals | Wall time including startup | Exit |
| --- | ---: | ---: | ---: | --- |
| `verify_p1_presentation_parity.py` | 149 | 0 / 0 | 128.227 ms | 0 |
| `verify_paper1_core.py` | 140 | 0 / 0 | 23.062 ms | 0, 217 assertions in 26 groups |
| `verify_p1_journal.py` | 139 | 0 / 0 | 21.893 ms | 0, 111 assertions in 47 groups |

**Independent mutation results.** In disposable copies, 68 negative tests each exited 1 with the expected location-specific assertion. Five positive controls exited 0. Each run invoked the complete, unmodified parity verifier in a fresh process.

| Change | Trials | Result |
| --- | ---: | --- |
| Set one displayed null to zero with its JSON, reason and required observation intact | 41 | All rejected at the correct case and key, covering 16 Symbotic–Walmart, 14 GreenBox/Exol and 11 West Bengal fields |
| Comment out, delete or duplicate one manuscript figure call | 9 | All rejected at the affected map |
| Reverse the local endpoint sign, remove its element or duplicate it | 3 | All rejected at the J2 auction introduction |
| Replace the J2 floor sentence, remove the distribution, remove only the explicit open support, or append a contradictory floor claim, each in one companion with caption intact | 8 | All rejected in the respective paper or web companion |
| Corrupt the J1 cutoff in each companion or change the local J1/J2 captions in print and web | 6 | All rejected in the affected companion, plate or caption |
| Restore the prior Vickrey paragraph without the capacity premise | 1 | Rejected in the printed proof |
| Use pristine and restored controls or add a second map name only in a comment | 5 | All passed |

Two pdfLaTeX passes produced 24 manuscript pages and three standalone plate pages with no overfull or underfull boxes or unresolved references. Each of the three figures on manuscript pp. 3–5 and each standalone plate carried its local synthetic badge. All three web figures retained their SVG badges and labels within their viewboxes at the three tested widths. The J2 proof opened, the expanded document fit each viewport and all 41 HTML values rendered as null. The underlying field names, reasons and required observations also matched the packets in both tracks.

**Compatibility.** The changed path sets for main, Paper 1 and Paper 2 are pairwise disjoint relative to `147eed06`. In an exported copy of main `a7543aad50bed531ff513efe2e1b08070f76ea80`, overlaying the four exact Paper 1 files yielded parity exit 0 in 154.571 ms. Adding the four Paper 2 files from `f1f1f18a07b23e2d1addcae539a398e0536c351f` yielded exit 0 in 114.426 ms. These content-level controls required no Git merge.

**Custody.** The published candidate and original repair `ba666e20374d9af5b7e57ecebc2d52f7dc21e8c6` share tree `9f0818764d37fbbebe05900390797932f024bae7` and sole parent `bb56fb63d001f8f5a1b6585e75ae85aed9d27fe5`. The repair changes only the working-paper TeX, web essay and parity verifier. The TikZ source is identical to the prior candidate. All 730 baseline paths retain their modes and object IDs. The frozen README, PROOFS and signed verifiers match `bef448e`. The signed referee file matches `31a97c8`. No solver, oracle, archive replay or NumPy sweep was run.

This signoff appends to the 18,957-byte report on `5b67f1682587adf6f69e7411aa0936356b4d7451`, preserving SHA-256 `1ba625ca78423b803d7503843c6456d318bc587d3a51bf37f86c1bf9d5743d1e` for that prefix. Under NEON-JANE-20261130-W8I-001 / SOP-001 the prior direct-push preflight carries forward. Jane receives the local final-signoff commit in a verified bundle.
