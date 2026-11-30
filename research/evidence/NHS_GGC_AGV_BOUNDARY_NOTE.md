# NHS GGC AGV maintenance: installed support dependence and the boundary of accepted hospital service

**Lane 4 / Workstreams F and G · Wave 7 · Original evidence inspected 29 November 2026; documentary revision 30 November 2026**

**Input:** `ba1ce23591f8d0a398261db6e44dd64fff3c9728`; handoff `NEON-JANE-20261129-W7-001`.  
**Companion packet:** [hospital_agv_nhs_ggc.json](hospital_agv_nhs_ggc.json).  
**Revision parent:** `21b02941e8b0a436044e12415cfc0818bc3fe3fd`.

**Status:** NHS1/NHS2 documentary revision submitted for independent re-review; no new Gate C+ pass. **Institutional boundary grounding only, NOT causal identification.**

The deployment decision is whether a hospital can retain, re-support or replace an installed AGV logistics system while continuing the same accepted deliveries. The public procurement record constrains the available maintenance route; it does not price a complete continuity alternative. The competent comparison retains authorized third-party engineering, an appropriately qualified replacement or mixed fleet, and funded human portering with a usable route.

The [v1.0 canon](../portfolio/CANON.md) closes the frozen papers' analytical, referee and bounded institutional-mapping scopes. That does not confer a pass on this new NHS mapping. Historical submission-time labels in the six frozen packets are preserved. No manuscript, canon, manifest, existing packet or verifier is amended by this note.

## 1. Public record and source boundaries

| Record | Disclosed fact or role | What must remain separate |
| --- | --- | --- |
| [S1: JUN532735][S1], successful award, 17 June 2025 | NHS GGC; QEUH; Aerocom (UK) Limited; GGC0952; PCS OCID `ocds-r6ebe6-0000793262`. II.1.7 and V.2.4 both report GBP 800,000 excluding VAT; V.2.1 reports 13 March 2025. | Successful-award fields versus actual invoices, cash and service commencement. |
| [S2: MAR525981][S2], VEAT, 13 March 2025 | Same successful PCS procedure `ocds-r6ebe6-0000793262`, reference GGC0952 and named contractor. A stated endpoint of 31 March 2030. | A VEAT and a successful award are distinct notice stages. The VEAT is not a second purchase or an independently verified operating outcome. |
| [S5: MAR525963][S5], incomplete procedure, 13 March 2025 | Separate PCS procedure `ocds-r6ebe6-0000793231`, also using GGC0952. Section V says no award; V.1 records discontinuation. | Discontinuation applies to this procedure. It establishes neither an awarded value nor termination of JUN532735. |
| [S6: MAR505473][S6], Sell2Wales VEAT, 26 March 2025 | Portal OCID `ocds-h6vhtk-04ecd0`; GGC0952. Conflicting amount fields and an earlier conclusion date are preserved below. | The portal identifier, dispatch date, raw fields and source-selection rule must remain distinct. |
| [S3: JAN196688][S3], 9 January 2015 | Earlier combined AGV/PTS software, interfaces and parts support disclosure. | Historical mechanism evidence; neither its combined-system price nor its licenses are 2025 AGV terms. |
| [S4: DEC545225][S4], PIN, 9 December 2025 | Separate PCS procedure `ocds-r6ebe6-0000817975`; a consultancy market review for possible AGV replacement. | A PIN is not an executed replacement, a completed transition or a maintenance-contract amendment. |

The four original source records remain in `sources[]`. A separate `provenance_disambiguation.notice_records` ledger supplies notice-scoped identifiers, statuses, URLs and field locators, including the two documentary supplements. Match authority, site, object, portal, notice ID, OCID and status; GGC0952 alone is not a unique procedure key.

### NHS1 — Procedure identity and the successful-award selection

MAR525963 is the incomplete procedure under `ocds-r6ebe6-0000793231`. Its II.1.1 and Section V give GGC0952; IV.2.1 points to preceding publication `2025/S 000-009242`; V.1 records non-award through discontinuation. Its notice-level SC reference is 793267 in VI.3, distinct from the procedure identifier. [S5, header, II.1.1, IV.2.1, V, V.1 and VI.3][S5]

JUN532735 is the successful outcome under `ocds-r6ebe6-0000793262`, with MAR525981 as its same-family VEAT. JUN532735 IV.2.1 instead points to `2025/S 000-009315`. The successful award supplies this packet's reported award amount and conclusion date because its outcome is expressly awarded and its own II.1.7/V.2.4 agree. This selection does not establish that an earlier notice was erroneous or corrected. MAR525963 contributes no additional award and is not encoded as zero expenditure. [S1, header, IV.2.1, V and V.2][S1]; [S2, header][S2]

**Dispatch-label correction.** The inspected sources and pinned referee give **GGC0952**, **VEAT** and **Aerocom (UK) Limited** for MAR525981. The dispatch's GGC0972/cleaner wording is not adopted. The successful-award notice is JUN532735. [S2, II.1.1, V.2.3 and header][S2]

### NHS2 — The two values and conclusion-date discrepancy

The following are **public-notice field reports**, with all amounts in GBP excluding VAT. No scalar canonical contract cost is assigned.

| Notice and portal identifier | II.1.7 — procurement total | V.2.4 — reported lot field | V.2.1 — conclusion date |
| --- | --- | --- | --- |
| [MAR505473][S6], Sell2Wales `ocds-h6vhtk-04ecd0` | **800,000.00** | **351,621.11**, labeled **Total value of the concession/lot** | **29/11/2024**, normalized **2024-11-29** |
| [MAR525981][S2], PCS `ocds-r6ebe6-0000793262` | **800,000.00** | **800,000.00**, labeled **Total value of the concession/lot** | **13/03/2025**, normalized **2025-03-13** |
| [JUN532735][S1], PCS `ocds-r6ebe6-0000793262` | **800,000.00** | **800,000.00**, labeled **Total value of the contract/lot** | **13/03/2025**, normalized **2025-03-13** |

MAR505473 II.1.6 says the contract is not divided into lots. Its portal publication date is **26 March 2025**, while VI.5 gives **13 March 2025** as dispatch; neither replaces the **29 November 2024** conclusion field. VI.3 links PCS procedure 793231, which is recorded as a source cross-reference rather than a reason to collapse its distinct portal OCID into the successful PCS family. [S6, header/summary, II.1.6–7, V.2.1, V.2.4 and VI.3–5][S6]

The cause of the valuation/date divergence remains **unverified**. No multi-lot split, option exercise, VAT or maintenance adjustment, discount, additional purchase, earlier payment, clerical correction or aggregate spending is inferred. The II.1.7 figure is a reported procurement total; it is not established as an expenditure ceiling. The two amounts also do not bound one demonstrated cost estimand: realized expenditure is not known to lie between them.

**Award mechanism.** S1 IV.1.1 records an award without prior competition and selects the outside-Directive-scope justification. The closed-system rationale is the buyer's explanatory statement; it is not a separately selected technical-exclusivity exemption or an independent finding about the legality or engineering necessity of the award. [S1, IV.1.1][S1]

**Additional endpoint evidence.** The older [hospital screening note](../hospital_support_contracts.md) left the terminal period unestablished under its retrieved source. S1/S2 IV.1.1 supplies the stated endpoint. This separate packet adds that locator without rewriting the earlier screen or inferring a start date. It does not annualize the award or divide it by an unknown fleet count. [S1, IV.1.1][S1]; [S2, IV.1.1][S2]

**Retrieval and null-preservation boundary.** The four original sources were inspected through indexed official text; their original byte-capture limits and four `exact_source_byte_sha256` nulls remain unchanged. This revision inspects MAR525963 through indexed official PCS text and MAR505473 through rendered official Sell2Wales text. No original notice or portal-attachment byte hash is asserted for the supplemental records. Their self-contained provenance ledger introduces no additional nullable hash slots. All 42 parameter objects, existing `reason` / `needed_observation` fields and `hash_null_reason` strings remain verbatim.

## 2. Paper 2: which installed-base mechanism is actually supported?

The historical notice separates AGVs from the pneumatic tube system. It describes the AGVs' dependence on servers, operating software and interfaces, and restricts access to tailored onboard code and bespoke designs. It also acknowledges open-market parts and competent third-party development at a cost. The unique Transponet licensing dongle concerns the PTS; it must not be assigned to AGVs. These are historical, component-specific boundaries, not evidence of universal or perpetual OEM exclusivity. [S3, II.1.4 and VI.2][S3]

This motivates a restricted support menu after installation. Buying or owning the hardware need not give the hospital or an alternative maintainer the ability to diagnose a fault, modify a controller, procure an approved substitute or release the resulting configuration into service. Conversely, an accessible component need not make the whole integrated system independently supportable. Current permissions, costs and qualifications remain unknown; safety validation is a possible additional constraint, not a disclosed NHS condition in these notices.

| Framework object | Honest mapping | Additional evidence needed |
| --- | --- | --- |
| **P2.3 installed obligations** | Support must be compatible with an existing configuration and continuity obligation. | Which obligation persists, which release it blocks, and which competent alternatives remain feasible. |
| **P2.3 final legacy exit** | A question to investigate; not observed in this procurement. | A shared validation requirement that disappears only after the last customer's migration, with identifiable beneficiaries and freed resources. |
| **P2.3 migration transfers** | No minimum subsidy or retirement benefit can be calculated. | Net moving costs, nonoverlapping claims on the same gain, consent rights and financing on the actual migration dates. |
| **P2.J2 private-cost screening** | Sole-maintainer procurement is not the paper's final-offer migration game. | Private moving costs, sponsor gain, information, offer commitment and an expiring opportunity. |
| **P2.4 / P2.J1 equivalent access** | A replacement offer is comparable only if timing, lawful access, qualification and service are equivalent. | A usable alternative quote, transferable rights and a financeable transition; an interface label alone is insufficient. |

These boundaries follow [Paper 2 §5 and §§6–8](../../papers/autonomous_firm/The_Production_of_Capability.md) and the [canon's cross-paper seam audit](../portfolio/CANON.md). Generic maintenance dependence must not be relabeled as empirical proof of the last-customer discontinuity, inefficient screening, or an equilibrium access price.

The later replacement PIN is useful negative discipline: an incumbent support constraint does not eliminate consideration of replacement. The PIN itself establishes no executed change in the feasible menu. [S4, II.1.4 and II.2.4][S4]

## 3. Workstreams F/G and Paper 1: continuity through repair and qualification

Workstream F owns the hospital's organization, operating authority and capacity to implement a transition. Workstream G owns the provider/operator roles, support and access rights, asset control and distribution of costs. Their common object is a physically delivered, accepted service under a defined window, as specified in the [program design](../../RESEARCH_PROGRAM_DESIGN.md).

### The accepted-service boundary

**Conditional mechanism, not observed NHS operating history.** For a task with a binding clinical delivery window, an AGV failure can require immediate dispatch of a competent human porter or another eligible vehicle if waiting for restoration would miss that window. This conclusion needs a due task, a usable route, sufficient qualified fallback capacity and a funding/dispatch decision. If a corridor or lift is unusable for both modes, merely adding porters cannot deliver the task; an allowed alternate route or clinical contingency is needed.

In comparison with a warehouse, the relevant differences are the actual priority classes, permitted buffering, handling/access rules and consequences of missing a delivery window. Warehouses can also be time-critical. Neither all hospital tasks nor all hospital corridors are clinically urgent or sterile. The inspected procurement notices identify no task-level window, failure episode, fallback activation or clinical breach. The claim is therefore a research mechanism with an explicit measurement requirement.

| State or event to record | Why it matters economically |
| --- | --- |
| Fault and withdrawal from dispatch | Starts the unavailable-capacity interval; retain the failure cause and affected routes. |
| Mechanical repair completed | Ends repair work, but need not authorize service. |
| Applicable functional/safety and cleaning checks | May consume specialist capacity, supplies and time; whether they apply is presently unknown. |
| Authorized return to dispatch | Marks eligibility for the specified configuration, load and route. |
| First subsequent accepted delivery | Confirms an accepted output. Time since release may include demand or dispatch waiting and must not all be classified as technical downtime. |
| Invoice, credit and cash settlement | Allocates a dated financial claim; it does not itself move a load or restore capacity. |

Use actual elapsed event times. Add repair, checking and cleaning durations only where the protocol makes them sequential; overlapping activities require a critical-path account. A single average repair time cannot recover the joint delay distribution or its tail.

[Paper 1 §3 and its cash/acceptance foundations](../../papers/learning_and_capital/README.md) distinguish doing work, passing a target test, delivering accepted output and receiving cash. An uptime promise, call-out response time, maintenance-fee credit and a clinically timely delivery are different contractual objects. Eventual repair or a credit is not evidence of continuity. A human may deliver while an AGV remains unqualified; that fact alone would establish neither a robot qualification incentive nor a binding liquidity wedge.

The accounting question is who can commit the resources **before** fallback or requalification is needed. Keep the hospital's payments, the maintainer's receipts/costs and the operator's retained labor distinct. Only incremental paid porter work is an incremental cash expense; opportunity cost and already funded wages require separate treatment. A maintenance price cannot stand in for any of these quantities.

## 4. Exact null inventory and identification limits

The companion JSON contains **42 parameter values equal to null**, one for each row N01–N42 below, plus **four source-hash nulls**. Its **total JSON literal-null count is 46**. Each parameter uses the existing Lane 4 shape `{value: null, reason, needed_observation}`. The tables reproduce the exact keys, reasons and required evidence; entries can be multidimensional record families, not estimated scalar coefficients.

All proposed FOI releases, annexes, logs, payroll records and contract comparisons below are a **research protocol only**. No request, correspondence, registration of interest, access change or field activity is authorized or performed. A record might not exist publicly, might be redacted, or might remain insufficient for identification. No placeholder is zero, a proxy or a synthetic estimate.

### Contract, access and switching

| ID | Parameter key under `unidentified_parameters` | Value | Why unidentified | Additional public record or identification requirement |
| --- | --- | --- | --- | --- |
| N01 | `service_commencement_date` | `null` | V.2.1 reports contract conclusion; it does not specify the date maintenance service began. | A published commencement notice, signed service schedule or released first-service record for this exact AGV contract. |
| N02 | `executed_scope_and_amendments` | `null` | The notices do not supply the signed maintenance specification, complete asset coverage or subsequent variations. | The executed scope, exclusions, asset schedule and dated amendment/termination register, if publicly released. |
| N03 | `itemised_maintenance_tariff_and_payment_timing` | `null` | The aggregate award value does not disclose recurring charges, call-out/parts prices or invoice due dates. | A released pricing schedule and invoice terms distinguishing preventive work, reactive work, software, spares and options. |
| N04 | `actual_invoices_and_cash_payments` | `null` | An award value is neither an invoice ledger nor evidence of money paid. | Public expenditure or FOI-released invoice and payment records joined by contract, payer, service period and settlement date. |
| N05 | `vendor_attributable_cost_and_margin` | `null` | No attributable supplier labor, parts, overhead allocation or realized margin is disclosed. | Public audited contract cost/receipt disclosure with allocation rules; hospital payments alone cannot identify vendor margin. |
| N06 | `current_firmware_software_access_rights` | `null` | Historical AGV software/IP restrictions do not disclose the rights, diagnostic access or third-party licenses operative under the 2025 award. | Released current software/firmware licenses, diagnostic and adapter access terms, maintenance authorization and modification rights. |
| N07 | `firmware_unlock_reservation_price` | `null` | No AGV firmware-unlock requirement, offered fee or minimum acceptable license price is disclosed; the historical PTS dongle is not AGV evidence. | A public binding AGV access offer and qualifying conditions could bound obtainable access cost; minimum willingness to license needs further disclosed incentive evidence. |
| N08 | `third_party_parts_access_and_lead_times` | `null` | The historical mixture of open-market and bespoke parts gives no current bill of materials, qualified substitutes, prices or lead times. | A released current parts/approved-substitute list, sourcing permissions and dated order-to-availability records. |
| N09 | `qualified_alternative_support_offer` | `null` | The buyer's sole-maintainer rationale does not supply a service-equivalent third-party offer with lawful access and demonstrated eligibility. | Published alternative bids or market-testing records joined to licenses, qualification results, staffing and enforceable service commitments. |
| N10 | `switching_integration_and_requalification_cost` | `null` | Disruption is described qualitatively; switching, interface adaptation, training, qualification and parallel-service expenditures are absent. | A published replacement or support-transition business case with itemized integration, qualification, training and continuity budgets and outturns. |
| N11 | `switching_service_disruption_distribution` | `null` | No dated transition, outage duration, affected-load distribution or realized replacement is established. | Released transition plans and event logs showing route closures, operating overlap, accepted deliveries and recovery times, including failed transitions. |
| N12 | `last_legacy_obligation_release_gain` | `null` | An incumbent maintenance constraint does not establish P2.3's shared gain from the final legacy customer's exit. | A disclosed configuration-retirement decision linking final exit to otherwise unavailable releases and dated beneficiary gains under competent alternatives. |
| N13 | `shared_validation_capacity_released` | `null` | The record gives no shared test obligation or validation hours freed only after final migration. | Released configuration/test dependency maps and resource calendars before and after the final obligation is retired. |
| N14 | `customer_migration_costs_and_consent_rights` | `null` | No site-level net moving costs, legacy vetoes or enforceable migration/sunset rights are disclosed. | Released migration agreements, consent rights and net site transition costs, retaining adapters, outside testing and continued legacy support as alternatives. |
| N15 | `capture_shares_and_funded_transfers` | `null` | The award does not identify nonoverlapping retirement-benefit claims, conditional transfers or a financeable P2.3 minimum subsidy. | Public beneficiary/claimant and contingent-transfer records with payer-specific funding dates; joint gain and migration costs would also be needed. |
| N16 | `private_cost_distribution_and_final_offer_commitment` | `null` | No private moving-cost types, type probabilities, known sponsor gain or binding final migration offer are observed. | Disclosed offer/rejection histories and information/commitment rules; private-type distributions may remain unidentified even after public records improve. |

### Operations and accepted service

| ID | Parameter key under `unidentified_parameters` | Value | Why unidentified | Additional public record or identification requirement |
| --- | --- | --- | --- | --- |
| N17 | `fleet_size_vintages_and_configuration` | `null` | The inspected award does not enumerate AGVs, ages, supported configurations, routes or interfaces. | A released asset/configuration register tied to the maintenance scope and effective dates. |
| N18 | `reserve_fleet_size_and_ratio` | `null` | No active-versus-reserve inventory or denominator convention is disclosed. | A dated inventory separating duty robots, ready eligible reserves, charging units and unavailable units, with the ratio denominator defined. |
| N19 | `task_mix_and_arrival_process` | `null` | The procurement disclosures do not report transport requests by load, route, priority or arrival time. | De-identified released dispatch/request logs with route and load categories, urgency and demand timestamps. |
| N20 | `clinical_delivery_deadlines_and_acceptance_rules` | `null` | No site-specific clinical delivery windows, recipient acceptance rules or permitted substitutions appear in the inspected notices. | Released service specifications and acceptance/priority rules for each transport class and route; no patient-level identifiers are required. |
| N21 | `accepted_service_throughput` | `null` | A maintained or installed robot is not a count of timely accepted deliveries. | Joined dispatch, arrival, recipient acceptance, rejection and cancellation logs over a disclosed exposure window. |
| N22 | `fault_arrival_rate_by_failure_mode` | `null` | There is no event count, operating exposure or classification of mechanical, software and infrastructure faults. | FOI-released maintenance/fault logs with exposure hours, fleet configuration, failure cause and all censored or unresolved events. |
| N23 | `correlated_corridor_lift_and_controller_outages` | `null` | No joint history identifies shared route, lift, controller, power or contamination disruptions. | Synchronized robot, building-system and route-access logs identifying common-cause outages and which alternatives remained permissible. |
| N24 | `fault_to_mechanical_repair_duration_distribution` | `null` | Neither incident-specific repair durations nor their censoring and failure-mode mix are published. | Released fault, dispatch-withdrawal, technician-arrival and repair-completion timestamps with unresolved cases retained. |
| N25 | `postrepair_safety_requalification_protocol_and_duration` | `null` | No applicable safety/functional requalification rule, responsible signatory or elapsed completion distribution is disclosed. | Released return-to-service procedures and signed test/release records linked to each repaired configuration and task. |
| N26 | `infection_control_release_protocol_and_duration` | `null` | No AGV-specific infection-control or sterile/controlled-route requalification requirement or delay is disclosed. | Released applicable cleaning/access protocol and clearance timestamps, explicitly including cases where no additional clearance is required. |
| N27 | `repair_to_requalification_to_accepted_service_duration_distribution` | `null` | The joint sequence after repair, including overlapping checks, release and first accepted service, is unobserved. | Linked repair, cleaning, test, authorization and first-accepted-delivery timestamps; record stage overlap, failures, waiting and censoring. |
| N28 | `uptime_target_measurement_and_exclusions` | `null` | No enforceable availability target, denominator, observation window or exclusions are given. | A released uptime SLA annex with scheduled service hours, excluded events, aggregation rules and audit method. |
| N29 | `response_and_restoration_sla_deadlines` | `null` | No response, temporary-restoration, permanent-repair or accepted-service deadline is disclosed. | The released SLA defining each trigger, clock, priority class, pause rule and restoration/acceptance condition. |
| N30 | `unredacted_sla_penalty_schedule` | `null` | The public notice contains no penalty/service-credit schedule, liability cap or allocation of fallback costs. | An unredacted publicly released SLA/remedies annex with caps, exclusions, credit calculation and fallback-reimbursement provisions. |
| N31 | `actual_sla_breaches_credits_and_collections` | `null` | No performance report identifies realized breaches, claims, credited invoices or collected remedies. | Released incident-level SLA reports, claims decisions, invoices and credit/payment dates joined to the same failure. |
| N32 | `fallback_activation_and_porter_hours` | `null` | Neither urgent manual fallback nor its frequency, staffing hours or retained duties is observed in these notices. | Released contingency dispatch and porter roster/overtime records linked to AGV incidents, accepted tasks and competing duties. |
| N33 | `private_porter_fallback_labor_cost` | `null` | No incremental hospital porter, overtime, agency, supervision or displaced-work cost is disclosed. | Released payroll/overtime or agency expenditure joined to incremental fallback hours; separate retained wages, incremental payments and opportunity cost. |
| N34 | `feasible_fallback_capacity_and_route_access` | `null` | No competent fallback capacity, staffing eligibility or usable alternative route is established. | Released contingency plans and incident records showing available staff, load-handling eligibility, route permissions and delivery performance. |
| N35 | `missed_delivery_consequences_and_service_loss` | `null` | No missed clinical window, loss valuation or attributable consequence is measured. | De-identified service-exception records and a disclosed valuation/priority rule; distinguish operational delay from any independently adjudicated clinical effect. |
| N36 | `clearance_testing_and_cleaning_capacity` | `null` | No tester/cleaner staffing, clearance queue, protected reserve zone or shared release bottleneck is disclosed. | Released staffing/resource calendars, clearance queues and zone/route eligibility of reserves during incidents. |
| N37 | `payer_specific_cash_and_fallback_funding` | `null` | The award value does not reveal spendable cash, encumbrances or who can fund maintenance, qualification and immediate fallback on each date. | Released budget/authority and dated cash-obligation records by payer, including ring-fenced continuity funds and permitted transfers. |

### Identification and decision effects

| ID | Parameter key under `unidentified_parameters` | Value | Why unidentified | Additional public record or identification requirement |
| --- | --- | --- | --- | --- |
| N38 | `causal_maintenance_exclusivity_price_effect` | `null` | One awarded contract with unmatched scope and absent counterfactual bids identifies no causal lock-in premium or supplier rent. | Matched renewal/transition records with credible variation in support access and comparable quality, scope, age, timing and selection. |
| N39 | `optimal_reserve_ratio` | `null` | Failure dependence, eligible reserves, service-loss costs, restoration delays and fallback alternatives are unobserved. | Jointly identify or bound demand, failure/release laws, reserve and fallback costs and acceptance constraints before comparing complete continuity policies. |
| N40 | `accepted_service_marginal_product_of_robot_capital` | `null` | Neither a service panel nor a matched additional-capital counterfactual is available. | Comparable service windows with known robot/reserve changes, staff and route constraints, accepted outcomes and incremental resource cost. |
| N41 | `causal_requalification_delay_effect_on_fallback` | `null` | No documented protocol change or matched variation isolates requalification delay from fault severity and clinical urgency. | Released protocol/event histories with defensible timing or comparison variation, matched fault/route/priority mix and fallback outcomes. |
| N42 | `comparative_open_fleet_accepted_service_cost` | `null` | No matched, qualified open-fleet maintenance alternative and complete transition/continuity cost have been verified. | Paired public tender/award/renewal records, licenses, qualification and service outcomes with a common cost horizon and explicit switching-cost bounds. |

### Source metadata nulls

| Exact JSON path | Value | Reason and narrowing observation |
| --- | --- | --- |
| `sources[0].exact_source_byte_sha256` — JUN532735 | `null` | Original notice bytes were not captured. A later authorized download of the precise source version would permit a byte hash. |
| `sources[1].exact_source_byte_sha256` — MAR525981 | `null` | Same retrieval boundary; an extracted-text digest would not identify original bytes. |
| `sources[2].exact_source_byte_sha256` — JAN196688 | `null` | Same retrieval boundary; preserve the historical source version and combined-system scope. |
| `sources[3].exact_source_byte_sha256` — DEC545225 | `null` | Same retrieval boundary; preserve the PIN as a prospective record. |

The packet establishes a disclosed procurement institution and a historical support-access mechanism. It does not identify a markup, private reservation value, causal exclusivity effect, service reliability, causal learning return, actual fallback burden or optimal reserve policy. The 42 parameter nulls are new NHS record families; they do not revise the frozen six packets' 93 parameter nulls or their scope.

## 5. Mandatory exploration and alternative methods — non-binding

This section proposes Robotics Economics research within the same physical support and accepted-service decision. It changes no frozen proposition, schedules no work and grants no authority to obtain nonpublic records.

### A. Paired public procurement: narrow the feasible outside option

**First choice:** compare a closed-OEM hospital AGV maintenance renewal with a genuinely contestable hospital maintenance renewal. The strongest pair would be the same hospital and comparable assets before and after a documented change in support access, with a matched hospital retaining closed support as a comparison. An open-fleet greenfield equipment tender can inform replacement, but cannot be compared directly with a maintenance-only award.

A VDA 5050 or Open-RMF requirement is a discovery filter for candidate tenders, not proof of open maintenance competition. VDA 5050 standardizes fleet-control/robot communications; its scope excludes safety and other infrastructure interfaces and does not allocate maintenance responsibility. Open-RMF supports heterogeneous fleets and building interfaces. Neither by itself supplies a license to repair firmware, obtain spares or certify a hospital installation. [VDA 5050 v3.0.0, §2][M1]; [Open-RMF project description][M2]

No matched open hospital award has been verified in this packet. The following protocol therefore supplies an identification design rather than an estimated comparison.

| Matching requirement | Public records that would make the comparison useful |
| --- | --- |
| Existing assets and exposure | Fleet count, age, configuration, tasks, shifts and route/infrastructure dependencies. |
| Complete support bundle | Preventive/reactive work, software, spares, call-outs, staffing and liability allocation. |
| Same accepted service | Priority windows, restoration/return-to-service rules, uptime definition, exclusions and fallback. |
| Common economic basis | Currency, VAT treatment, disclosed duration, options, escalation and consistent valuation date. |
| Feasible switch | Diagnostic/firmware/parts rights, adapters, qualification authority, transition and parallel-service plans. |
| Actual choice set | Eligible bidders, offers and exclusions, rather than an interoperability slogan. |

**A useful bound without vendor cost data.** Let \(P_A\) be a binding public offer for an actually available, service-equivalent alternative over the same horizon. Let \(K\) include its incremental switching, integration, requalification and continuity cost not already in \(P_A\), plus all other buyer-cost differences relative to retaining incumbent support. Compare both choices on the same complete net-cost basis: cancel genuinely common retained costs and include differential operating labor, energy, software charges, disposal costs and residual asset value. Undisclosed differences remain null. If defensible public records give \(K\in[K_L,K_U]\), then the alternative's cost on that common net basis satisfies

\[
C_A\in[P_A+K_L,\;P_A+K_U].
\]

Under matched quality, lawful access, feasible funding and a buyer able to choose the cheaper complete service, the buyer's indifference price for retaining the incumbent is \(C_A\). This bounds the outside-option ceiling relevant to a renewal; it does not identify the incumbent's marginal cost, margin or economic rent. If access, funding or qualification makes the alternative infeasible, its quoted price supplies no such finite bound. If \(K\) is undisclosed, it remains null.

For a stronger causal design, track several renewal cycles and a verified access change alongside comparable unchanged systems. Any comparison of changes must address replacement age, asset quality, service scope, prices, demand, procurement rules, concurrent investment and endogenous switching. A raw difference between award values is descriptive. A model name or an estimator does not repair missing counterfactual support.

**Decision-changing observation:** a lawful, qualified and fundable alternative supporting the installed fleet at comparable accepted service would narrow maintenance dependence more directly than another robot deployment announcement.

### B. Infection-control requalification and the reserve fleet

**Hypothesis conditional on an applicable local protocol.** A mechanically repaired unit might require cleaning, functional testing, route-specific clearance or an authorized sign-off before dispatch. That creates a possible difference between repaired capital and service-eligible capital. The notices do not establish such a protocol or a sterile-corridor delay at NHS GGC.

For a fixed duty fleet, define the reserve ratio using **ready, task- and zone-eligible spare units divided by required duty units**; keep charging, damaged and unqualified machines out of that numerator. No NHS numerator or denominator is supplied.

Holding demand, delivery windows, exogenous idiosyncratic fault realizations, route availability, reserve eligibility and the service-reliability target fixed, adding a nonnegative return-to-service delay weakly reduces available capacity on the same event history. Under these restrictions, reserve capacity required to meet the same reliability target cannot fall. This is a conditional capacity comparison, not an estimated optimum or a new signed theorem.

The economically optimal robot reserve ratio need not rise. The hospital can change the mix of eligible spares, retained porter capacity, replaceable modules, cleaning/test resources, dispatch priorities and zone-separated inventory. The comparison must price the complete continuity arrangement, including the tail of delays and the cost of unmet accepted service.

Two mechanisms can overturn a naive spare-robot response:

1. **Common infrastructure failure.** Extra robots share the blocked lift, corridor, controller or power supply. They cannot remove that bottleneck. A human alternative likewise needs an allowed route.
2. **Shared clearance capacity.** Extra repaired robots may queue for the same cleaner, test bay or authorized signatory. A ready spare held in the appropriate zone can differ economically from an identical unqualified spare; adding clearance capacity may outperform buying another vehicle.

A further test is whether zone-separated reserves protect service by reducing cross-zone requalification exposure, while fragmenting pooling and increasing idle capital. The sign depends on route eligibility, contamination/common-cause risk, demand covariance and the availability of funded porters. None is calibrated here. Publicly released timestamps and contingency records named in N18–N36 would distinguish these accounts.

The comparison with industrial warehousing should hold actual restoration and service rules constant wherever possible. Sector names alone do not establish different reserve needs.

### C. Next high-signal disclosure: GreenBox–Symbotic Exhibit 10.3

Prepare a **separate future Wave 7B/8 boundary note**, subject to its own assignment, around the physical project and its acceptance/payment clocks. Preserve [greenbox_exol_jv.json](greenbox_exol_jv.json) byte-for-byte at this input revision; its SHA-256 is `d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e`, with 14 parameter nulls.

The filed master agreement identifies project schedules and milestone arrangements in §1.4(c), scheduling in §1.5, acceptance criteria/procedures in §§2.1–2.2 and invoicing/disputes in §§9.2–9.3. Some periods and incorporated project information are omitted from the public version. These are contractual rules, not dated site outcomes. [Executed Exhibit 10.3, 23 July 2023][M3]

Build an event ledger with five distinct clocks:

| Clock | Field to join at one named project | Frozen null that a new disclosure might narrow |
| --- | --- | --- |
| Physical readiness | Installation/configuration, test start and results | `site_test_criteria_and_realized_acceptance` |
| Contractual acceptance | Preliminary/final notices, receipt, confirmation, dispute or deemed acceptance | `site_test_criteria_and_realized_acceptance` |
| Liability and invoice | Applicable milestone schedule, amount, invoice and due date | `site_milestone_amounts_and_settlement_dates` |
| Cash and funding | Actual receipt/disbursement, legal payer and available funding before each outlay | `project_cash_prefixes_by_legal_payer` |
| Accepted downstream service | Subscriber deliveries, acceptance, rejection and exceptions | `subscriber_tariff_and_realized_throughput` |

**Highest-signal target:** a publicly filed executed site SOW or amendment containing the milestone and acceptance schedules, ideally joined to a public acceptance/dispute or payment record. A fresh corporate aggregate alone does not recover the missing project panel.

Pre-register a clause-to-event extraction and distinguish preliminary acceptance, final acceptance and deemed acceptance. Track any extension or dispute trigger without guessing a redacted interval. A facility opening, an engineering test, a contractual acceptance date, an invoice and spendable cash are different observations; the ledger must retain each independently. Service to subscribers also needs its own acceptance measure.

The future note should contain a delta table: **frozen null key → new public source and locator → narrower claim/bound → remaining null**. Do not rewrite the original null count, use corporate revenue as site cash, or infer actual acceptance from a contractual mechanism. Any proposed economic bound stays local to the new note pending independent review and steward approval.

### D. Public-procurement auditability across Workstreams H and J

The monetary discrepancy and the separate discontinued procedure expose a reproducibility constraint on robotic deployment evidence. A digital extraction that collapses portal identifiers, replaces conflicting fields with a fluent explanation or treats every notice as an additional award can manufacture a point cost even when its arithmetic is exact. Preserve source, notice stage, field label, units, date and unresolved alternatives.

For **Workstream H**, this is a test of auditable digital support for robotics research and fleet/enterprise decisions: extraction should maintain separate software/diagnostic rights, configured hardware, release authority and accepted output. For **Workstream J**, the same provenance and event-joining discipline applies to quadruped/drone support, repair, mission acceptance and payment. The [program design, §§11 and 13](../../RESEARCH_PROGRAM_DESIGN.md) requires explicit source/target conditions and shared actor/system/resource/rights/evidence records.

An epistemic interval is warranted only when its endpoints bound the **same defined quantity** under explicit coverage, missingness or event-order assumptions. Here the honest representation is an unresolved set of labeled notice fields, with no identified cost interval. Neither GBP 351,621.11 nor GBP 800,000 becomes actual spending or a counterfactual bid. The NHS case remains F/G hospital-AGV evidence; only the audit method transfers to H/J, without transferring prices, reliability, clinical requirements or embodiment classifications. None of the 42 economic nulls is narrowed by the documentary patch.

## 6. Reproducibility and handoff

The W7-3A revision changes only this note and its companion JSON and adds the [point-by-point author response](../../reviews/w7_nhs_ggc_agv_response.md). The six v1.0 packets are four files in `research/evidence/`, plus `research/portfolio/empirical_target_symbotic.json` and `research/recursive_firm/operational_anchor_robin.json`; their different paths are preserved.

Validation consists of strict JSON parsing, recursive literal-null counting, nonempty reason/needed-observation checks for all parameter entries, exact one-to-one agreement with the note's null table, source-ID/locator checks and a complete Git-tree comparison to the pinned base. The publication receipt must report SHA-256 hashes for all three changed files and the exact remote branch HEAD. Relative to revision parent `21b02941e8b0a436044e12415cfc0818bc3fe3fd`, changes must be confined to the two NHS deliverables and the new author response. The six frozen evidence packets must remain byte-identical, and this task must not update main.

No solver, oracle, NumPy sweep, model estimation or new verifier is required or authorized. Read-only research and quality review do not certify a scientific gate. The next falsifiable question is whether a documented alternative can supply the same lawful, qualified hospital service through transition at a disclosed complete cost.

## Sources

### Public procurement disclosures used in the JSON

- **S1 — NHS GGC, successful AGV maintenance award:** [PCS JUN532735][S1], published 17 June 2025; I.1, II.1.1/II.1.7/II.2.3, IV.1.1, V.2.1–V.2.4, VI.5.
- **S2 — NHS GGC, same-family AGV maintenance VEAT:** [PCS MAR525981][S2], published 13 March 2025; II.1.4, IV.1.1, V.2.1 and notice-family header.
- **S3 — NHS GGC, combined AGV/PTS support antecedent:** [PCS JAN196688][S3], published 9 January 2015; II.1.4 and VI.2.
- **S4 — NHS GGC, possible AGV replacement consultancy review:** [PCS DEC545225][S4], published 9 December 2025; II.1.4, II.2.4 and II.3.
- **S5 — NHS GGC, separate discontinued AGV procedure:** [PCS MAR525963][S5], published 13 March 2025; header, II.1.1, IV.2.1, V, V.1 and VI.3–5. Supplemental provenance ledger only.
- **S6 — NHS GGC, Sell2Wales corroborating VEAT with conflicting fields:** [MAR505473][S6], published 26 March 2025; header/summary, II.1.1, II.1.6–7, V.2.1, V.2.3–4 and VI.3–5. Supplemental provenance ledger only.

### Technical and contractual references for the non-binding methods section only

- **M1 — VDA 5050 v3.0.0, March 2026:** [official specification, §2 Scope][M1]. Used to delimit what an interface requirement establishes.
- **M2 — Open Robotics:** [Open-RMF project description][M2]. Used for the fleet/building-interface distinction; no hospital procurement outcome is inferred.
- **M3 — GreenBox Systems LLC / Symbotic LLC:** [Master Services, License and Equipment Agreement, Exhibit 10.3][M3], dated 23 July 2023. Used to frame a future source-specific event-ledger protocol; the frozen packet remains authoritative for its existing observations and 14 nulls.

[S1]: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532735
[S2]: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525981
[S3]: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN196688
[S4]: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC545225
[S5]: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525963
[S6]: https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=MAR505473&catID=
[M1]: https://www.vda.de/dam/jcr%3A09f03b91-13e2-4db3-bf30-4f221710071b/VDA5050_EN.pdf
[M2]: https://www.open-rmf.org/
[M3]: https://www.sec.gov/Archives/edgar/data/1837240/000119312523191837/d518855dex103.htm
