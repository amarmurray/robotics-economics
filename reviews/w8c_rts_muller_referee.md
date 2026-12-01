# W8C-3R independent referee report · RTS v Müller

**Verdict: MINOR REVISION.** Hold W8C-3 for RM1–RM4. The candidate correctly identifies mixed production, the absence of formal site acceptance testing (SAT), and three progress payments. The material gap is the contractual benchmark against which a reader might interpret the 1 December trial. The two judgments supply the test windows, equipment boundaries and documentary status needed to close it. This is a bounded Gate C+ documentary review. The evidence does not identify a causal effect or a financial return. [Candidate packet](https://github.com/amarmurray/robotics-economics/blob/51d8dc5e9ead1534f9b526526c0945feac2dba42/research/evidence/rts_muller_packaging_line.json) · [Candidate note](https://github.com/amarmurray/robotics-economics/blob/51d8dc5e9ead1534f9b526526c0945feac2dba42/research/evidence/RTS_MULLER_JUDICIAL_BOUNDARY_NOTE.md)

| Review identity | Verified value |
| --- | --- |
| Reviewer | W8C-3R, independent Astra 6.2 reviewer session, distinct from the W8C-3 author |
| Frozen main and sole candidate parent | `c3c11b47868e3d45391687bfae9c4945ca890fac` · tree `9e9976de87234850289c16031f6e1496e52b23da` · 740 paths |
| Published candidate | `lane4/w8c-rts-muller-judicial-note` at `51d8dc5e9ead1534f9b526526c0945feac2dba42` |
| Original author commit | `e8452ab7a26f846090c371c78d1205c80e9e2de5` · same sole parent and same tree as the publication, `cf380a51bc5af081140e9dfaf49d9c3b8aa12139` · 742 paths |
| Review branch | `review/w8c-3-rts-muller-audit`, based directly on frozen main. The review adds only this file. |

## Objections to close before merge

1. **RM1 — Specify the two tests and their contractual source.** In `original_plan`, its source locators and the note’s commissioning table, give each line’s rate test as **80 packs/min over one hour** and the availability criterion as **95% over 24 hours**. Attribute the account of Test Plan §§2.2.2 and 2.2.4 to Müller, whose submissions the judge accepted in substance. Label both as specifications. In `formation` or `formal_sat` and the appeal paragraph, identify Schedule 6 as the RTS Test Plan in the form agreed in the 29 June emails. The earlier capitalized May wording about performance damages was excluded from Schedule 6. This finding determines the contents of that schedule. Other contractual remedies and any realized damages are separate questions. The two judgments reproduce or describe parts of the plan. Its full standalone attachment has not been verified. [TCC ¶¶90–95, 97–99][TCC] · [UKSC ¶¶15, 19][UKSC]
2. **RM2 — State whose equipment each criterion measures.** Extend `original_plan`, the throughput/fault field locators and the note’s production row. Packs/min measures integrated output, including RTS-supplied equipment and Müller’s free-issue machinery. The availability target concerns the RTS-supplied equipment’s available share of its maximum possible time. The 75% whole-system planning efficiency in ¶20 serves a third purpose. If free-issue capacity was insufficient to test RTS’s scope, the throughput test used the maximum those items permitted. RTS retained its integration and testing obligations subject to the URS and assumptions. Add the conditional comparison in the non-overlap discussion below. The record supplies neither the binding component during the trial nor an attributable pack shortfall. [TCC ¶20, ¶94(iv)–(viii), ¶¶95, 97–99, 128][TCC]
3. **RM3 — Make the December observation ineligible for a SAT score.** In `trial_observed` and the note’s informal-testing row, keep the one six-pack run on Line 1, about 12 hours, about 93–94% production availability at then-current speeds. Explain that neither its equipment population, eligible time, exclusion rules nor achieved packs/min is reconciled to the contractual tests. Thus a rate, a percentage-point performance gap, a near-pass and a pass/fail classification are all unidentified. Keep the November agreement for a future 24-hour trial at 75% speed in `trial_plan`. Later trials and variable-speed pack counts in ¶123 have no demonstrated formal disposition. To reassess would require the applicable full plan, timed counts, an equipment-specific availability log with the same denominator, and a signed disposition. [TCC ¶20, ¶94(viii), ¶¶97–99, 116, 123][TCC]
4. **RM4 — Complete the existing takeover account.** `formal_sat` and the note already give bilateral signature and retention of SAT after Line 1 CFAT was dropped. Add the precise limits. RTS had to conduct SAT unless Müller dispensed with it. Full testing by the customer representative was discretionary. After the tests passed or the parties otherwise agreed, signatures by RTS and the customer representative confirmed system takeover. The August change preserved the scope, assumptions and formal SAT obligation. The judge expressly rejected an informal pre-SAT takeover by production use for URS §3.4. Keep the established SAT nonoccurrence as of the record, the signed certificate and its date unverified, completion/warranty open, and operating safety release a separate measurement. The unsigned final contract and the missing takeover certificate concern different legal acts. [TCC ¶61, ¶¶92, 102–103, 122, 127–129, 137–140][TCC] · [UKSC ¶¶28, 85–89][UKSC]

**Recheck.** A reader of either file alone should recover both targets, both windows, whose equipment counts, the conditional free-issue adjustment, the December observation and the basis for formal takeover. Preserve the 40 explicit parameter nulls and their units. The new specifications and qualifications fit in observations, locators and existing null reasons. They require no imputation and no new evidence packet.

## Paragraph-by-paragraph documentary audit

TCC refers to Christopher Clarke J’s findings on preliminary issues. UKSC refers to the first judgment in the official PDF, through ¶89. In particular, the appellate recital reproduces the trial record. Counting it as a second measured production run would double-count the observation. [High Court judgment][TCC] · [Supreme Court judgment][UKSC]

| High Court paragraph | Documentary proposition and result against the candidate |
| --- | --- |
| 1–8 | Proceeding, site, equipment and parties fit `scope`. The packaging design includes operations performed by people and equipment supplied by others. |
| 20 | Defines RTS equipment availability and identifies 75% as a planning efficiency for the combined equipment. RM2. |
| 53 | Work began 23 February under the letter of intent (LOI) and continued beyond expiry. The project plans anticipated free-issue deliveries. `loi` supported. |
| 54 | Customer-supplied Rose Forgrove and Mohrbach equipment arrived late. Timing establishes a dependency. It does not allocate later downtime. |
| 55 | Müller reported a minimum of 150,000 Top Clip rice packs due in the week of 10 October for the 17 October Tesco launch. RTS offered best efforts. No Tesco delivery ledger appears here. |
| 56 | The judge compares capacity and demand conditionally and records planned SAT dates. Converting the weekly quantity into an achieved operating rate would require measured runtime. |
| 57 | Original sequence ran from factory customer testing (CFAT) to installation, commissioning and SAT, with Line 2 first. |
| 58 | The 15 August proposal bypassed Line 1 CFAT, with low-volume capability planned for 28 September and SAT for 24 October. |
| 59 | The parties agreed a delivery-plan variation on 25 August. |
| 60 | Line 1 moved first, without CFAT at RTS. RM4 concerns the surviving site test. |
| 61 | Most Line 1 RTS components arrived around 5 September, Line 2’s around 2 December. First automatic run 1 October. The target 150,000 packs were produced, much of the work manually without robots. Formal SAT had never occurred as of this record. All three findings are correctly distinguished in the packet. |
| 62 | RTS invoiced shares of a £1,682,000 project price plus VAT. Müller paid 30%, 30% and 10%. No bank or final account is reproduced. |
| 63 | Quotation J specified 30/30/20/10/10. The first payment missed the order timetable even on the LOI-as-order reading. The second followed major bought-in deliveries and an invoice. January’s 10% differed from the delivery tranche of 20%. |
| 64 | The May schedule contemplated an advance guarantee and later certificates. The guarantee and application/certification sequence did not occur as set out. UKSC ¶83 clarifies the default Engineer. |
| 92 | Test Plan §3.5 calls for signatures from RTS and the customer representative after the tests passed or were otherwise agreed. Already in the candidate. |
| 94(viii) | Müller gave two performance windows for each line under §§2.2.2/2.2.4. Only the nominal line rate appears in the candidate. RM1. |
| 95 | The judge endorsed the substance of Müller’s construction. Treat ¶94 as an attributed submission with judicial support. |
| 97 | Throughput covers the combined line. The availability figure covers equipment supplied by RTS. The conveyor, carton and wrapper dependencies make robot pick speed an unsuitable substitute. RM2. |
| 98 | If the free-issue equipment could not support the test, its attainable throughput set the test basis. This is a conditional provision. The December bottleneck is unidentified. |
| 99 | The URS, Test Plan and contractual assumptions qualify the obligations. Responsibility cannot be resolved simply by labeling the entire line or only the robot as RTS’s scope. |
| 102–103 | Distinguishes the customer representative’s testing discretion, RTS’s surviving duty, bilateral certification and site takeover. RM4. |
| 106 | The common-ground variation changed line order and removed Line 1 CFAT. |
| 107 | Release from the SAT obligation was RTS’s contention. The determination is at ¶127. |
| 108 | RTS warned that it could not promise production on a particular day or week when shipping essentially untested equipment. |
| 109 | The warning addressed the first production week following the change of plan. |
| 110 | Quotation J’s original dates describe the planned sequence. |
| 111 | The June timing plan scheduled factory tests, pre-SAT work and an October SAT window. A schedule supplies no test result. |
| 112 | The August revised plan scheduled limited standalone work, on-site work and SAT on 24–28 October. |
| 113 | Brown described schedule risk and the opportunity to test full product volumes. Production conditions, including refrigeration, mattered to the planned site test. |
| 114 | The warning did not disclaim eventual performance requirements. The parties still expected SAT. |
| 115 | The court rejected the suggestion that the warning signaled abandonment of SAT. |
| 116 | On 15 November the parties agreed to a 24-hour trial the following week at 75% line speed. The packet correctly codes a plan. RM3 prevents assignment of that speed to 1 December. |
| 117 | Additional costs were raised with Müller for future review. This exchange supplies no agreed quantum. |
| 118 | Concentration of resources on Line 1 delayed Line 2. Counterfactual accepted packs and costs remain unknown. |
| 119 | The 29 August timing sheet sent on 12 September showed 7 November SAT. Its proposed date is distinguishable from an agreed change or a completed test. |
| 120 | By the week of 10 October Müller used Line 1 for production. This supports operation. UKSC ¶27 supplies the day. Retailer acceptance would require lot evidence. |
| 121 | Work on Line 1 diverted attention from completing contract documentation. A proposed side letter was discussed. |
| 122 | The judge reserved disputed Line 1 completion and warranty commencement. Keep both dates null. |
| 123 | December’s limited six-pack result, later tests on the two lines, and pack counts at varying speeds are distinct observations. The judgment leaves their denominators unreconciled and their formal disposition unverified. RM3. |
| 124–126 | Line 2 deliveries, disputed sources of extra cost and later low-rate production give no Line 1 SAT result or margin. The packet makes no new Line 2 date inference from ¶126. |
| 127 | Line 1 CFAT was removed. Commissioning and the obligation to pass SAT survived. |
| 128 | Scope of supply and the assumptions survived the variation. |
| 129 | Production before SAT did not extinguish the performance obligations or constitute informal takeover for the availability provision. RM4. |
| 136–140 | Agreement on the later dates remained open. RTS claimed inadequate access. Müller gave a competing account. The judge did not resolve prevention or waiver on those facts. Night-shift statements cannot identify a manual share. |

| Supreme Court paragraph | Documentary proposition and result against the candidate |
| --- | --- |
| 1–6, 14 | The appeal concerned formation and terms after the LOI. Its expiry was 27 May. The price covered the whole project. |
| 19 | Schedule 6 comprised the RTS Test Plan agreed through the June emails. The earlier capitalized draft wording did not form part of it. RM1. |
| 24 | Restates work continuation, delays, original factory/site sequence and the August proposal. |
| 25 | Quotes TCC ¶¶59–61, including mixed production and absence of SAT. Same underlying finding. |
| 26 | Records the agreed resequencing and removal of Line 1 CFAT. |
| 27 | Gives 10 October as start of production and describes diversion of commissioning resources. |
| 28 | The contemplated instrument remained unsigned. That fact concerns contract formation. |
| 29 | Identifies Müller as payer and RTS as payee, invoice linkage, approximate first payment date, precise September date and month-only January payment. |
| 30 | Those invoice-linked percentages evidenced agreement on the price. Ultimate liability and accepted output require other evidence. |
| 45, 81–89 | Formation doctrine and the appellate disposition support the note’s distinction between agreement by conduct and formal site takeover. Clause 48 was waived. Müller was default Engineer in the absence of a separate appointee. No final damages or net-account determination follows. |

**Payment recomputation.** About 28 April 2005, £504,600 (30%). On 8 September 2005, £504,600 (30%). In January 2006, £168,200 (10%). Each amount is calculated before VAT. Their sum is **£1,177,400**, exactly 70% of £1,682,000. The first two preceded the first automatic run. No installment has been certified here as a final SAT entitlement. Tesco cash, adjustments to the final account, damages, both parties’ margins and the causal return remain open. [TCC ¶¶61–64, 117, 125][TCC] · [UKSC ¶¶27–30, 82–83][UKSC]

## Cross-packet consistency and identification

- **The observed quantity.** The aggregate of 150,000 has a known production destination and substantial unquantified manual participation. A mode-tagged production ledger could identify robot output. A Tesco lot receipt and disposition could identify retailer acceptance. Neither the December percentage nor a progress invoice supplies either join. An analyst who compared 93–94% directly with 80 packs/min would compare an availability fraction with a rate. Even comparison with 95% requires a common equipment set, time base and window. [TCC ¶¶55–61, 94–99, 123][TCC]
- **W8B-1 facility congestion.** In the support-queue analysis, a blocked lift or route can make a due job miss its cutoff even with an additional qualified helper. The original missed job stays in the service ledger. Attributing it to a particular robot policy requires evidence that the policy could have averted it. Likewise, production at a constrained integrated rate can coexist with available RTS equipment. A timed component/route record with outages, responsibility and feasible alternatives is needed in both settings. This analogy establishes no realized bottleneck, staffing parameter or common effect size. [W8B-1, “Pricing customer bottlenecks in a RaaS agreement”](https://github.com/amarmurray/robotics-economics/blob/c3c11b47868e3d45391687bfae9c4945ca890fac/research/explore/w8b_afh_correlated_support_queues/CORRELATED_SUPPORT_QUEUE_BUNCHING.md) · [TCC ¶¶97–99][TCC]
- **W8-3 contractual allocation.** GreenBox Exhibit 10.3 §§1.4(c), 1.5 and 2.1–2.2 allocate site-specific milestones, a first-case-available-to-ship testing trigger, and written, deemed or arbitral routes to acceptance. Sections 9.1–9.3 refer billing to the site arrangements and Exhibit D. Section 6.2 conditions relief on direct and proximate customer-caused nonperformance and preserves the supplier-input proviso. The site reconciliation would need the scheduled dependency, cause and any extension or change order. GreenBox’s `actual_excused_delays_and_amended_deadlines.value` stays null. RTS adds dated production and payments from litigation. It supplies no GreenBox site event, excused-delay ruling or remittance. [Filed Exhibit 10.3](https://www.sec.gov/Archives/edgar/data/1837240/000119312523191837/d518855dex103.htm) · [GreenBox packet at 1bc170d](https://github.com/amarmurray/robotics-economics/blob/1bc170d7846a1c310de0e642846bbc8487e9e432/research/evidence/greenbox_exhibit_10_3_milestones.json)
- **NHS GGC.** The authority’s award concerns maintenance of an installed AGV system. Separating repair, permission to operate, accepted delivery, invoicing and payment also works for Müller. An NHS award value, clinical deadline, porter response or sign-off cannot be imported into the packaging line. The P1 funding/validation and P2 calendar analogies, and the W8C re-acceptance/fallback comparisons, likewise supply no estimated headroom, incentive, legacy-release value or atrophy. [NHS packet at ae789a3](https://github.com/amarmurray/robotics-economics/blob/ae789a387fbb5fa283f78d6435722c4c8f54f179/research/evidence/hospital_agv_nhs_ggc.json)

## Reproducibility and null-path receipt

I read Git blobs by full commit ID, parsed them with Python standard-library `json.loads` and a duplicate-key-rejecting `object_pairs_hook`, traversed dictionaries and arrays, and counted a literal null only when the decoded value was `None`. I compared independent byte strings for each protected packet between the trees. All checks exited 0. The published commit object was reconstructed from the GitHub metadata and accepted locally only after its Git object ID matched exactly. The original author's commit and the published commit also matched independently at the full tree level.

`git diff c3c11b47868e3d45391687bfae9c4945ca890fac..51d8dc5e9ead1534f9b526526c0945feac2dba42 --name-only` returned exactly these two additions. Comparing every recursive tree entry found all 740 baseline paths identical in object ID, type and mode.

| Candidate path under `research/evidence/` | Bytes | SHA-256 |
| --- | ---: | --- |
| `rts_muller_packaging_line.json` | 33,126 | `a34b20fcfb6841cb12b95d4eac74c808425a7cce2d0c4001ce540e4dbdd7af25` |
| `RTS_MULLER_JUDICIAL_BOUNDARY_NOTE.md` | 13,880 | `ad806c2220914dd845a3417d35458078b2e1613ad170f43da69f06b6b4d112c8` |

**Source check.** Independently retrieved response bodies matched both lengths and digests. TCC HTML, 198,382 bytes, `f713e92b701b6e0b6984a5b0331afeab0ec3ea1e924fdee9b9d244f160353640`. UKSC PDF, 207,800 bytes, `9ed5fac4392bb74e2234aa8d7dc1caeb7c1e7d602653521bc606ce7b769ef13f`. The PDF also includes a separate later ruling. These hashes cover the two judicial documents. The full signed or attached Test Plan, raw run sheets and a signed system certificate have no independently verified source bytes here. [TCC][TCC] · [UKSC][UKSC]

**Schema coverage.** The RTS packet has 19 top-level keys, 478 scalar leaves and 14 uniquely named features. Sixteen top-level keys are shared with both pinned comparator packets. The three RTS-specific keys are `payments`, `empirical_join` and `source_hash_null_count`. The frozen main, source IDs, feature classification and locators, typed dates and date precision, flags, financial fields, stage mapping and null metadata were checked against their roles. The different packets legitimately use different record shapes. NHS uses `reason`, GreenBox also carries `null_reason` and frozen-key crosswalks, and RTS supplies `null_reason`, `stage`, `unit`, `source`, `locator` and `needed_observation` for every null `value`. All 14 features and the payment and null-field locators resolve to their cited judgment. The omitted criteria are addressed by RM1–RM4. `gate_c_passed` is false. The source IDs describe two courts at different procedural stages.

**Exact pointer set.** For every name below the full JSON pointer is `/unidentified_parameters/<name>/value`. The recursive null set equals this set exactly. Each entry has a nonempty reason, unit, source locator and observation needed to identify it. The 40 counts in the Markdown stage table match the JSON. The two source hashes are populated.

| Stage | Count | Parameter names |
| --- | ---: | --- |
| `due_service` | 3 | `shift_lot_join_keys`, `original_shift_demand_and_deadlines`, `amended_lot_requirements` |
| `fault` | 3 | `fault_event_history`, `fault_exposure_and_downtime`, `fault_attributable_shortfall` |
| `repair` | 3 | `diagnosis_and_repair_interval`, `repair_inputs_and_cost`, `restored_configuration_and_retest` |
| `authorized_release` | 6 | `safety_interlock_release_timestamp`, `operating_release_authority_and_ack`, `test_access_and_slot_history`, `formal_sat_certificate_and_effective_date`, `physical_ready_to_authorized_release_lag`, `line1_completion_and_warranty_start` |
| `accepted_output` | 7 | `robot_only_promotion_packs`, `robot_only_promotion_runtime`, `robot_only_realized_throughput`, `retailer_acceptance_by_lot`, `retailer_rejection_ledger`, `accepted_service_effect_of_resequencing`, `discretionary_update_reacceptance_effect` |
| `fallback` | 5 | `manual_promotion_packs`, `fallback_labor_and_capacity`, `fallback_incremental_cost`, `fallback_activation_and_duration`, `qualified_fallback_atrophy` |
| `invoice_credit` | 5 | `invoice_issue_and_due_ledger`, `installment_to_qualified_milestone`, `retailer_credit_ledger`, `equipment_invoice_adjustments`, `retailer_sales_invoice_ledger` |
| `actual_payment` | 8 | `individual_remittance_reconciliation`, `retailer_cash_received`, `final_net_settlement_gbp`, `damages_awarded_or_paid`, `realized_vendor_margin`, `realized_operator_margin`, `dated_funding_headroom`, `causal_return_to_automation` |

**Protected packets.** Counts are derived independently of their declared totals. The 12 gate source-hash nulls are the NHS and Exhibit 10.3 inventory. Three earlier source-hash nulls (two Symbotic, one Robin) and two Robin layer outcomes account for the five additional literal nulls. The GreenBox and NHS blobs also compare byte-for-byte equal to their specified historical pins.

| Packet | Structural | Gate hashes | Waymo date | Other | Literal | SHA-256 at both commits |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `fleet_telemetry_waymo.json` | 14 | 0 | 1 | 0 | 15 | `0f985b40cc50a6c712430ea987c17922c434a10e688d991841954995ac9be1fa` |
| `greenbox_exhibit_10_3_milestones.json` | 78 | 8 | 0 | 0 | 86 | `72d7415e0d86cc8882da39043c85aa9d67d2d10ff18639664c5882074e9aa055` |
| `greenbox_exol_jv.json` | 14 | 0 | 0 | 0 | 14 | `d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e` |
| `hospital_agv_nhs_ggc.json` | 42 | 4 | 0 | 0 | 46 | `74bb72d2ef624d1726acf7e3e144871b36c3304a33fc81ee79b91b2033ec3bc3` |
| `installed_base_intuitive_surgical.json` | 16 | 0 | 0 | 0 | 16 | `4495510e8541ebc87e435a7882ccefc1bd8cc5308fa9e09ed001d86407c9a486` |
| `tender_west_bengal_surgical_robot.json` | 11 | 0 | 0 | 0 | 11 | `95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70` |
| `empirical_target_symbotic.json` | 16 | 0 | 0 | 2 | 18 | `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958` |
| `operational_anchor_robin.json` | 22 | 0 | 0 | 3 | 25 | `0567cc2aeb3005168d539d5d98c287b1321303f506034a0b9c8acbe4b6d649c0` |
| **Eight-packet total** | **213** | **12** | **1** | **5** | **231** | **226 gate nulls** |

The census used the six baseline JSON files under `research/evidence/`, plus `research/portfolio/empirical_target_symbotic.json` and `research/recursive_firm/operational_anchor_robin.json`. Reproduce the candidate path assertion from a checkout with its published commit:

```python
import json
import subprocess

candidate = "51d8dc5e9ead1534f9b526526c0945feac2dba42"
path = "research/evidence/rts_muller_packaging_line.json"
packet = json.loads(subprocess.check_output(["git", "show", f"{candidate}:{path}"]))

def null_paths(value, here=()):
    if value is None:
        yield here
    elif isinstance(value, dict):
        for key, child in value.items():
            yield from null_paths(child, here + (key,))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from null_paths(child, here + (index,))

expected = {("unidentified_parameters", name, "value")
            for name in packet["unidentified_parameters"]}
assert set(null_paths(packet)) == expected
assert len(expected) == packet["unidentified_parameter_count"] == 40
assert sum(s["exact_source_byte_sha256"] is None for s in packet["sources"]) == 0
```

## Standing reviewer preflight

Under NEON-JANE-20261130-W7C-003, the authenticated GitHub connector identified `amarmurray` and reported repository push permission. The main and candidate refs resolved to the SHAs above. The target `refs/heads/review/w8c-3-rts-muller-audit` returned HTTP 404 at preflight. Local `gh auth status` exited 1, the authenticated repository API probe exited 4, and a noninteractive HTTPS push dry-run to that exact ref exited 128 for lack of a password. The local branch and commit with a compact prerequisite bundle are the authorized transport to Jane. No remote mutation was made. The exit receipt accompanying the bundle gives the reviewer commit, tree and report digest. Zero solver runs, oracle invocations and NumPy sweeps.

[TCC]: https://caselaw.nationalarchives.gov.uk/ewhc/tcc/2008/1087
[UKSC]: https://supremecourt.uk/uploads/uksc_2009_0048_judgment_13c49decfc.pdf

## W8C-3B final re-review · NEON-JANE-20261130-W8N-001 / SOP-001

**PASS on `d681f03d589c59d35f739318ef9ecc31eabea55a`.** The original W8C-3R independent referee closes RM1–RM4 for this revision of the bounded Gate C+ documentary packet. Both the JSON and the note now give a reader enough information to interpret the 1 December observation. [Revised packet](https://github.com/amarmurray/robotics-economics/blob/d681f03d589c59d35f739318ef9ecc31eabea55a/research/evidence/rts_muller_packaging_line.json) · [Revised note](https://github.com/amarmurray/robotics-economics/blob/d681f03d589c59d35f739318ef9ecc31eabea55a/research/evidence/RTS_MULLER_JUDICIAL_BOUNDARY_NOTE.md)

| Objection | Evidence in the revised files | Final finding |
| --- | --- | --- |
| **RM1 · Closed** | JSON `original_plan` and `formation`. Note, “Contractual performance tests” and “What the appeal decided.” | Each line’s specifications are 80 packs/min over one hour and 95% availability over 24 hours. Both files attribute them to Müller’s account of §§2.2.2 and 2.2.4, accepted in substance by the judge. Schedule 6 comprised only the RTS Test Plan agreed in the 29 June emails. The capitalized May draft on performance damages was excluded. The full attachment remains unverified. [TCC ¶94(viii), ¶95][TCC] · [UKSC ¶¶15, 19, 73–78][UKSC] |
| **RM2 · Closed** | JSON `original_plan`, `fault_attributable_shortfall` and `robot_only_realized_throughput`. Note, commissioning table and “Who bears a shortfall?” | Throughput measures integrated line output. Availability measures the RTS-supplied equipment’s share of maximum possible time. The separate 75% planning efficiency concerns the combined system. If free-issue machinery could not support the test, its achievable throughput set the applicable benchmark. The W8B-1 and GreenBox comparisons preserve that conditional attribution. The binding component and attributable December shortfall remain unidentified. [TCC ¶20, ¶94(iv)–(viii), ¶¶97–99, 128][TCC] |
| **RM3 · Closed** | JSON `trial_plan` and `trial_observed`. Note, “Informal performance testing.” | November’s 24 hours at 75% speed was a plan. The observed six-pack run on 1 December lasted about 12 hours at then-current speeds. Its 93–94% production availability lacks a reconciled equipment population, eligible time and exclusions. Achieved packs/min, distance from the contractual target and a formal pass/fail disposition remain unidentified, including after the later trial references. [TCC ¶94(viii), ¶¶116, 123][TCC] |
| **RM4 · Closed** | JSON `formal_sat` and the certificate and completion fields. Note, “Contractual takeover.” | Removing Line 1 CFAT retained SAT. Full testing by the customer representative was discretionary. RTS owed SAT unless Müller dispensed with it. Bilateral signature after the tests passed or the parties otherwise agreed confirmed takeover. Production use supplied no informal takeover for URS §3.4. Formal SAT had never occurred as of the judgment. A signed certificate, dispensation, completion/warranty date and safety release remain unverified. [TCC ¶61, ¶¶92, 102–103, 122, 127–129, 137–140][TCC] |

**Economic finding.** The 150,000 packs include substantial manual work. Robot-only throughput and Tesco lot acceptance remain unknown. The three reported progress payments imply £1,177,400 before VAT. They establish no final SAT entitlement, net damages, realized margin or causal return. [TCC ¶¶55–64][TCC] · [UKSC ¶¶25–30][UKSC]

**Verification against pinned Git objects.**

- The published candidate and original author commit `76220019fca1bb5cbddbbd019669fde3344d4602` have sole parent `51d8dc5e9ead1534f9b526526c0945feac2dba42` and tree `9c0ccc0cf2d1c8a79513eec271232035d54a1b6f`. The revision modifies only the two evidence files. SHA-256 is `dab0b8c0233a4f8759b3be0666c4f9cb76e0720182513e6555a139daa01321d0` for the JSON and `9f2ad4a67ae4b9cc9daf1f15e3d853884b74f1b0bf36a62cc23c83f67f91d148` for the Markdown.
- Python standard-library JSON parsing rejected duplicate keys and recursively enumerated every literal null. The revised and initial pointer sets are equal, all 40 lie at `/unidentified_parameters/<name>/value`, and all 40 preserve stage and unit. Stage counts in the order above are 3, 3, 3, 6, 7, 5, 5 and 8. Both source fingerprints are populated and identical to their initial values. The SHA-256 of the sorted UTF-8 pointer list with LF after each pointer is `5e72a9b50de9f7e19565d83fd2e41291417edc88e752d56148b89416b0a420c8`.
- All 740 baseline paths retain their Git object, type and mode. Direct comparison of all eight earlier packets across frozen main, the initial candidate and the revised candidate gave identical bytes. Their 213 structural nulls, 12 gate source-hash nulls and one unknown Waymo date total 226 gate nulls. Five earlier metadata/layer nulls bring the recursive total to 231. Solver runs, oracle invocations and NumPy sweeps were all zero.
- The prefix of this report is the exact 26,287-byte report from the published review parent `11381cb696ca220468c76c2c534b107f5dc2f6c3`. Its SHA-256 is `a55f52a5f021cb66cc164e5622d67c24c657e4a0967853b9c66dac0f23d61f70`, identical to the original review at `c576845d8ac8c0f105e87191b8ea181aca7b8ac0`.
