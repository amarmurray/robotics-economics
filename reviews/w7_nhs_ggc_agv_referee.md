# Independent referee report · QEUH installed AGV support

**Verdict: MINOR REVISION**

The successful notice supports one £800,000 ex-VAT maintenance award to Aerocom (UK) Limited. The candidate counts it once, attributes the support restriction to the buyer and preserves each operational unknown. Two omitted GGC0952 records make it difficult for an independent reader to reproduce the choice of award value and conclusion date. Hold the evidence merge and CANON/manifest registration until NHS1 and NHS2 are addressed in the candidate and the revised citations and counts are checked. Neither objection changes the economics or requires model execution.

Review handoff `NEON-JANE-20261129-W7B-001`. Review base `ba1ce23591f8d0a398261db6e44dd64fff3c9728`. Candidate `lane4/w7-evidence-nhs-agv` at `21b02941e8b0a436044e12415cfc0818bc3fe3fd`. All candidate line references below refer to those Git blobs. The governing boundary is the bounded institutional mapping in CANON, Lane 4, and the physical deployment decision required by its Wave 7 scope lock.

## Procurement evidence

| Notice and locator | What the field establishes | Decision for this packet |
|---|---|---|
| [PCS JUN532735](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532735), header, II.1.1, II.1.7, II.2.3, IV.1.1, IV.2.1, V.2.1–4, VI.5 | June 17, 2025 successful award. GGC0952, QEUH, one tender, Aerocom (UK) Limited, concluded March 13, 2025. Both total procurement and lot fields give £800,000 excluding VAT. The authority describes installation disruption affecting staff, patients and services, and states March 31, 2030 as the endpoint. | Anchor date and amount to this successful award. IV.1.1 records the selected outside-Directive-scope justification separately from the authority's technical narrative. Start date, unchanged current term, payments, legal validity and realized disruption remain unknown. |
| [PCS MAR525981](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525981), header, II.1.1, II.1.4, II.1.7, IV.1.1, V.2.1, V.2.3–4 | March 13 VEAT, same PCS OCID ending 793262 as JUN532735. The buyer reports only Aerocom could maintain this installed closed-loop Otsaw Swisslog Healthcare Robotics GmbH configuration. March 13 conclusion and £800,000 repeated. | Same procurement history. One tender supplies no matched comparison. A prospective replacement rationale supplies no measured switching cost. |
| [PCS MAR525963](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525963), header, II.1.1, IV.2.1, V and V.1 | Same buyer, site, object and GGC0952. March 13 incomplete procedure, distinct PCS OCID ending 793231. V.1 records non-award on discontinuation. The preceding-publication field ends 009242 versus 009315 in June. | Record the non-award against its own procedure. It contributes no award value and gives no evidence the June award was terminated. |
| [Sell2Wales MAR505473](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=MAR505473&catID=), header, II.1.1, II.1.6–7, V.2.1, V.2.3–4 | March 26 VEAT, GGC0952, OCID ocds-h6vhtk-04ecd0. II.1.7 gives £800,000 excluding VAT and II.1.6 says undivided. V.2.4 nevertheless displays £351,621.11 ex VAT for the concession/lot and V.2.1 gives **November 29, 2024**. Same named contractor. | Retain both raw fields with their original labels. Cause of discrepancy unresolved. No extra lot, rival bid, discount, earlier payment, additive spend or proven correction follows. |
| [PCS DEC545225](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC545225), header, II.1.4, II.2.3–4, II.3 | December 9, 2025 PIN, separate OCID ending 817975. Seeks consultant market input toward a technical specification for possible future replacement. April 1, 2026 is the estimated publication date of a contract notice. | Supports the existence of planning. Gives no executed consultancy or replacement award, amendment, termination, implementation or effect on service. |

The additional 2015 record describes combined AGV and pneumatic tube support. Its AGV account covers vehicles, servers, software and interfaces. The Transponet dongle pertains to the pneumatic system. Bespoke code, open-market components and the possibility of costly third-party development can coexist. Those historical facts leave current rights and licenses unresolved. [PCS JAN196688, II.1.4 and VI.2](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN196688)

**NHS1.** JSON lines 21–94, 103–119 and note lines 15–26, 229–247. The instruction to check the OCID is sound, but omits MAR525963. Add the exact link, both PCS family identifiers, publication type, V.1 disposition and the rule assigning the successful outcome to JUN532735. Preserve the separate status of the discontinued procedure.

**NHS2.** Same source inventory and note lines 17–22. Add the Sell2Wales VEAT, including the II.1.7/V.2.4 internal conflict and V.2.1 date. Distinguish its portal identifier from the PCS OCIDs. Document the authority for choosing the successful award fields without attributing the difference to a clerical error, discount or additional purchase. A separately labeled provenance/disambiguation block can preserve the four original source-hash nulls. If the source schema expands, recount metadata nulls explicitly while preserving the 42 parameter nulls.

## Identification and integrity checks

JSON lines 95–197 separate the buyer's assertion, historical engineering account and prospective review. The note at lines 30–46 maps a restricted support menu to P2.3. A final customer's exit freeing a shared validation resource, a migration veto, a minimum subsidy and private moving costs would require observations beyond a single-site direct award. Lines 48–71 distinguish repair, authority to dispatch and first accepted delivery. Urgent human fallback in F/G requires a due load, qualified personnel, usable route and dispatch funding. A shared lift failure can disable both options. Neither fallback use nor requalification requirements, delay, lost clinical service, or causally identified price, capital or labor effects appear as measured outcomes. The conditional reserve and outside-option comparisons in lines 151–197 hold eligibility and service fixed or state what evidence would change them. The endpoint and nominal award alone identify neither annual cost nor cost per active vehicle.

**Parse receipt.** SHA-256 of candidate JSON: `a098a9d8f7c537bc32ad6c0e01ddb09ea96ffa95692d5a97a413d5ea75ecf056`. Boundary note: `3e824c2a31ae3e6469d748696a9428150723e4b194e6528e3f959b92627b3abe`. Read each blob with git show at the full candidate SHA. Python standard-library json parsing with a duplicate-key check, recursive traversal of dicts and lists, and comparison to note rows N01–N42 yielded:

| Path / check | Result |
|---|---|
| unidentified_parameters.*.value | 42 literal nulls in 42 distinct records. Contract/access/switching N01–16 (16), operations/accepted service N17–37 (21), decision effects N38–42 (5). Each exact key, reason and needed observation matches its numbered Markdown row. |
| sources[i].exact_source_byte_sha256 | Four literal nulls for i = 0,1,2,3, respectively JUN532735, MAR525981, JAN196688, DEC545225. Candidate gives the byte-capture limitation for each. |
| All literal nulls | 46. No residual paths. Public portal text was available directly or through indexed official text. This review does not supply original notice-byte digests or executed annexes. |
| Six requested estimands | Active fleet N17 (reserve eligibility N18), qualified alternative bid N09, fault/downtime incidence and distributions N22–24, repair through qualification through accepted service N25–27, manual fallback hours/spend N32–33, contractual and realized payment timeline N03–04. All values literal null. These record families are wider than a single scalar estimate. |

A minimal independent replication on the decoded candidate JSON object `j`:

```python
def leaves(x, path=()):
    if x is None:
        yield path
    elif isinstance(x, (dict, list)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
            yield from leaves(v, path + (k,))

p = j["unidentified_parameters"]
params = {("unidentified_parameters", k, "value") for k in p}
hashes = {("sources", i, "exact_source_byte_sha256") for i in range(4)}
assert len(params) == j["unidentified_parameter_count"] == 42
assert len(j["sources"]) == 4 and set(leaves(j)) == params | hashes
assert all(row["reason"] and row["needed_observation"] for row in p.values())
```

**Frozen baseline.** Candidate versus pinned base tree diff contains exactly two additions, the NHS JSON and note. Direct base-blob/candidate-blob/review-worktree byte comparisons passed for all six records below. Digests cover the actual bytes. The six contain 93 parameter nulls plus Waymo sources[5].publication_date. The two Symbotic source-hash nulls and Robin's one source-hash and two layer nulls are additional, for 99 literal nulls across the six.

| Frozen packet | Parameters | SHA-256 |
|---|---:|---|
| West Bengal surgical tender | 11 | 95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70 |
| Intuitive installed base | 16 | 4495510e8541ebc87e435a7882ccefc1bd8cc5308fa9e09ed001d86407c9a486 |
| GreenBox/Exol | 14 | d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e |
| Waymo | 14 | 0f985b40cc50a6c712430ea987c17922c434a10e688d991841954995ac9be1fa |
| Symbotic, research/portfolio/empirical_target_symbotic.json | 16 | 83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958 |
| Robin, research/recursive_firm/operational_anchor_robin.json | 22 | 0567cc2aeb3005168d539d5d98c287b1321303f506034a0b9c8acbe4b6d649c0 |

## Non-binding methods appendix

**1. Hypothetical FOI field specification.** For each complete calendar month April 2025–March 2026 at QEUH, specify reporting timezone, units, missing/suppressed counts, coverage by shift and definitions. Seek existing de-identified exports only. Use stable pseudonymous incident, asset, lift, route class and task identifiers or linked aggregate tables, without patient or staff identities. Separate three denominators: all due deliveries (including never assigned), unique dispatched AGV missions, and scheduled asset/route service hours. Request counts of unique dispatches, retries, mechanical completions, destination acceptances within and after window, cancellations, unserved tasks, known failures and unknown statuses. Request daily counts of installed, scheduled, service-eligible and actually dispatched units. For N known missions, A confirmed completions and U unknown outcomes, the monthly completion fraction lies in [A/N,(A+U)/N] if all other statuses are resolved. Apply the same rule to on-time acceptances over all due tasks. Unknown denominator or zero exposure leaves the rate unidentified.

Request outage cause, shared lift-interface affected routes, scheduled operating hours, earliest/latest start and end, fault, mechanical repair, clearance/test, release, first accepted task and censoring date. Compute lift downtime hours as the union of affected intervals per lift within scheduled exposure. Lower/upper totals use confirmed versus all plausibly affected windows, capped by exposure. Keep distinct vehicle-hours and site clock-hours. For repair and acceptance timestamps bounded by [rL,rU] and [aL,aU], elapsed time lies in [max(0,aL−rU),aU−rL] for feasible event order. Unresolved cases contribute time at risk and a lower bound through the observation cutoff. Without a documented cap they have no finite upper duration. Retain missed tasks and shared outages in tail calculations.

Request incident-linked contingency dispatches, porter bank, overtime and agency shift hours, retained salaried hours, incremental rate bands and actual paid supplements, competing duties, invoice/service period, credit, due date and dated cash settlement. Bound incremental fallback spend below by documented attributable incremental payments and above by those payments plus all plausibly attributable **additional** paid hours at documented maximum rates, subject to roster and payroll caps. Unknown rates or incomplete rosters can leave the upper bound open. Measure displaced ordinary work separately. Request only existing alternate offers with the same site, service horizon, qualification, rights and transitions. A single returned bid still leaves the counterfactual price unknown. These are descriptive intervals. A causal comparison would additionally need credible variation in access or protocol across matched operating windows and controls for concurrent fleet, route, demand and staff changes.

**2. Why a regional service intermediary might emerge.** A regional maintainer can pool scarce technicians and spares across hospitals while accumulating site-specific knowledge about lifts, dispatch software and restart tests. A vehicle or software supplier can retain diagnostic keys and version control while authorizing a local organization to release validated configurations. Geographic coverage and access to proprietary complements can therefore concentrate service in a third party even when component production remains specialized. Direct OEM integration would place local staffing, investment and residual service decisions under common ownership. Delegation instead introduces contractual questions about revocation, escalation latency, inventory obligations and who bears downtime. Regional stock and technicians could shorten physical repair while a separate OEM authorization step prolongs release. Compare timestamps for locally resolvable faults and otherwise comparable faults requiring OEM escalation, controlling for severity and parts. To distinguish the structures, seek ownership, dated authorization, interface responsibilities, spare-part terms and sign-off rights. The buyer's named system and sole maintainer establish neither the contemporary OEM-by-component allocation nor legal agency, exclusive-license terms, common ownership or a measured performance advantage.

**3. Wave 8 GreenBox–Symbotic acceptance note.** Use a separate versioned note keyed to the frozen GreenBox SHA-256 above. Require a valid frozen null key on each proposed narrowing and preserve all 14 original nulls. Record document accession/version, execution and reporting dates, clause, schedule, public locator, project/site, SOW/amendment, milestone, legal obligor, performing party, beneficiary, amount/currency and observation unit. Classify each field as contractual rule, observed event, bounded interval, redaction, or undisclosed. Retain the published redaction token and null typed value, with reason and narrowing observation. Assert one provenance record per filled field and distinguish bounds from point values. [Executed Exhibit 10.3, §§1.4(c), 1.5, 2.1–2.2, 9.2–9.3](https://www.sec.gov/Archives/edgar/data/1837240/000119312523191837/d518855dex103.htm)

Keep separate event rows for physical test, preliminary/final/deemed acceptance or dispute, invoice and liability, payer-specific settlement and funding, and downstream subscriber acceptance. Record triggering notice, evidence of receipt, contractual clock and tolling, date precision and censoring. Deemed acceptance needs an applicable project rule, observed trigger, known elapsed interval and evidence concerning timely objection. Join only on supported site/SOW/milestone/party keys. Opening announcements do not populate acceptances, invoices do not populate cash, and corporate balances do not populate project liquidity. Check duplicate and superseded milestones; retain original and amended clocks separately. Output frozen key, new source and locator, narrowed interval or fact, and remaining unknown. The highest-value target is an executed site SOW with milestone schedules plus a linked acceptance, dispute or settlement record. A contractual clause alone leaves realized site fields null.

No solver, oracle, numerical sweep, outreach or FOI submission was used.
