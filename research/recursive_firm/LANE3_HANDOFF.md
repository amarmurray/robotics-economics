# Lane 3 Wave 5 — journal extension, bounded evidence and introduction

**TRACK C + BOUNDED GATE C READY FOR SCOPED ASTRA 6.2 AUDIT**

## Current scope, exact base and gate separation

- Repository: `amarmurray/robotics-economics`.
- User-authorized isolated branch: `lane3/p3-journal-gate-c`.
- Exact verified remote main and branch base: `8b951d979a64deffdf945b28a1d6cad57c2c1059`.
- Base tree: `d0a010484ccbc15551325edf8958987bb9097bc6`.
- Signed restricted core: P3.1–P3.5 and A.COST, independent Gate B closure at `cdbc497075b50867a93e7911fb27cded87b6275d`.
- Signed extensions: P3.6 and A.TAKEOFF, independent scoped Gate B closure at `0b1774fd664abe4084bbb65a33a5700d39952217`, reviewing author revision `847dcb1f9888d28f4c0d59dd2e4775750a17fccb`.
- New P3.J / P3.6-IO and the bounded empirical integration: **pending independent scoped Gate B+C**. Author-team development checks do not certify either gate or journal readiness.

Only four Lane 3 files are prepared for publication: `README.md`, `PROOFS.md`, `LANE3_HANDOFF.md`, and new `verify_p3_journal.py`. The coordinating Lane 3 lead is the sole repository writer. Supporting agents derived alternatives, checked the chosen mechanism and reviewed the new prose read-only; their scratch alternatives are not additional manuscripts or accepted claims. The current instruction authorizes this isolated branch only. No merge, main update, PR comment, outreach or account change is part of this task.

The source snapshot was obtained through the existing supported GitHub connector, pinned to the exact base, and each materialized file's Git blob hash was verified before editing. Remote main and the isolated branch were checked again before publication and both still matched the base. Final branch/commit readback and this handoff's own whole-file SHA-256 belong in the external publication receipt and delivery message, avoiding a self-referential hash or publication SHA inside the commit being hashed.

## Track C: what changed and what remains conditional

The new [P3.J](README.md#p3-journal) and [A.J](PROOFS.md#p3-journal-proof) use one differentiated-products Bertrand market. Both ordinary entry profits and the optional cost-reduction return follow from quadratic consumer demand, marginal costs and the unique global price equilibrium. A study's gain is the difference between operating profits before and after its cost reduction. No monopoly/duopoly capture shares, segmented prize allocation or fixed conventional-entry payoff is substituted for that gain.

The generic composition theorem gives a nonempty open parameter region, including a strict interval for the initial service/opportunity-cost intercept. The exact witness cuts only the common study fee from $7/50$ to $13/100$, keeping the procedure saving $119/5000$ fixed. At substitution $\gamma=1/2$, high-fee pilot gains are $(581/360000,-197/2250)$, with two asymmetric pure roots and symmetric pilot probability $581/32101$. Low-fee gains are $(-7309/90000,-7421/90000)$, making skipping strictly dominant against every rival mixture. Every realized high-fee equilibrium history, including mixed histories, and the low-fee equilibrium have exactly two paid studies. This is an undiscounted count, not expenditure or welfare.

Freezing only the next-study procedure retains the pilot's immediate execution cost advantage but gives high-fee gains $(-89/72000,-197/2250)$. Holding the old rival withdrawal policy fixed at the low fee, while retaining the new conventional outside option, gives positive pilot gain $4181/360000$. This isolates a genuine successor-procedure premium and the rival response that removes it.

The differentiation result is **sharp and local**. On $\gamma\in[49/100,1/2]$, the unique threshold solves $G_{PC}(\gamma^*)=531/5000$. Above it, entry is credible and every SPE has no recursive pilots. Below it, a further improvement following entry is credible and deters the conventional entrant; every SPE has positive expected recursive starts. The exact equality admits study/entry mixing and identity-specific continuation selection. No uniqueness or universal two-study claim includes that equality. The appendix supplies the full tie inequalities instead of suppressing them.

Revenue-share concentration is endogenous. The dormant outcome has $H=1/2$; a restored pure outcome has $H=1$; a restored mixed outcome has $E[H]=1/2+p(1-p)>1/2$. This is the model's threshold comparison, not a general causal law from observed concentration to R&D or a global monotonicity claim within the restored region.

Substantive restrictions for the reviewer: certain pilot qualification; two dates; public technology states; simultaneous optional studies after entry; one further study per active firm; prerequisite conventional qualification; no one-study direct upgrade, late pilot, free licensing or third study; nonnegative price actions with global corner/mixed-price checks; and cash covering all relevant deviations. $B=4$ exceeds the conservative prefix $2c_H+1$, including variable production outlays before sales. A broader study menu, stochastic qualification, endogenous contracts, private information or longer horizon needs its own equilibrium calculation.

## Track A: introduction and bounded empirical integration

The new introduction motivates the firm/coordinated-coalition unit while preserving B9: an economically complete agent or enforceable turnkey contract can implement the same program even with binding physical and cash constraints. Incomplete contracting, residual control and competing internal claimants—not embodiment alone—give the organizational boundary economic content. The literature positioning includes Teece–Pisano–Shuen, Cohen–Levinthal, Stiglitz, Zollo–Winter, Cabral–Riordan, Farboodi–Koh–Xia, Imas–Koh–Legg, STOP, AIDE² and Luo et al., plus Grossman–Hart and Asker–Baccara. Reading limits are explicit. The earlier independent journal rejection recommendation is not author-reclassified.

| Immutable case | Parameter nulls | Additional unknowns | Bounded use |
| --- | ---: | --- | --- |
| Amazon Robin | 22 | Two layer outcomes and one missing source-byte hash | Strictly Layer 1 execution and researcher-designed failure-enriched sampling; no causal Layer 2/3 lift |
| Waymo | 14 | One unverified recall-report public posting date | Fleet exposure, selected scenarios/replay, version/approval/remedy chronology and remote advice; routine release/retraining intervals remain null |
| Symbotic–Walmart | 16 | Two missing source-byte hashes | Own executed contractual data-rights and payment-remedy architecture only; never imputed to Amazon or Waymo |

The new [§8](README.md#bounded-gate-c) maps all three to P3.1b's three cohorts, P35.T's bill/expiry/cash prefixes, P3.5 activation and next-inquiry technology, and P3.6/P3.J's rival response and study composition. It lists source assignment, all-assigned artifact/null carriers, independent passage, common or crossed receivers, production-opportunity/availability conditions, opportunity denominators, qualification histories, invoice/collection dates, competing routes, and market primitives needed for causal estimation. Missing observations remain missing. No company packet is used to calibrate the synthetic witness.

### Unchanged evidence-byte hashes

| Packet | SHA-256 |
| --- | --- |
| `operational_anchor_robin.json` | `0567cc2aeb3005168d539d5d98c287b1321303f506034a0b9c8acbe4b6d649c0` |
| `../evidence/fleet_telemetry_waymo.json` | `0f985b40cc50a6c712430ea987c17922c434a10e688d991841954995ac9be1fa` |
| `../portfolio/empirical_target_symbotic.json` | `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958` |

All six protected evidence paths must remain identical in the published tree: the three above plus `research/evidence/greenbox_exol_jv.json`, `research/evidence/installed_base_intuitive_surgical.json`, and `research/evidence/tender_west_bengal_surgical_robot.json`. No evidence JSON, existing referee report, existing core/extension verifier, shared CANON, root manifest or other lane file is edited.

## Exact proposed CANON deltas — Lane 4 only, not applied here

The following are review-ready insertion texts for `research/portfolio/CANON.md`. Preserve every existing signed scope and null count. The coordinator may reconcile these only after the relevant independent decision; this handoff does not authorize changing a gate verdict.

### 1. Append to the Paper 3 current-gate cell

> P3.J / P3.6-IO and the Wave 5 bounded institutional mapping are pending independent scoped Gate B+C audit on `lane3/p3-journal-gate-c`, based on `8b951d979a64deffdf945b28a1d6cad57c2c1059`. Existing P3.1–P3.5/A.COST and P3.6/A.TAKEOFF Gate B closures remain unchanged. Gate C remains open until the scoped independent verdict.

### 2. Add an ownership/claim row after P3.6

| Claim | Owner and location | Exact scope |
| --- | --- | --- |
| P3.J / P3.6-IO | Paper 3, `research/recursive_firm/README.md#p3-journal`; proof `PROOFS.md#p3-journal-proof` | Candidate demand-based recursive-duopoly extension: one differentiated Bertrand market derives conventional entry and improvement returns; a common cost cut changes study composition with two paid studies in every realized strict-regime equilibrium history; a sharp local differentiation cutoff restores recursion through credible improvement and entry deterrence. The exact cutoff is set-valued. No global concentration, welfare, ownership or empirical calibration claim. Pending scoped Gate B+C. |

### 3. Add these shared-notation rows

| Local P3.J notation | Shared alias / interpretation | Separation to retain |
| --- | --- | --- |
| $a_D,b_D,\gamma$ | Demand intercept, own slope and product substitution in the specified Bertrand market | Lower $\gamma$ means greater differentiation; it is not a directly observed concentration index or an evidence-transfer coefficient |
| $mc_i,v_i=a_D-mc_i,Q_i,p_i$ | Marginal production cost, net demand, product quantity and price | Do not reuse retained inquiry procedure $m_t$, common belief $\mu_t$ or execution policy $q_t$ |
| $\delta,d,\Delta$ | Initial execution cost drop, optional further production-cost drop, and next-study fee saving | These three improvements are distinct; $d$ here is not P3.5's collection lag |
| $c_0,c_H,c_L,k_H,k_L$ | Local common study fee and pilot further-study fees; shared alias $c_{AI}$ where needed | Local $c_0$ is not P35.T's particular upfront cash component; P3.J uses prepaid single-study fees and an explicitly separate input cash prefix |
| $r=s-H_0,\beta,B$ | Initial service less noncash opportunity cost, common discount and spendable cash | Count current service once; opportunity cost is not a second invoice |
| $h_B,D_B,G_{PC}$ | Algebraic price-system factors and the true incremental further-study profit against a conventional rival | These are not physical capital, retained data or a reduced-form capture share |
| $x_H,y_H,x_L,y_L,p_H$ | Signed pilot gains and root pilot probability | Product price $p_i$ and root mixing are stage-local; use $p^{pilot}$ in the shared table |
| $\gamma^*,z_i,u_j$ | Unique local substitution cutoff, inquiry mixing at the cutoff, and entry mixing | Equality requires identity-specific continuation conditions; it is excluded from the strict universal-count claim |
| $H=\sum_i\sigma_i^2$ | Revenue-share concentration, with $E[H]=1/2+p(1-p)$ in the restored mixed SPE | This is not available operating hours or a causal treatment holding entry fixed |

### 4. Add this contribution-grade and positioning text

> P3.J is a candidate demand-based extension pending independent scoped Gate B+C. Its new comparison derives both conventional entry and incremental improvement returns from one product market; the strict cost-cut regimes keep raw study count at two, while their recursive composition differs. A sharp local differentiation threshold changes a credible post-entry improvement, entry and recursion; concentration is an endogenous consequence. Strategic learning in Cabral–Riordan and entry reducing R&D participation in Asker–Baccara remain antecedents. The demand microfoundation addresses the prior reduced-form capture objection but does not by itself establish novelty, journal acceptance or empirical importance.

### 5. Add this reproduction row and empirical qualification

> P3.J reproduction: `research/recursive_firm/verify_p3_journal.py`, 112 physical lines, only `fractions.Fraction`, zero floating/complex literals or constructors, exact declared witnesses and interval certificates, under two seconds. The three signed verifiers remain byte-identical. Full outputs, hashes and observed runtimes are recorded in the Wave 5 Lane 3 handoff. The general arguments, price-support proof and equality correspondence are in A.J; the checker is not an equilibrium solver or gate verdict.

> Paper 3's bounded Robin/Waymo/Symbotic integration is in README §8. Preserve 22, 14 and 16 parameter nulls respectively, Waymo's unknown recall posting date, and all other packet metadata nulls. Robin stays Layer 1. Waymo provides versioned chronology, not a measured routine model/release cadence. Symbotic's clauses apply only to its named contractual relationship. All causal P3.J demand, cost, entry, qualification and composition parameters remain unidentified. Gate C remains pending scoped independent review.

## Candidate claim ledger and audit targets

| New claim | Proof/check | Falsification target / retained boundary | Status |
| --- | --- | --- | --- |
| PJ.M — endogenous market profits | A.J.1; price support, FOCs, positive-output and cash certificates | A profitable nonnegative-price corner or nondegenerate mixed price equilibrium in the declared region defeats the reduction | Pending scoped B |
| PJ.C — cost-drop composition shift | A.J.3–5; strict gain endpoints and exact root mixing | Any omitted entry/study deviation, late-pilot/direct-upgrade permission or mixed root containing a low-fee pilot defeats the stated menu result | Pending scoped B |
| PJ.COUNT and controls | A.J.5; realized root counts, frozen procedure, fixed withdrawal | Counts are undiscounted; certain qualification and one further study matter; no claim of equal spending or universal equality at the cutoff | Pending scoped B |
| PJ.D — differentiation cutoff | A.J.6–7; rational uniform inequalities and derivative sign | Another study/entry support on the interval, or an unpriced continuation at equality, defeats the correspondence; no global extension beyond the interval | Pending scoped B |
| PJ.H — concentration consequence | A.J.6; equal-share and monopoly history identity | No monotone claim within the restored interval or causal interpretation of observed concentration alone | Pending scoped B |
| Bounded institutional mapping | README §8; immutable packets and source-specific denominators | No joined three-cohort, billing or competitor data; no causal calibration or imported contract terms | Pending scoped C after B as applicable |

## Integrity, changed-file hashes and LOC

After removing only the new P3.J insertion, the entire signed manuscript block from §1 through A.COST is recovered byte-for-byte: **64,516 bytes**, SHA-256 `abfe46944f7c7c3cf54168d3d6ebaff634600bb1f9b748cbaad4bbd97a67233d`. This includes signed P3.6. The entire old proof file, including A.TAKEOFF, remains a literal **101,799-byte prefix**, SHA-256 `59c8741a84c3b36a7ab04470a4a364c4847425f5e6d27e673d9032fa58a772bc`. Old claim/gate records and source disposition are unchanged. The three verifier hashes below match the input base. The earlier handoff is preserved in full after the historical marker below.

| Changed research file | Physical LOC | SHA-256 |
| --- | ---: | --- |
| `README.md` | 665 | `118ad6d8e95ecb97659fc5f8504d87fcff02333386cf2cc0cf2042abaec02a35` |
| `PROOFS.md` | 951 | `b3dbfd365d09e4e1f35b9fd66c08afb8adb9d198865d61a5211c879847ff240f` |
| `verify_p3_journal.py` | 112 | `4dd850793ca2fe5ad8a9b723eb6149db8fb41f09cc3a6675aa77d94c27c027c6` |

`LANE3_HANDOFF.md` is the fourth changed file. Its full-file LOC and SHA-256 are recorded externally after this content is finalized; embedding its own full hash here would be self-referential. The root manifest is deliberately unchanged, so its prior hashes for these edited files are historical until Lane 4 performs an authorized reconciliation.

## Exact verification record

Commands ran with assertions enabled and isolated Python mode (`-IB`), a two-second subprocess limit per verifier, and monotonic integer-nanosecond timing. The new verifier imports only Fraction; AST inspection found no float/complex literal. It checks declared formulas and interval bounds rather than searching policies, equilibrium supports or parameter grids. The first 110-line development check passed; the final 112-line file adds the explicitly requested concentration identity and is the version recorded below. The author team's separate fixed-endpoint Fraction arithmetic was derivation support, not a solver, oracle or sweep. **Zero solver runs, zero oracle invocations, zero NumPy runs/sweeps.**

| Verifier | Physical LOC | Observed seconds | Exit | SHA-256 |
| --- | ---: | ---: | ---: | --- |
| `verify_p35_dormancy.py` | 208 | 0.022886742 | 0 | `1aac8471752a0d8ce231eadd5ac4bcb0edd3ed4b3c5fc1198f47fdad6ac5f2ff` |
| `verify_p36_duopoly.py` | 94 | 0.017335474 | 0 | `f0b0d573cad97c9b1ab65a4b7954a948189d4799d31e4cb692bc357b892fe428` |
| `verify_a_takeoff.py` | 101 | 0.028472300 | 0 | `0b802a0ac76a4fe1346f855d63b91e52d69a85e55ddea489efb6a4b3f9abb6dd` |
| `verify_p3_journal.py` | 112 | 0.020563669 | 0 | `4dd850793ca2fe5ad8a9b723eb6149db8fb41f09cc3a6675aa77d94c27c027c6` |

The core checker's printed `Gate B remains OPEN` is an immutable historical author-checkpoint string. The independent `cdbc497` sign-off governs its current status. The new checker explicitly reports that scoped Gate B+C is pending. A passing checker is neither empirical validation nor independent certification.

### `verify_p35_dormancy.py`

Command: `python -IB research/recursive_firm/verify_p35_dormancy.py`

```text
PASS P35.T/D/F/R/RD/O/S; B1-B7 counterexamples; B8 fixed-rival boundary
1215/119; 382/119 -> -213/119; first-loss recursion=1/4; loan exit verified
Exact rational identities only; zero solvers/NumPy; Gate B remains OPEN
PASS minor B1: path_probability=1/8; live_only_cash=0; physical_invoice_cash=-1; reserved_cash=0
PASS minor B3: random_clock_premium=1/4; date1_premium=1/4; failure_times=2,3
PASS minor B7: useful_probability=3/8->1/8; prepaid_margin=7/11->-1/3
```

### `verify_p36_duopoly.py`

Command: `python -IB research/recursive_firm/verify_p36_duopoly.py`

```text
PASS: high-cost roots (P,S), (S,P), p=1/21; low cost (S,S); high capture (P,P).
Gain pairs: (1/16,-5/4) (-35/32,-23/32) (1/16,7/64)
```

### `verify_a_takeoff.py`

Command: `python -IB research/recursive_firm/verify_a_takeoff.py`

```text
PASS Ext-1 | fixed stop 3 | fresh minimum 2/7 | fee-adjusted minimum 2/5
At fresh access 1/3: limiting prepaid margin 1/7, speed 1/6
```

### `verify_p3_journal.py`

Command: `python -IB research/recursive_firm/verify_p3_journal.py`

```text
PASS P3.J: Bertrand best responses; high pure/mixed roots; low unique SS.
PASS P3.J: two-study histories; frozen procedure; held-fixed withdrawal.
PASS P3.J: unique local differentiation cutoff; uniform bounds; concentration identity.
High gains: (Fraction(581, 360000), Fraction(-197, 2250)) mix: 581/32101 Low gains: (Fraction(-7309, 90000), Fraction(-7421, 90000))
Restored gains: (Fraction(1377586241, 135893960000), Fraction(-64353247, 849337250)) mix: 72504539/614426619
Pending independent scoped Gate B+C; no solver, oracle, NumPy or float arithmetic.
```


## Publication protocol and real blockers

No analytical or access blocker was found in the specified scope. The result is review-ready within its stated institution; independent scoped Gate B+C, novelty and causal identification remain open scientific work. Before moving the isolated ref, require the four-path allowlist, exact parent/base and protected-tree integrity; update only `refs/heads/lane3/p3-journal-gate-c` by a non-forced leased fast-forward. Read back its exact commit, verify changed blobs against these local bytes, verify all other tree entries including the six evidence packets are unchanged, and read back main without updating it. The external publication receipt records the observed result. No Wave 5 merge or main push is authorized.

## Preserved historical Lane 3 handoff at the exact base

Everything below is the prior handoff verbatim. Its old requested actions, gates and runtime values are historical provenance; the current Wave 5 scope and independent sign-offs above govern this revision.

---

# Paper 3 — Lane 3 promotion, independent extension audit and Lane 4 handoff

## Current promotion and scope

**Branch:** `lane3/p3-promote-extensions`, created directly from `main` at **`cdbc497075b50867a93e7911fb27cded87b6275d`**. **Pinned extension source:** `2553560e4b947e77c34b848a27fb265f9bd8583f` on `ext/p3-frontier-extensions`; that tournament's analytical base was `3f7b435`. Both remote refs were resolved before editing and all remote branches were fetched. Source modules were promoted individually; no source branch was bulk-merged.

**Ownership:** root coordinates Lane 3 and publication. Root alone writes the canonical manuscript, proof appendix, scoped extension record and this handoff, and copies the two promoted verifiers. One disjoint supporting writer routes the two notes and their verifiers. Two further supporting agents audit and draft the promoted results outside the repository; their reviews are author-side QA, not independent Gate B acceptance. One writer per file is maintained.

| Scope | Current gate and disposition |
| --- | --- |
| Restricted core **P3.1–P3.5 + A.COST** | **GATE B CLOSED (cdbc497)**. The independent report at that commit accepts the author text at `3f7b435`; every settled statement, proof and parameter boundary remains unchanged. Historical restricted Gate A closure is preserved. |
| Newly promoted **P3.6 + A.TAKEOFF** | **READY FOR SCOPED GATE B EXTENSION AUDIT**, to be reviewed independently by **Astra 6.2**. The scoped analytical integration and source disposition are complete; no extension Gate B pass is claimed. |
| Ext-4 and Ext-3 | Routed analytical notes. Neither inherits the closed core's Gate B verdict; neither is promoted into Paper 3 main text. |
| Empirical scope | **Gate C remains pending.** All extension parameters remain unestimated; no archived evidence packet is edited or used as a calibration. |

[Current extension record](EXTENSION_GATE_RECORD.json) · [Canonical manuscript](README.md) · [Proofs](PROOFS.md) · [Independent core sign-off](../../reviews/recursive_firm_referee.md#p3-final-gate-b).

This current scope supersedes the stale author-checkpoint gate wording in the historical handoff reproduced below and in the preserved `GATE_A_RECORD.json`. It changes no other lane's status. The core verifier's inherited stdout still says “Gate B remains OPEN”; that is a source-preserved author checkpoint, not the current independent verdict. No solver run, oracle invocation, NumPy sweep, schedule change, main update or root-manifest update is part of this promotion.

## Disposition and results carried forward

| Tournament module | Sole current destination | Result and retained boundary |
| --- | --- | --- |
| Ext-2 | [P3.6 main text](README.md#p36-recursive-duopoly), [A.6.DUOPOLY proof](PROOFS.md#a6-duopoly), [exact verifier](verify_p36_duopoly.py) | Common inquiry cost `5 -> 4` changes gains `(1/16, -5/4) -> (-35/32, -23/32)` and removes recursive pilots in every SPE. High-cost pure recursion and low-cost dormancy each buy two studies, with different composition. Freezing the procedure removes the high-cost pilot; fixing the rival's old withdrawal policy restores the low-cost gain `17/16`. Capture shares remain exogenous; no full demand microfoundation. |
| Ext-1 | [A.TAKEOFF](PROOFS.md#a-takeoff), short pointer under P3.5b, [exact verifier](verify_a_takeoff.py) | The discounted-prefix stopping solution prices first losses and later gains. Fourfold technical cost reduction still gives a strict stop at stage `n=3`, after completion of stages `0,1,2`. The attained fresh-access floor is `2/7` per residual draw, rising to `2/5` at the specified supplier fee. B1 cancellation versus surviving-invoice timing remains explicit. |
| Ext-4 | [Workstream K lead analytical note](../workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md), [exact verifier](../workstream_k/verify_lab_operator.py) | Peer-release access after withholding determines the rebate. With high rivalry and rebates barred, captive-pilot necessity survives mixing. With intermediate rivalry, the independent mixed-participation value `71/72` exceeds the pilot value `1/2`; the general structure comparison remains conditional on pure continuations. |
| Ext-3 | [Standalone firm-boundaries note](notes/INCOMPLETE_CONTRACTS_OWNERSHIP.md), [exact verifier](notes/verify_incomplete_contracts.py) | Early-outsourcing cutoff `8/15` versus terminal cutoff `1/2`, with explicit enforceable-rights and two-epoch restrictions. Complete enforceability restores value `9/2` under either title. Note-local IDs `IC.1–IC.2` avoid collisions with core P3.1–P3.2. This scoped note is not a fourth canonical paper. |

**Count and denominator discipline.** P3.6's two-study comparison is undiscounted and compares high-cost pure equilibria with low-cost dormancy. The high-cost mixed equilibrium remains separately reported: pilot probability `1/21`, expected pilot starts `2/21`, improved follow-ons `40/441`. A.COST retains its objective-weighted counts; study timing and total spending need not be invariant. A.TAKEOFF's fresh access is conditional on an aged-source miss, while Workstream K sums mutually exclusive routed contributions per common draw. Neither is an annual customer count, a selected-record frequency or the other's sampling law.

## Verification actually performed

Each verifier was run **once**, sequentially in a fresh process with assertions enabled, isolated mode and bytecode disabled, using the exact interpreter and command recorded in `EXTENSION_GATE_RECORD.json`. Each had a two-second timeout. Runtime is the integer monotonic elapsed time around process launch and exit, including interpreter startup. The runtime measurements are execution evidence; the rational witness values are synthetic normalized quantities.

Interpreter: `3.12.14 (main, Aug 25 2026, 14:00:49) [Clang 22.1.3 ]`.

| Verifier | Physical LOC | Exit code | Runtime (ns) | Runtime (seconds) |
| --- | ---: | ---: | ---: | ---: |
| `research/recursive_firm/verify_p35_dormancy.py` | 208 | 0 | 22,327,203 | 0.022327203 |
| `research/recursive_firm/verify_p36_duopoly.py` | 94 | 0 | 29,462,881 | 0.029462881 |
| `research/recursive_firm/verify_a_takeoff.py` | 101 | 0 | 18,938,566 | 0.018938566 |
| `research/workstream_k/verify_lab_operator.py` | 95 | 0 | 17,998,542 | 0.017998542 |
| `research/recursive_firm/notes/verify_incomplete_contracts.py` | 113 | 0 | 17,673,618 | 0.017673618 |

Every file imports only `from fractions import Fraction as F`. Static AST inspection found **zero float or complex literals** in all five verifiers. All four imported scripts are byte-identical to their pinned source scripts; the 208-line core script is byte-identical to `cdbc497`. Historical Ext-N docstrings and stdout labels are preserved deliberately. No source script was edited to change a label or reported gate.

Commands, relative to the repository root (the actual absolute Python executable is in the scoped record):

```bash
python -I -B research/recursive_firm/verify_p35_dormancy.py
python -I -B research/recursive_firm/verify_p36_duopoly.py
python -I -B research/recursive_firm/verify_a_takeoff.py
python -I -B research/workstream_k/verify_lab_operator.py
python -I -B research/recursive_firm/notes/verify_incomplete_contracts.py
```

The exact stdout, empty stderr, return codes, source identities, hashes, line counts and integer runtimes are in the scoped JSON record. The checks verify finite identities and witness incentives; the manuscript proofs establish the general correspondences and stopping claims. Neither supplies empirical identification, priority clearance or an independent extension Gate B verdict.

## Closed-core and file-boundary preservation

The core body of `README.md`, from §1 through the end of A.COST, is byte-identical to the base after removing only the new A.TAKEOFF pointer and P3.6 insertion. Its SHA-256 is `bec3855b46f453a31a68af4b2c6510e6352d63ac4d28d4b190ce4393fd2dec7b`. Metadata and new contribution-grade rows are outside that protected body. All **67,261 original bytes** of `PROOFS.md` are an exact prefix of the promoted appendix; the prefix SHA-256 remains `3fb5b2bf9c1a89f84f2f6117ce74898861bb29b5810887719536a1e426913c49`. New A.6.DUOPOLY and A.TAKEOFF are appended. The original core claim/gate record and source disposition remain unchanged.

All other tracked paths outside the three changed Markdown files are unchanged; seven additional files are confined to the destinations in this handoff. In particular, Papers 1–2, `reviews/`, frozen solver archives, root governance, shared CANON/state/manifest and archived evidence remain unchanged. The following independently recomputed hashes permit direct readback of the protected records:

| Unchanged file | SHA-256 |
| --- | --- |
| `AGENTS.md` | `5d55c8c6ed640f982fb7a9bb74e20d84095c1595c131f80fb61681c81fdde4e4` |
| `THEORY_PHASE.md` | `4130b15e41d1b22997ee01655740d3531352944c6b31693e9a8602d816814357` |
| `HANDOFF.md` | `b53b70e7d26f297390febbba170abeab3c85448fe074e761e43691cea1528753` |
| `Robotics_Economics_Research_Charter.md` | `49b4d7476dbed059a677db26eda6d5896c9634b36e098536e9ae3c0d47841fec` |
| `artifact_manifest.json` | `1fd6201367e997c0cf414ef57935d8a23f623954a281b40f349ac28f89aa3a36` |
| `research/portfolio/CANON.md` | `6422df9db7b06582f3cd03784900203463340de151450dc78427a6df9c5705e7` |
| `research/portfolio/state.json` | `ffeb0a71525f2f0e2d2fc95f66f83166382a1e4f440309570e1ade32407b0918` |
| `research/recursive_firm/GATE_A_RECORD.json` | `dda8c757bf76ec2ac290a82e2bede8cd0da0351510a6cea47cc2ab1e3472fc3f` |
| `research/recursive_firm/SOURCE_DISPOSITION.md` | `005d1d2bd6c1e90df981ce1c1091d720a3889b18c9092f0b80624b4f54841add` |
| `research/recursive_firm/operational_anchor_robin.json` | `0567cc2aeb3005168d539d5d98c287b1321303f506034a0b9c8acbe4b6d649c0` |
| `research/portfolio/empirical_target_symbotic.json` | `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958` |
| `FRONTIER_ROBOTICS_MODELS_RESEARCH_MODULE.md` | `484085af01a63ea70fa5eb793d9a5d132e22bbe53627a32bd8d01fc0ce4ea3b9` |
| `reviews/recursive_firm_referee.md` | `9e5300e98c2da601a1c88e0dedfe39bcf85ad2e3a8149941aefd403eae163a81` |
| `reviews/recursive_firm_response.md` | `2c336b77287a9e01ee50316e6ace74a6d8a25941eb0a75b3225b1eabede197a8` |
| `research/recursive_firm/verify_p35_dormancy.py` | `1aac8471752a0d8ce231eadd5ac4bcb0edd3ed4b3c5fc1198f47fdad6ac5f2ff` |

## Exact CANON and shared-ledger deltas for Lane 4

The following is a concrete incorporation packet for **Lane 4**. None of these shared files was edited here. Preserve all core claim statements, prior-art limits and other-paper statuses. The immutable source for each extension row is `2553560e4b947e77c34b848a27fb265f9bd8583f`.

### 1. Paper 3 gate row and strategic boundary

Use this gate text in the existing Paper 3 row, and carry the same scope split into portfolio state/CLAIMS and later manifest metadata:

> **Restricted P3.1–P3.5 + A.COST: GATE B CLOSED (cdbc497). Newly promoted P3.6 + A.TAKEOFF: READY FOR SCOPED GATE B EXTENSION AUDIT. Gate C pending. The extensions do not inherit the core's independent acceptance. Ext-4 is routed to Workstream K; Ext-3 is a standalone scoped note.**

Replace unqualified Paper 3 “B pending/open” summaries with that scoped statement. Preserve historical Gate A closure and the major/minor referee records as provenance. Link the core verdict to `reviews/recursive_firm_referee.md#p3-final-gate-b` and the extension status to `research/recursive_firm/EXTENSION_GATE_RECORD.json`.

Use this exact strategic-boundary wording wherever the old aggregate description could imply that the new finite game solves the entire economy:

> **The restricted core's fixed-rival results remain unchanged. P3.6 separately solves a specified finite duopoly continuation game with responding conventional entry; the broader globally reoptimized recursive economy remains unsolved. A.TAKEOFF solves an optional single-firm sequence under its stated billing, opportunity and affordability menu, without changing P3.5b's independent date-one opportunity.**

The earlier interface correction remains required: the four pillars are connected by an explicit interface table, not identified by a common empirical coefficient or closed as a unified competitive economy. Do not broaden the closed core while adding the extensions.

### 2. Add these source-disposition and claim rows

| Source at `2553560` | Destination / owner | Exact claim and boundary to carry |
| --- | --- | --- |
| `research/recursive_firm/extensions/EXT2_RECURSIVE_DUOPOLY.md` | Paper 3 main `P3.6`; `PROOFS.md` A.6.DUOPOLY | **Recursive duopoly and study composition.** In a specified prepaid two-firm game with public procedure certification and exogenous monopoly–duopoly capture shares, a common inquiry-cost reduction from 5 to 4 makes conventional entry credible and eliminates recursive pilots in every SPE. High-cost pure recursion and low-cost dormancy each use two paid studies, with different composition. Freezing the procedure removes the high-cost pilot; holding the rival's old withdrawal policy fixed restores a low-cost gain of 17/16. **READY FOR SCOPED GATE B EXTENSION AUDIT**; synthetic witnesses, full demand microfoundation and empirical identification remain open. |
| `research/recursive_firm/extensions/EXT1_TAKEOFF_VS_STALL.md` | Paper 3 appendix `A.TAKEOFF`; `PROOFS.md#a-takeoff` | **Optimal recursive depth, calendar speed and fresh-cohort fuel.** Affordable sequential inquiry with retained procedures and contract-specific billing admits a discounted-prefix stopping solution. The exact prepaid witness stops at n=3 despite fourfold technical cost reduction; fresh access per residual draw of 2/7, or 2/5 at the stated supplier fee, sustains every finite generation under the seed and cost-retention assumptions. Preserve cancellation versus surviving-invoice cash states and distinguish unlimited depth from positive calendar speed. **READY FOR SCOPED GATE B EXTENSION AUDIT**; empirical parameters remain null. |
| `research/recursive_firm/extensions/EXT4_LAB_OPERATOR_SPLIT.md` | `research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md` — Workstream K lead analytical note | One-lab/multiple-fleet evidence procurement. Preserve the peer-release withholding option, minimum rebate, prepaid cash constraint and pure-versus-mixed participation distinction. High-rivalry captive-pilot necessity with rebates barred survives mixing; intermediate-rivalry mixed participation can favor independence. Outside Paper 3 main-text promotion; no independent Gate B or empirical certification. |
| `research/recursive_firm/extensions/EXT3_INCOMPLETE_CONTRACTS.md` | `research/recursive_firm/notes/INCOMPLETE_CONTRACTS_OWNERSHIP.md` — standalone firm-boundaries note | Park the two-epoch incomplete-contracts result under IC.1–IC.2. Preserve the 8/15 early-outsourcing and 1/2 terminal cutoffs and their enforceable-rights restrictions. This is a scoped note, not a fourth canonical paper or a modification of settled P3.4. No independent Gate B or empirical certification. |

### 3. Reproduction rows

Retain the existing P3 core reproduction source and replace its obsolete 87/172-line description with **208 physical lines, unchanged and passing**. Add these four distinct reproduction rows; do not claim the witness scripts prove all-history or all-parameter statements:

| Owning claim | Reproduction file | Exact source relationship / scope |
| --- | --- | --- |
| P3.6 | `research/recursive_firm/verify_p36_duopoly.py` | 94 lines; source-byte-identical `verify_ext2.py`; Fraction witnesses, terminal deviations, root signs, mixing and controls; exit 0 |
| A.TAKEOFF | `research/recursive_firm/verify_a_takeoff.py` | 101 lines; source-byte-identical `verify_ext1.py`; Fraction stopping, first-loss, timing and fresh-fuel witnesses; exit 0 |
| Workstream K lab/operator note | `research/workstream_k/verify_lab_operator.py` | 95 lines; source-byte-identical `verify_ext4.py`; Fraction procurement, rents, pilot and mixed-supply witnesses; exit 0 |
| Standalone IC.1–IC.2 | `research/recursive_firm/notes/verify_incomplete_contracts.py` | 113 lines; source-byte-identical `verify_ext3.py`; Fraction cutoffs, bargaining, payer prefixes and complete-implementation witnesses; exit 0 |

### 4. Shared notation additions

These are explicit translations for joint summaries; preserve the local symbols and all existing P1/P2 mathematics.

| Owner and local symbols | Cross-paper notation | Meaning / collision boundary |
| --- | --- | --- |
| P3.6: $c,\Delta c,c-\Delta c$ | $c_{\rm AI},\Delta c_{\rm proc},c_{\rm AI}-\Delta c_{\rm proc}$ | Common inquiry cash fee, procedure-induced saving and successor fee; economic setup $C_0$ can include noncash opportunity cost |
| P3.6: $q,\theta_M,\theta_D,I_B$ | $p^{\rm pilot}_{\rm qual}=\lambda_{\rm ev}e_{{\rm rec},0},\theta_{\rm cap}^{M},\theta_{\rm cap}^{D},I^{\rm fund}_{i,1}$ | Joint pilot qualification, exogenous capture and dated funding indicator; $q_t$ remains execution policy |
| P3.6: $b,t,x,y,p$ | $b_{\rm std},t_{\rm cert},D_{\rm pilot\mid skip},D_{\rm pilot\mid pilot},p_{\rm pilot}$ | Conventional gross payoff, monetary certification disadvantage, signed pilot gains and mixing; local $x,y,t$ are not state/output/time |
| A.TAKEOFF: $\kappa,r,x,p_f,P$ | $\kappa_{\rm proc},r_{\rm ev}=\eta^{\gamma_{\rm ev}},x_{\rm fresh},p_{\rm adm\mid fresh},P_{\rm fresh}$ | Cost and donor-hazard retention, fresh access per residual draw, admitted-record yield and live-record fee; qualification yield remains separate |
| A.TAKEOFF: $q_n,u_n,D,H_n,V$ | Discounted advance/retry weights; local geometric denominator, captured expected stake and slot opportunity cost | Distinct from execution $q_t$, evidence $D_t$, capacities $H_t$ and firm value; generations count qualifications, not attempts |
| Standalone IC: $\omega,\underline\omega,\omega^*,\widehat\omega,\alpha,r$ | $\omega_{\rm unk},\omega_{\rm cod},\omega^*_{\rm last},\omega^*_{\rm early},\alpha_{\rm Nash},r_{\rm cod}=q_{\rm adm}\omega_{\rm unk}$ | Uncontractible masses, two governance cutoffs, bargaining weight and codification probability; post-codification mass is not a cutoff |
| Workstream K: $q,q_P,j,k,\sigma,\alpha$ | $\lambda_{\rm ev}^{\rm site},\lambda_{\rm ev}^{\rm pilot},I_{\rm pilot},k_{\rm fleet},\sigma_{\rm leak},\alpha_{\rm route}$ | Post-gate rates per common routed draw, pilot indicator, fleet count, rivalry incidence and routing weight; do not reuse P3.3's joint probability $j$ or IC's bargaining weight |
| Workstream K: $r,\bar r,P_j(k),O_j(k),K(x)$ | $r_{\rm slot},\bar r_{\rm slot},\Pi^{\rm lab}_{j,k},\Pi^{\rm ops}_{j,k},K_a(\lambda_{\rm ev})$ | Prepaid rebate and ceiling, claimant producer values and discounted arrival weight; cash $B_L$ is measured after actual reserves |

### 5. Workstream K root-module pointer

For Lane 4 to insert into the unchanged `FRONTIER_ROBOTICS_MODELS_RESEARCH_MODULE.md`:

> **Lead analytical note:** [Lab–Operator Vertical Recursion: Who Supplies the Frontier Lab's Next Failure?](../../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md). The note prices an operator's reserved lawful evidence slot against its option to withhold while receiving peer-generated releases. It derives minimum rebates and funded lab/pilot comparisons, with pure-continuation and mixed-participation outcomes kept separate. The [Fraction checker](../../research/workstream_k/verify_lab_operator.py) verifies exact synthetic witnesses. Actual rates, contract terms, cash, rents and successor effects remain unidentified.

**Insertion-path translation:** the links above resolve from this handoff. In the root Workstream K module use the exact targets `research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md` and `research/workstream_k/verify_lab_operator.py`, respectively.

### 6. Empirical nulls, priorities and next independent audit

Keep every archived Robin/Symbotic entry unchanged. Robin's 22 parameter entries, higher-layer outcomes and source hash remain null; the separate Symbotic record supplies no extension estimates. P1 retains financing, contracting and procurement foundations. P2 retains release, deployment/design and fixed-deadline learning. No priority clearance follows from renamed propositions, analytical witnesses or source citations.

The scoped Astra 6.2 audit should test P3.6's all-history entry/inquiry incentives and boundary correspondence, the common-input and capture assumptions, both isolation controls and the undiscounted count comparison. For A.TAKEOFF it should test the prefix supremum, the complete negative tail at n=3, attainment of the fresh-access minimum, its seed/cost-retention restrictions and the B1 pending-bill boundary. Author-side audits found no defeating gap within the stated menus, but do not close Gate B. Do not reopen settled core statements or execute the frozen solver.

For Workstream K the discriminating observation is whether a donor retains peer-generated release access after withholding its own slot, and whether that access changes its paid rebate or participation. For the standalone IC note the next theoretical deviation is a priced residual-control lease or enforceable preparation proxy, checking which cutoff survives. Actual rates, rights, prices, bargaining power and causal successor effects remain null until independently observed.

## SHA-256 manifest for this promotion

The following hashes were recomputed from final working-file bytes after integration and verifier execution. They cover **every changed or added file other than this handoff itself**. A literal final-byte hash cannot be embedded in its own file without changing the bytes being hashed; AGENTS.md §6 therefore requires that self-reference to remain outside the shared artifact. This handoff's final complete-byte SHA-256 and the containing publication commit are recorded in the external readback receipt and completion report. No stale or normalized hash is presented as its full-file digest.

| Changed / added file | SHA-256 |
| --- | --- |
| `research/recursive_firm/README.md` | `c143d74aafba7810e5c4fe057c5ca0196d57faf6a05116a3e24e391500c285a9` |
| `research/recursive_firm/PROOFS.md` | `59c8741a84c3b36a7ab04470a4a364c4847425f5e6d27e673d9032fa58a772bc` |
| `research/recursive_firm/EXTENSION_GATE_RECORD.json` | `777d22726881839c2452c5f9f28c23d9a8ec3dfe63abd82011eb6341a0f8541d` |
| `research/recursive_firm/verify_p36_duopoly.py` | `f0b0d573cad97c9b1ab65a4b7954a948189d4799d31e4cb692bc357b892fe428` |
| `research/recursive_firm/verify_a_takeoff.py` | `0b802a0ac76a4fe1346f855d63b91e52d69a85e55ddea489efb6a4b3f9abb6dd` |
| `research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md` | `03dee450dba896ccc13d6e3886b12346411201dece4e9e90f6de8f88b0feffb1` |
| `research/workstream_k/verify_lab_operator.py` | `e0c110683839b28ef14764da1ff3005c4d90c3d10999ef4c258a71afe4bb6412` |
| `research/recursive_firm/notes/INCOMPLETE_CONTRACTS_OWNERSHIP.md` | `c15aa7598b8958f270d274255f4f6cbf43532912a1b2a2e4dc79e98af98875a4` |
| `research/recursive_firm/notes/verify_incomplete_contracts.py` | `6504ebccfd9bb8f8d3ef23744f5257afad54dc7320fe7b7aa3737a34e00ec1cb` |

### Pinned tournament-source hashes

These are hashes of the source Git blobs at `2553560e4b947e77c34b848a27fb265f9bd8583f`, not mutable source-branch files. The entire historical source commit remains untouched.

| Source file under `research/recursive_firm/extensions/` | SHA-256 |
| --- | --- |
| `EXT1_TAKEOFF_VS_STALL.md` | `1af4ac27bb993f30f62fa821c127f9ed41700f36171c0527e9135a1ad7411596` |
| `EXT2_RECURSIVE_DUOPOLY.md` | `d41311b1b0d981549252380e3956af4f4d9bb6ede5cf7fa1778d835dee9ac3e3` |
| `EXT3_INCOMPLETE_CONTRACTS.md` | `9fee4db5f8268ae2fa0d4cd97179588999a11f33fe4b2d958c7792a6cd5dfe31` |
| `EXT4_LAB_OPERATOR_SPLIT.md` | `dbd8c5a12f3d61faf206998e208ebf98e13621f2b7b8897c625d54dad662eaf4` |
| `EXTENSION_SYNTHESIS.md` | `2563fa62aacea7afb77c738f6f74bf2b761c8983472ef6ff25f296fbaa688af7` |
| `verify_ext1.py` | `0b802a0ac76a4fe1346f855d63b91e52d69a85e55ddea489efb6a4b3f9abb6dd` |
| `verify_ext2.py` | `f0b0d573cad97c9b1ab65a4b7954a948189d4799d31e4cb692bc357b892fe428` |
| `verify_ext3.py` | `6504ebccfd9bb8f8d3ef23744f5257afad54dc7320fe7b7aa3737a34e00ec1cb` |
| `verify_ext4.py` | `e0c110683839b28ef14764da1ff3005c4d90c3d10999ef4c258a71afe4bb6412` |

## Preserved historical handoff at the branch base

The text below is retained as provenance from `cdbc497`. Its author-checkpoint gate labels, requested next actions, exact test timing and publication notes describe the older revision and are superseded by the current scoped promotion record above. Its existing notation and source links remain available; no historical claim is silently promoted by its inclusion.

<details>
<summary>Historical minor-revision handoff and earlier notation / referee packet</summary>

# Paper 3 — Lane 4, independent referee and operational-anchor handoff

**Owner:** Lane 3; root is the single file writer and coordinating publisher. **Input main and independent minor-revision report:** 8131e74a5bda73c27060c491493fe980e8060642. **Reviewed author revision:** da72b0b5d92f0ecd8d06aa91b115cb332809ad83. Historical analytical edition: 77c36456ba97ae42bb316e6d95dea1176ba88b9b. **Historical recursive source:** af1cabb95772524db1b34dda3b2667a54c203b43. The full independent report was read before editing. Supporting agents performed read-only derivation and criticism; none certifies Gate B.

**Gate B: OPEN — MINOR REVISION READY FOR FINAL RE-REVIEW.** [Response to all B1–B10](../../reviews/recursive_firm_response.md) · [Current claim/gate record](GATE_A_RECORD.json) · [Historical source disposition](SOURCE_DISPOSITION.md). Gate A's prior closure is provenance, not approval of this revision. Gate C remains pending. Milestones only; zero solver/oracle runs, zero NumPy sweeps, no schedule changes.

## Current minor-revision scope

The independent report at 8131e74 records **MINOR REVISION (GATE B OPEN)** and resolves B2, B4, B5, B6, B8, B9 and B10. This patch makes only its three remaining corrections: **B1** contract-specific cash billing, **B3** qualifying-history timing, and **B7** additional-gate probability ordering. [Response addendum](../../reviews/recursive_firm_response.md#addendum--minor-revision-of-b1-b3-and-b7) supplies exact manuscript/proof/checker anchors and output.

The 208-line Fraction checker passed once in 0.021901097 seconds under a two-second timeout. It verifies the B1 supported one-unit cash shortfall, B3 random-failure-clock premium of 1/4 and B7 margin reversal from 7/11 to -1/3. The old 172-line checker body and resolved substantive sections are unchanged. Read-only supporting audit is author-side verification only.

For Lane 4, use **OPEN — MINOR REVISION READY FOR FINAL RE-REVIEW** for the current Paper 3 row; Gate C stays pending. No CANON, root HANDOFF, shared portfolio ledger, Paper 1–2, referee or empirical-packet edit is included here. Current publication coordination uses this scoped handoff and the manifest. The original six-item matrix below is historical major-revision provenance; its broad re-review questions do not reopen the seven resolved objections. The sole current question is whether the three surgical corrections satisfy the remaining independent proof conditions.

Local notation additions are $T_{\rm phys}$ for the physical-arrival billing subdate, $I_E^{\rm contract}$ for the actual contract's cumulative event-billing indicator and $G_{\rm acc}$ for the downstream acceptance/safety/permission event. They preserve the existing cash and full-opportunity denominators; Lane 4 owns any shared-table incorporation.

## A. Notation delta for Lane 4

The shared register remains [CANON.md](../portfolio/CANON.md), owned by Lane 4. **No CANON edit is made in this revision.** The exact proposed changes are in §D below. Papers 1–2, shared portfolio state/CLAIMS, the referee report, Robin source packet and Symbotic–Walmart packet remain unchanged. This scoped ledger supersedes stale Paper 3 summaries for the present revision without changing other lanes' gates.

### Shared objects and collisions

| Symbol / object in this revision | Shared-table relation and units | Collision / exact resolution |
| --- | --- | --- |
| $(x_t,m_t)$ | Economic state and retained procedure; $m_t=\psi_t$ in the existing CANON | P1's $m_j$ is cash-time occupancy. Keep P1 unchanged; use $\psi$ in cross-paper summaries or explicitly label $m^{proc}$ versus $m^{cash\text{-}time}$ |
| $K_t$, $q_t$ | Usable embodied capital and execution policy | $q$ is a policy here; when P2 uses speed/quality $q$, use $q^{exec}$ versus $q^{speed}$ in joint summaries |
| $\mu_t,D_t,R_t$ | Joint beliefs, retained evidence, lawful rights; $R_t$ includes the shared $R^{use}_{s\to j}$ | Evidence $D$ is not demand. Source demand is $D_s$; the MPK example uses $D_{job}$ |
| $H_t,B_t,\mathbf{AR}_t,\mathcal O_t$ | Dated resource capacities, spendable payer cash, due-date receivables, customer obligations | $B$ is always money. Old evidence-allocation $B$ becomes $H^{free}$. Cash and receivables never merge |
| $g_t,\chi_t$ | Organizational arrangement and operating/research phase | $g$ is not an evidence yield; yields use $g_I,g_R$ |
| $\mathcal A,\mathcal K,\mathcal U,o,\mathcal F_t$ | Feasible actions, full controlled transition/observation kernel, successor operator, observation, history filtration | Shared transfer kernel $\mathcal T_{s\to j}$ is a specified component of $\mathcal K$, not the whole production/finance law |
| $\pi,\Pi_i,V_i,r_{i,t},\beta$ | Policy, feasible policy class, claimant value, economic flow, discount factor | Local $\pi_g(a)$ is operating flow under arrangement $g$; it is explicitly different from policy $\pi$. Internal transfers cancel |
| $y^{acc}$, $MPK_r$, $\widehat{MPK}_{r,t}$ | Accepted service, directional physical capital product, state forecast | Neither $MPK_r$ nor its forecast is universally a reward. P3's example substitute is $H_{sub}$, not the hours budget |
| $e_{rec}$; $e_j=e_{{rec},j}$ | Conditional technical successor qualification yield; restricted counterpart to $p^{qual}_{s\to j}$ | Do not substitute observed pick success or source reliability for qualification. P3.5's commercially surviving probability is a different object |
| $\varepsilon_i$, $\lambda_{ev}$, $\lambda_e^{meas}$ | Reducible execution error, useful-record arrival probability, measurement reliability | Replace legacy ambiguous $e_i$ errors with $\varepsilon_i$; old reference yield $e$ with $g_R$. The subscript $e$ on graph parameters is an edge index |
| $\theta$ in P3.5 | Captured fraction of incremental cohort value, dimensionless | P2.5 uses latent design parameter $\theta$. Use $\theta_{cap}$ in cross-paper tables; never transfer the latent-parameter interpretation |
| $\gamma$ in P3.5; $\gamma_i$ in P3.2 | Evidence-starvation elasticity, dimensionless | Any P2 manufacturing curvature with the same glyph remains unchanged; cross-paper alias is $\gamma_{ev}$ |
| $d$, $L_t$, $w$, $s$, $X$ | Settlement lag; remaining cash bridge; operating outlay rate; guaranteed net cash rate; cash beyond bridge | $wd$ is peak working capital (money), not P1's integral cash-time occupancy (money × time). Recomputing $L_t$ prevents charging the initial bridge every generation |

### Proposition-local additions and translations

These local namespaces are explicitly defined in their owning proposition. Their use does not rename a shared object.

| Claim | Symbols introduced / revised | Meaning and translation boundary |
| --- | --- | --- |
| P3.1a | $j,p_j,k_j,G_0,c_j,e_j,S,W_j$ | Program index, current success, current cost/contribution, conditional successor spend/yield, next-cohort stake and program value. $S$ excludes value already in $G_0$ |
| P3.1b | $Z,T,Y_3,\mathcal D_3$ | Source assignment, post-production artifact passage, third-cohort outcome, factorial contrast. In joint tables write $T^{pass}$; this is not the transfer kernel or evidence delay |
| P3.1c | $D_{job},H_{sub},\Delta_a,\mathcal I,Z$ | Demand, qualified substitute, action-value difference, current information and forecast signal; local signal $Z$ is not the cohort treatment |
| P3.2a | $n,a_i,b_i,\alpha_i,v_i,\kappa_i,\gamma_i,a_0,\tau,\nu_i$ | Record count; error-curve scale/offset/exponent; exposure; arrival scale/elasticity; informative audit floor; fixed donor record multiple; record-growth exponent. $\tau$ here is a declared fixed record multiplier, not identified structural reliability |
| P3.2b | $p,u,h_0,h_1,r,H^{free},I^{elig},i,a,y,z,g_I,g_R$ | Reliability, source workload, hour coefficients, incident coefficient, free hours, incident-review cap, incident/reference/other-service hours, evidence and yields. Old source $B\to H^{free}$, $g\to g_I$, $e\to g_R$, $I\to I^{elig}$ |
| P3.2b | $\mathcal H,U,W,V,k(p),K_s,D_s,v_s,c_s,\kappa_u$ | Effective hours and service/recipient/optimized value; effective workload draw; source capacity/demand; unit contribution/cost and workload curvature. Old effective-resource $E\to\mathcal H$ and old curvature $d\to\kappa_u$; $d$ is reserved for settlement lag in P3.5 |
| P3.3a | $Z_i,U_e,\eta_e,M_e,Y_e,\tau_e^{str},\lambda_e^{meas}$ | Latent vertex, structural sign, measurement sign, stable pair relation, reading and the two reliabilities. Their product is identified only where the observation law identifies that product; repeats alone do not identify every structural parameter |
| P3.3b | $U,T,p_U,p_T,j,G_A,c_A,V_0,V_S,V_R$ | Novelty/transfer events, marginals/joint probability, benefit/cost and unaudited/source/recipient option values. Use $U^{nov},T^{tr}$ if crossing namespaces; $j=\Pr(U\cap T)$ is not a product without independence |
| P3.3c–d | $\ell,p_\ell(y),b_y,w_y,p_1,p_2,z$ | Hidden convention, roster/admission/retention masses, lane success probabilities and generating-function dummy. Legacy hidden $m\to\ell$; local PGF $z$ is formal, not validated evidence |
| P3.4a | $I,P,C_{in},C_{out},v_I,v_P,W_g,Q_g,U_g,r_g(a),\mathcal B_g,\mathcal T_g$ | Internal/partner arrangements, switch costs, mature flows/values, stay and full switching values, portability chance and Bellman operators. Operator $\mathcal T_g$ is not cross-firm transfer $\mathcal T_{s\to j}$ |
| P3.4b | $G_S,d_I,d_P,\rho,\zeta,\zeta^*$ | Captured speed stake, two qualification lags, frontier survival, discounted persistence and its fixed-pair peak. Legacy $w\to G_S$, $x\to\zeta$; $x$ is reserved for the economic state |
| P3.5a | $c,h,v_{op},G,f,\lambda_{ev},\delta_{obs},a,H_G,C,R_{rec},\Delta_{rec},\lambda_*$ | Direct cash outlay, shared hours, their present opportunity price, incremental cohort stake, unresolved-case index, arrival, preacceptance hazard, $a=\beta(1-\delta_{obs})$, receipt ceiling, economic cost, expected receipt, margin and arrival threshold. Bare $\lambda$ and $\Delta$ are local abbreviations |
| P3.5 | $T,\sigma_k,\mathsf s_k,J(\pi),N^*,I_t^{rec},\mathcal D$ | Evidence delay, initiation times, initiation economic state, incremental policy value, optimal weighted attempt count, successor inquiry and invariant dormant set. In joint summaries use $T_{ev}$ for delay; $\mathsf s_k=(x,m)$ avoids reusing evidence $z$ |
| P3.5 | $O_t(u),A_t(u),L_t,t_{fund},M,Y_n,L_{cycle},q_\beta,V_{regen}$ | Mandatory outlays, certain collections, peak cash deficit, sufficient financing-wait bound, refill periods, settled receipt, cycle time, discounted renewal factor and constructed policy value. $A_t$ collections is not A.COST intercept $A_\sigma$ |
| P3.5 | $p^{qual}_{commercial},z_{op},\eta,n_{stop},\bar G,S_{obs}(T)$ | Commercially surviving qualification probability, operating-profitability shifter, remaining-error factor, no-renewal stopping depth, stake bound and survival function. Profitability shifter $z_{op}$ replaces ambiguous evidence $z$ |
| P3.A.COST | $c,\sigma,A_\sigma,N_\sigma,n_{it},d_t^{obj},\mathcal C$ | Common per-attempt surcharge, complete contingent policy, cost-independent intercept, objective-weighted count, dated attempts, nonnegative objective weights and common-feasibility interval. Same direct-charge meaning as P3.5 only when that restricted cost accounts for the same resource |
| P3.A.COST | $A_i(h),N_i(h),A_i(h,a),N_i(h,a),S_1,S_2,x,y,v_1,v_2$ | Conditional continuation intercept/count and current-deviation variants; fixed matrix-game supports, mixes and values. Local history $h$ is not P3.5 hours; local mixes $x,y$ are not the economic state or accepted service |
| P35.T | $C_0,C_E,C_F;c_0,c_E,c_F;D_a,K_a,K_\beta$ | Economic setup/event/flow commitments versus actual cash portions; live-draw and live-arrival discount sums. P35.3 is prepaid only |
| P35.D | $\mathcal M,\bar c,q_{\rm ref},q_{\rm pert},U,r_{\rm op},\ell$ | Saved procedure archive, preparation-cost ceiling, reference/perturbation fees, paid-active potential, ordinary flow and known-error loss. One instrumented/pending cohort; ordinary core initially viable |
| P3.5b | $\Delta_0,e_0,m^+,m_0,W_1,\Delta W_1,\mathcal A_0$ | Current standalone margin, qualification event probability, acquired versus frozen procedure, next-inquiry value and full start advantage |
| P35.RD | $\tau,Q,X_\tau^I,X_\tau^O,m_Q,\Delta_0^{dated}$ | Common next-opportunity date, qualification event, full non-procedure states and separately priced first-cohort flow. Different clocks need full semi-Markov values |
| P31.ID | $A_z,p_z,\nu_z,\nu_1^{AA},M$ | Artifact availability, conditional passage productivity, always-producer stratum and gain bound. Here $M$ is a local outcome bound; P35.F's $M$ remains refill periods |
| P35.O/S | $\Phi,S(k),q_k,n_*,N,b$ | Expected discounted survival at arrival, hazards, candidate generation stop and single-pool exposure/loss bound. $N$ here is job exposure, not A.COST's discounted attempt count |

**Required Lane 4 carry-through:** preserve the existing accepted-service, qualification, rights, three-network and cash-time definitions; incorporate aliases without silently changing P1/P2 mathematics. Route all new successor, scaling, identification and firm-boundary derivations here. Diagnostic portfolio/design work remains P2-owned. New independent monographs on these subjects remain prohibited.

## B. Gate B Referee Brief for an independent author

**Historical major-revision brief; current final re-review scope is B1, B3 and B7 above.** The independent report at b877b19 returned MAJOR REVISION (GATE B OPEN) on 77c3645; the appended 8131e74 report now records MINOR REVISION (GATE B OPEN) on da72b0b. The response memo now answers each B1–B10 with a proof, a narrowed claim or an explicit boundary; author-side checks do not accept those answers for the referee. The author/co-derivation and source-checking agents in this turn cannot count as the independent hostile referee. The referee should read the published commit, this brief, P3's claim record, the proof appendix, and the immutable source dispositions. Use the objection structure of [integrated_firm_referee.md](../../reviews/integrated_firm_referee.md). Do not invoke any solver or treat its availability as an instruction to do so.

### Claims and proof dependencies

| Claim to attack | Proof dependency | Exact retained scope / defeating case |
| --- | --- | --- |
| P3.1 successor value and the three-layer discriminator | A.1; randomized carrier/exclusion assumptions | A change in executor, answers, rights or selected surviving sites can mimic procedure lift. Value-of-information is standard; no generic RL advantage is claimed |
| P3.2 endogenous evidence speed and allocation | A.2 fluid law / concave frontier / interior FOCs | Informative positive reference floors, moving yields, capacity corners and profitable source expansion change the response. Passive starvation and active crowding must not be conflated |
| P3.3 observational equivalence and audit ranking | A.0 induction; A.3 likelihoods and Fréchet bounds | Repeated stable measurements, observable rejection reasons, tagged settlement or an informative asymmetric release can defeat particular equivalences |
| P3.4 integration then delegation / speed hump | A.4 contraction and derivative | Joint labs, reservable slots, informative failure and changing finance add alternatives/states; no optimized-envelope hump is claimed |
| P3.5a / P35.T/D: fixed-technology activation, timing, primitive dormancy and funding | A.5.1–7; exact payment order, active-phase supersolution, cash prefix and renewal | Cheaper reference, parallel routes, delayed setup, changed supplier technology, nonrenewing stakes or nonguaranteed refill can defeat the stated region |
| P3.5b: true two-generation recursion | A.5.8; acquired/frozen next-inquiry technology and dated Bellman comparison | The first loss is profitable only when the priced continuation premium exceeds it; changing clocks and binding cash require the full state comparison |
| P3.A.COST | A.6 common feasible tree and affine payoff / all-history comparisons | Finance-induced menu change, endogenous rival behavior and singular mixed supports invalidate the broader extrapolation |

### Mandatory axis (i): novelty and closest prior art

The shared four-work matrix in CANON remains authoritative. Extend its Paper 3 row using the following verified antecedents; do not declare priority from a title or abstract. Candidate contributions are narrowly P3.1b’s post-production/common-receiver design, P3.2b’s interior source-expansion inequality and P3.3b’s declared audit crossing and sharp dependence bounds. Priority remains unverified. P3.5b adds an actual modelled change in next-inquiry technology, while its Bellman accounting is a restricted formalization. Standard dynamic programming, optional menus, learning, information value, ownership, payback and multi-round tests are not claimed as inventions.

| Primary work / inspected version | What already overlaps | Required referee challenge / reading boundary |
| --- | --- | --- |
| Teece, Pisano & Shuen (1997), [Dynamic Capabilities and Strategic Management](https://doi.org/10.1002/(SICI)1097-0266(199708)18:7%3C509::AID-SMJ882%3E3.0.CO;2-Z) | Organizational processes, assets and paths shaping adaptation and value capture | Does $(x,m)$ add a falsifiable restriction beyond dynamic capabilities? Publisher abstract/bibliography verified here; a complete source reconstruction remains the referee's work |
| Cohen & Levinthal (1990), [Absorptive Capacity](https://josephmahoney.web.illinois.edu/BADM%20545_Spring%202008/Paper/Cohen%20and%20Levinthal%20%281990%29.pdf) | Experience, prior knowledge and productive activity can build the ability to learn | Do the matched carrier and third-cohort comparison isolate something beyond absorptive capacity? Original article inspected; no priority clearance claimed |
| Stiglitz (1987), [Learning to Learn, Localized Learning and Technological Progress](https://www.cambridge.org/core/books/abs/economic-policy-and-technological-performance/learning-to-learn-localized-learning-and-technological-progress/13028124BFC3684156E164B58B4BDFBA) | Learning about how to learn and path/locality dependence | Can the new results be obtained by a standard learning-technology state? Official chapter record/summary verified; full theorem-by-theorem comparison remains open |
| Gittins (1979), [Bandit Processes and Dynamic Allocation Indices](https://aima.cs.berkeley.edu/~russell/classes/cs294/s11/readings/Gittins%3A1979.pdf); Cohn, Ghahramani & Jordan (1996), [Active Learning with Statistical Models](https://www.jair.org/index.php/jair/article/view/10158) | Sequential allocation, stopping and selective experiment/data acquisition | Is P3.5 a standard discounted experimental project with renamed primitives? Separate what is a useful application from what is a new result; identify which endogenous institutional state matters |
| Zelikman et al., [STOP](https://arxiv.org/abs/2310.02304), preprint 2023 / COLM 2024, v3 | Improvement of an improvement scaffold with a fixed base language model | Improving an improver is prior art. Fixed base weights do not nullify this antecedent. Does a supplied sandbox already suffice for the claimed result? |
| Srikanth et al., [AIDE²](https://arxiv.org/html/2609.26457v1), September 2026, v1 | Search over an inner research harness with the outer optimizer/models fixed in the principal run | Its stronger outer-improver test is inconclusive. Do not convert technical-budget gains into commercial return or stronger recursion than the source establishes |
| Luo et al., [Toward Recursive Self-Improvement in Physical AI](https://arxiv.org/html/2610.29677v1), October 2026, v1 | Already discusses payback before obsolescence and controlled successive-improver evaluation | Costly physical recursion and multi-round tests alone cannot establish novelty. The specific cash-prefix/invariance and evidence/crowding result must survive comparison; the source is a proposal/survey |
| Xiao et al., [ENPIRE](https://arxiv.org/html/2606.19980v2), 2026, v2 | Physical policy research through finalized reset, verification and safety interfaces | A competent agent can optimize a technical task inside those supplied interfaces. This is an explicit sufficiency boundary, not evidence that all economic institutions were endogenized |

### Mandatory axis (ii): functional forms and dynamic validity

Attack the geometric/power-law scalar threshold separately from the portable economics. A.5.6 already extends the cash-rich sign to any delay distribution ordered by first-order stochastic dominance with nonincreasing discounted survival. The all-action Bellman supersolution/invariant-set condition does not require a power law. Closed-form $\lambda_*$ does. Test whether changing utility, information acquisition timing, repeated payoff shape or joint uncertainty requires a different threshold/correspondence.

Specific required attacks: can an unprofitable first inquiry unlock a profitable later state; can an old executor create useful evidence; can evidence be banked before committing the cost; is a reserved external slot cheaper; does ordinary learning catch up while the inquiry waits; do direct costs or benefits double-count a receipt; does the cash plan count uncollected receivables; can a sufficiently long failure streak bankrupt the firm; does obsolescence destroy the entire operating core; and does frontier/stake renewal actually occur? Every exit must be included and defeated or remain outside the theorem's stated restriction.

P3.5a holds construction cost and technical yield fixed; its regenerative chain is repeated process R&D. P3.5b separately changes next-inquiry cost or yield through a qualified procedure and prices that continuation against a frozen control. The B3 first-loss value is exactly +1/4. Neither result establishes accelerating or perpetual recursive improvement, and positive expected project value does not prove pathwise self-financing. The proof constructs an operation-funded policy and excludes optimal permanent abandonment in its recurrent positive region; it does not solve the globally optimal cadence or the full strategic economy. A.COST's rival-withdrawal example remains an explicit warning against signing equilibrium responses from fixed-rival derivatives.

### Mandatory axis (iii): when agent-level RSI suffices

Require at least these cases: (1) a self-contained software sandbox where budget, evaluator, data access and deployment rights are supplied; (2) a physical lab with fixed human/reset/verification interfaces whose costs and access are exogenous; (3) a firm whose internal agent fully represents the relevant economic budget and objective, so the agent/firm distinction changes no feasible policy; and (4) equivalent external contracts implementing the same contingent program. A.0's implementation-equivalence lemma prevents an ownership premium by renaming controllers. Identify a concrete economic choice or omitted opportunity cost before insisting on firm-level analysis.

### Referee output and disposition standard

For each objection provide ID, target claim, severity, exact defeating construction or missing assumption, source/proof reference, and required narrowing. Gate B remains OPEN until an independent re-review judges the revision; the existing report is preserved without editing its verdict. Acknowledging an objection that still defeats a retained claim is not resolution. No novelty or empirical pass is recorded by this brief.

## C. Gate C operational anchor proposal — Robin, complementary to Symbotic–Walmart

Lane 4's [Symbotic–Walmart record](../portfolio/empirical_target_symbotic.json) remains the contractual, rights and payment anchor, with **16 explicit nulls**. This turn changes neither its bytes nor its interpretation. It does not establish recursive improvement or estimate a learning transfer effect. Robin is a separate operational source, not a way to fill Symbotic's contractual nulls by analogy.

The [Robin packet](operational_anchor_robin.json) uses Li et al., *Demonstrating Large-Scale Package Manipulation via Learned Metrics of Pick Success*, RSS 2023, [arXiv v2](https://arxiv.org/html/2305.10272v2). The reported logs, failure selection and learned ranking map to evidence, sampling and execution. Malfunctioning suction cups motivate proposed monitoring; a measured wear law is not disclosed. These are author-reported operational facts, not independent replication or a measured inquiry-procedure transition.

The clean next observation is a versioned **sampling/test-selection procedure** carried to a fresh cell under the revised P3.1b design: common or independently crossed receiving procedure/interface, matched executor, evidence budget, rights and evaluator, post-production passage, and all-assigned third-cohort outcomes. An independently assigned common production opportunity and availability assumptions/bounds are needed for a causal conditional-quality claim. This canonical design supersedes interpretation of the unchanged packet’s older proposal. Record all proposed procedures and failures; measure displaced accepted service and dated costs. Distinguish a researcher choosing a sampling rule from an organization learning how to construct better such rules. No outreach, experiment, data access or commercial execution is authorized or performed by this proposal.

All 22 parameter entries remain null, in addition to the two unknown layer outcomes and source-byte hash. Robin is Layer 1 execution evidence only and cannot identify the sign of P3.5. Its missing commitment, expiry, acceptance, collection and ordinary-receipt/pledgeability dates cannot distinguish prepaid from event billing. Predeclared nulls include wear-to-margin elasticity, deliberate-sampling opportunity cost/intensity, appropriable share, lawful reuse rights, cross-cell causal transfer, successor yield, third-cohort lift, MPK, and the cost/cash/lag/hazard/arrival coefficients required by P3.5. Each has an identifying observation in the JSON. Public logs and reported sampling comparisons motivate those observables; they do not fill the nulls. Gate C remains pending after the separate Gate B pass.

## D. Exact CANON and shared-ledger wording proposals for Lane 4

These are handoff instructions, not edits to the shared canon or another lane.

1. Replace the claim that “the four pillars are now formally unified” by: **“The four pillars are connected by an explicit interface table. P3.5a establishes prepaid fixed-technology activation and funding; P3.5b prices a causal two-generation change in next-inquiry technology. Neither identifies a common empirical parameter nor closes a unified competitive economy.”**
2. Update the Paper 3 gate row to **OPEN — MINOR REVISION READY FOR FINAL RE-REVIEW; Gate C pending**. Preserve historical Gate A closure at 77c3645, the major verdict at b877b19 and the minor verdict at 8131e74.
3. Split the P3.5 claim/reproduction row into P3.5a and P3.5b, with P35.T payment timing, P35.D primitive dormant region, and the general stopping/exposure/pledgeability boundaries. The checker is now 208 physical lines, imports only fractions, and ran in 0.021901097 seconds.
4. Grade P3.1b, P3.2b and P3.3b as candidate model-specific/design contributions against the named comparisons in README §7 and the preserved B8 report. Grade the remaining algebra as restricted formalizations, applications or boundaries. No general microeconomic priority is claimed.
5. Preserve P3.4's two-arrangement and fixed-pair limits; partner/joint-lab options must be priced. Preserve fixed rivals for P3.5 and A.COST; no industry-level profit monotonicity or solved competitive recursion follows.
6. Incorporate the notation deltas in §A without changing P1/P2 symbols. Keep P1 contracting/procurement/pledgeability and P2 portfolio/design/fixed-deadline ownership. Robin remains Layer 1 with all 22 parameter nulls; the separate Symbotic packet supplies none of them.
7. Shared portfolio state and CLAIMS still contain input-version statuses. Incorporate this scoped record in Lane 4's next coordinated refresh rather than silently changing them in Lane 3.

<a id="completion-and-next-falsifiable-question"></a>

## E. Re-review map and completion

| Required revision | Objections | Main proof and exact check |
| --- | --- | --- |
| 1. Payment timing | B1 | P35.T, PROOFS A.5.1–2; all three signs, hybrid identity, supplier repricing, post-expiry sign change |
| 2. Primitive dormant region | B2 | P35.D, A.5.3; adaptive fresh-test bound, retained procedure closure, competent external menu, +1/4 reference escape |
| 3. True recursive comparison | B3 | P3.5a/b, A.5.8; frozen control, +1/4 profitable first loss, exact no-rescue boundary, dated/cash extension |
| 4. Portable stopping/funding | B4–B5 | A.5.4–7; equal-mean non-ordering, decomposed/combined witnesses, ordinary-receipt loan and renewal |
| 5. Identification and interfaces | B6–B7, B10 | A.1.2, A.3.5, README interface table; common receiver, availability decomposition/bounds, Fréchet sign flip, explicit empirical nulls |
| 6. Contributions and ownership | B8–B9, B10 | README §1/§7, A.0/A.6 and this §D; graded contributions, binding-constraint agent sufficiency, fixed rivals and lane ownership |

The original major revision changed six requested files plus root HANDOFF and manifest coordination. The current minor patch changes only the seven paths listed in the response addendum, with this scoped handoff and manifest recording publication; no other lane's mathematics, evidence packet or gate is altered. The read-only supporting reviews are author-side checks, not independent Gate B acceptance. No solver, policy search, NumPy sweep, new data collection or historical simulation was run.

Historical major-revision questions (superseded by the three-correction scope above): **Does the primitive dormant set exclude an economically feasible unpriced route under its actual timing/resource premises? Does the common-clock recursive premium survive the stated cash and exposure comparison? Does the revised empirical design identify only what its carrier and availability assumptions support?** A defeating case must narrow the affected claim or repair its proof; it cannot reopen a frozen solver queue.

</details>
