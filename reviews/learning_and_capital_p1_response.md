# Paper 1 Wave 6B — surgical P1.J2 response

**MINOR REVISION READY FOR INDEPENDENT RE-REVIEW**

This is the author's response to **objection J1 (minor, P1.J2)** in the [independent Wave 5 audit](https://github.com/amarmurray/robotics-economics/blob/b1ea19ea3857bda4532d29288dc54cc65515a9f4/reviews/learning_and_capital_referee.md#wave-5-scoped-gate-bc-audit-e3611a3). The objection label J1 concerns procurement wording; it does not reopen financing proposition P1.J1. Final Track C sign-off remains with the independent referee.

## 1. Exact inputs and scope

- Author parent: `e3611a30e0d1699a80893b9278bfbaa3a9bf5853`; branch: `lane1/p1-journal-gate-c`. Its remote head still equaled this parent at session start, and this response file did not exist, so the exact patch had not already been auto-chained.
- Independent report read in full: `b1ea19ea3857bda4532d29288dc54cc65515a9f4:reviews/learning_and_capital_referee.md`; SHA-256 `a9848d7935dd5c464d2f1bfd067bff24fd32b1213b0d3ad8133796dae78b934b`.
- Governance main read at `6b0cef357d463180f2104c6046078b979558c000`. AGENTS, CANON and the three governing evidence packets match their previously inspected bytes; their status labels do not replace the later pinned independent verdict.
- Sole repository writer: the existing Lane 1 author. Read-only support checked the correction and protected boundaries; it supplied no independent gate decision.
- Exactly four changed paths: Paper 1 `README.md` within §5A.2; `PROOFS.md` within A9; `verify_p1_journal.py`; and this new response. PROOFS is a P1.J2 prose/proof file modified in the author parent. The existing handoff is outside this surgical edit scope and remains unchanged.

## 2. Point-by-point response

| Referee item | Author action and exact location | Verification / disposition |
| --- | --- | --- |
| **J1: the cost floor admits dominated bids** | [README §5A.2](../papers/learning_and_capital/README.md#5a2-p1j2--continuous-first-price-procurement-and-disclosure) now says that the model excludes below-cost bids, which abstention weakly dominates. It explicitly denies that the floor eliminates every dominated strategy. [A9.1](../papers/learning_and_capital/PROOFS.md#a91-information-actions-and-valid-distributions) makes the same distinction. | Added `J2.FOCAL-FLOOR-DOMINANCE`, `J2.RIVAL-FLOOR-DOMINANCE` and `J2.RIVAL-DOMINANCE-WITNESS`. Submitted for independent re-review. |
| **J1: preserve public payoffs with the referee's mixed construction** | [README §5A.2](../papers/learning_and_capital/README.md#5a2-p1j2--continuous-first-price-procurement-and-disclosure) and [A9.3, referee public mixed equilibrium](../papers/learning_and_capital/PROOFS.md#referee-public-mixed-equilibrium) give focal bid 2 and rival uniform on `(2,3)`, with all pure and mixed deviations, endpoint probabilities, abstention and the focal tie rule. | Added the exact polynomial, uniform-payoff, rival-indifference and mixed-deviation groups listed below. Public payoffs remain `(1,0)`; no refinement or strategy-uniqueness claim is added. |
| **Financing challenge and P1.J1 cutoff** | Entire README §5A.1, PROOFS A8 and the existing verifier's J1 prefix are byte-identical. The independent report's pass is within the specified sure-setup contract class. | Existing IC/IR, collateral, weak/strict, equal-saving and lottery-envelope checks rerun unchanged. The financing margins remain `-1/6` and `1/12`. |
| **Auction timing, ties and distributional portability** | [A9.2](../papers/learning_and_capital/PROOFS.md#a92-every-deviation-in-the-continuum) and [A9.4–A9.5](../papers/learning_and_capital/PROOFS.md#a94-attempt-choice-negative-cases-and-exact-witness) are byte-identical. Hidden-result CDFs, reserve atom, payoff uniqueness, attempt thresholds and fixed-posterior versus announced-procedure comparisons are unchanged. | Existing groups retain the attempt values `1/4` and `-1/4`, actual equilibrium values `1/4` and `0`, reserve tie and announced-probability counterexample. Alternative tie rules and pooling observable predictors remain boundaries. |
| **Core and archive non-regression** | All README text outside §5A.2 is unchanged. PROOFS before A9 and from A10 onward is unchanged. `verify_paper1_core.py` is unchanged. | Signed P1.1/P1.2/P1.X1/P1.F, peak-cash attainability, the explicitly synthetic `$336` replay and selected `FUNDED_EMBODIED` archive scope remain intact. |
| **Bounded Gate C and journal standing** | Preserve [README §§6.3–6.4](../papers/learning_and_capital/README.md#63-bounded-institutional-grounding-who-can-enforce-who-can-pay-and-who-can-see) and [A10](../papers/learning_and_capital/PROOFS.md#a10-registered-null-inventory-and-identification-records). The pinned independent report passes institutional mappings only and recommends finalizing v1.0 after this correction. | No parameter estimate, causal effect, ownership theorem, audience-choice mechanism or journal-priority claim is added. All 41 structural nulls and source-byte limitations remain. |

### The correction in full

At costs `(1,2)` and reserve 4, focal bid 1 always earns zero, while focal bid 2 always wins against the rival's admissible actions, including a tie at 2, and earns 1. Thus the floor permits a strictly dominated focal action. Rival bid 2 earns zero against every focal action; bid 3 earns at least zero and earns 1 against focal bid 4, so rival bid 2 is weakly dominated. It can still best respond to focal bid 2, which is why the original pure Nash example survives.

For the referee's mixed equilibrium, let focal bid be 2 and rival bid be uniform on `(2,3)`. The focal pure-deviation payoff is

$$\pi_F(x)=\begin{cases}x-1,&1\le x<2,\\1-(x-2)^2,&2\le x\le3,\\0,&3<x\le4.\end{cases}$$

Abstention and rejected bids pay zero. Every value is at most 1, with equality only at 2. Integrating against any mixed deviation preserves this bound. Every admissible rival bid and abstention earns zero against focal bid 2; a rival bid of 2 loses the tie. The uniform distribution is therefore a best reply, with equilibrium payoffs `(1,0)`. This pointwise proof covers the continuum. The verifier's finite witnesses supplement it; they are not a bid-grid proof or solver search.

## 3. Verification actually performed

Both commands ran once with assertions enabled, isolated Python and bytecode writes disabled:

```bash
python -I -B papers/learning_and_capital/verify_paper1_core.py
python -I -B papers/learning_and_capital/verify_p1_journal.py
```

| Verifier | Physical LOC | Assertions / groups | Exit | Wall time including process startup |
| --- | ---: | ---: | ---: | ---: |
| Unchanged `verify_paper1_core.py` | **140** | **217 / 26** | **0** | **34,297,361 ns** |
| Revised `verify_p1_journal.py` | **139** | **111 / 47** | **0** | **18,789,769 ns** |

Actual first-line outputs:

```text
PASS: 217 exact assertions; 26 named groups; zero solver/oracle/NumPy runs.
PASS: 111 exact assertions; 47 named groups; zero solver/oracle/NumPy runs.
```

Each subprocess had a two-second timeout, exited with empty stderr and finished below 2,000,000,000 ns. AST inspection confirms **zero float literals** and the sole import **`fractions.Fraction`** in both checkers. The journal file remains below 150 physical lines. **Zero solver runs, zero oracle invocations, zero NumPy runs/sweeps and zero archive replays.** Script output `PASS` is an arithmetic-check result, not an author-issued scientific gate verdict.

The eight added groups are `J2.PUBLIC-POLYNOMIAL`, `J2.PUBLIC-UNIFORM`, `J2.PUBLIC-RIVAL-INDIFFERENCE`, `J2.FOCAL-FLOOR-DOMINANCE`, `J2.RIVAL-FLOOR-DOMINANCE`, `J2.RIVAL-DOMINANCE-WITNESS`, `J2.PUBLIC-MIXED-DEVIATION` and `J2.PUBLIC-MIXED-INDIFFERENCE`. The polynomial group matches every coefficient of `(x-1)(3-x)` and `1-(x-2)^2`; the prose supplies the sign and full-domain argument. Existing J1 cutoff, lottery, participation and cash certificates are unchanged. The referee's additional collateral and future-receipt probes are retained explanatory boundaries; this revision does not claim to have separately executed those new parameter inputs.

### Content hashes and integrity

| Changed content file | SHA-256 | Physical LOC |
| --- | --- | ---: |
| `papers/learning_and_capital/README.md` | `df6aeff782b451bd8b13a1eb5bbce056c82e6a3e187f61bb5a6404ef3f63f189` | 487 |
| `papers/learning_and_capital/PROOFS.md` | `627aa38b1c17c9ff12cd04b75c720bf79c7df578372b151c7eddd2912d8b485e` | 432 |
| `papers/learning_and_capital/verify_p1_journal.py` | `df49c292369e5891c8f77df830f526760b7008a50ad8c5ea5684e4e24d3bb3a6` | 139 |

This response's exact full-file SHA-256 and final LOC are recorded in the containing commit message and delivery receipt to avoid a recursive self-hash. The containing commit also pins the response blob and exact parent; its SHA and remote readback are external publication receipts.

The unchanged core checker retains SHA-256 `9434a4d7df795edc22dd99dd8f7884c136caafb158bc82603297a5be1e801779`. Fifteen protected full-file hashes and five protected text regions matched the author parent. The unchanged evidence packets also match governance main:

| Evidence packet | Structural nulls | SHA-256 |
| --- | ---: | --- |
| Symbotic–Walmart | 16 | `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958` |
| GreenBox / Exol | 14 | `d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e` |
| West Bengal surgical-robot tender | 11 | `95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70` |

No CANON, manifest, existing referee report, existing core verifier, Paper 2/3 file or JSON packet changes. All six packets remain unchanged. The pre-agreement corporate-accounting boundary, separate GreenBox accounts and the tender's limited official-information exclusion remain intact.

## 4. Review status and publication handoff

The audit at `b1ea19e` independently passes P1.J1 within its contract class and the bounded institutional mappings, while leaving Track C at MINOR REVISION for the P1.J2 wording. This submission claims only **MINOR REVISION READY FOR INDEPENDENT RE-REVIEW**. It accepts the recommendation to finalize v1.0 after independent closure; no further theorem program is dispatched here.

The parent manuscript's empirical section, its Wave 5 handoff and governance CANON retain earlier pending-review labels. Their bytes are deliberately preserved under this assignment. The pinned independent audit establishes the subsequent mapping-only disposition; the coordinator can reconcile shared status after final review. The disposition identifies no causal effect and fills no null. Missing Symbotic source hashes and the previously disclosed first-call tender refetch difficulty remain source-byte limitations.

Publish only to `lane1/p1-journal-gate-c`, with the author parent fixed at `e3611a3` and an expected-head lease. No merge or push to main is authorized or performed. The existing connected GitHub Git-data tools provide publication access; no new credentials or access grant are requested. The final handoff reports the exact remote SHA and file-hash readback. Independent final sign-off is the remaining gate dependency.

## 5. Exploration and alternative methods — non-binding

These are bounded observations for later consideration, not new manuscript claims, a request to reopen v1.0, or authorization to start another workstream.

**1. Alternative proof or weaker assumptions.** A concise way to organize public strategy multiplicity is a payoff-envelope certificate. Fix focal bid `c_R`. Every admissible rival bid or abstention then earns zero; focal optimality requires `(x-c_F) Pr(x_R >= x or rival abstention) <= c_R-c_F` for every higher admissible bid, with ties credited to the focal bidder. The referee's uniform construction satisfies that condition. Such a presentation could cover several rival distributions without a dominance refinement or a claim that equilibrium requires uniform bids. The submitted repair uses the explicit witness and full deviation proof; it does not relax the cost floor, common costs, reserve or tie convention.

**2. Unprompted mechanism or counterexample.** A confidential certificate could hypothetically be accompanied by a milestone release or financing notification that reveals qualification information before prices lock. For an exogenous public posterior `mu` observed after an irrevocable attempt, fixed `g,m_R`, and `E[mu]=p`, the existing payoff formula compares `E[mu g + mu(1-mu)m_R]` with `p g+p(1-p)m_R`; the difference is `-m_R Var(mu)`. This restates the referee's observable-predictor boundary. Whether an actual financing arrangement generates such a signal, and whether the finance benefit offsets it, remains an unproved joint-contracting question. The packets do not identify that link.

**3. Empirical or industry blind spot.** An operational certificate needs a version and scope: model/software revision, embodiment, site configuration, task distribution and acceptance date. A hypothetical update between qualification and funded delivery could change eligibility or payment enforceability even if the document's audience stays fixed. Before modeling an audience choice, seek one joined opportunity with that certificate identity, permitted recipients, change-control or expiry rule, last editable financial bid and lender priority over the eventual invoice. The existing acceptance, milestone and tender-clock mappings motivate these records; they do not establish that such a failure occurred or supply the missing observations.
