# W7-3A author response — NHS GGC AGV documentary minor revision

**Disposition:** NHS1 and NHS2 addressed for independent re-review. No new empirical identification or Gate C+ pass is claimed.

**Assigned branch:** `lane4/w7-evidence-nhs-agv`.
**Sole revision parent:** `21b02941e8b0a436044e12415cfc0818bc3fe3fd`.
**Frozen main base:** `ba1ce23591f8d0a398261db6e44dd64fff3c9728`.
**Revision date:** 30 November 2026.

## 1. Review input and provenance

Read the complete [published independent referee report](https://github.com/amarmurray/robotics-economics/blob/5b8d807497a57b813d63ea40609040305d3d2a29/reviews/w7_nhs_ggc_agv_referee.md) on `review/w7-3-nhs-agv-evidence-audit` at exact commit `5b8d807497a57b813d63ea40609040305d3d2a29`. Its SHA-256 was verified as `cd8a62ee0912e315ded08699356abdcfa5460215961ee8b04a48a4b4d1aac2a5`, and its verdict is **MINOR REVISION** with the two documentary requirements NHS1 and NHS2.

The dispatch identifies original reviewer provenance `b5e62e76352c447e1c5bbb8d4b239dec3a7a3d5e`, with sole parent `ba1ce23591f8d0a398261db6e44dd64fff3c9728`. The authorized connector returned **404 Not Found** for that historical commit and its report path. This response preserves that supplied provenance without claiming to have verified the unavailable original object or its parent. The published report at `5b8d807` is directly accessible and matches the pinned report digest. No denied route was retried.

The assigned candidate branch was verified at `21b0294` and checked out cleanly at that exact commit. Remote main had independently advanced to `1da16246a4720d35e735ffe062420cdb492c09aa` at session start. This patch retains the assigned parent; it neither incorporates nor changes main.

## 2. NHS1 — Separate discontinued procedure and successful award

**Requirement.** Add MAR525963 with its exact identity, non-award status and locator, and distinguish it from MAR525981/JUN532735 and DEC545225.

**Change.** Added `provenance_disambiguation.notice_records.MAR525963` in [the JSON](../research/evidence/hospital_agv_nhs_ggc.json):

| JSON key suffix | Documentary content and locator |
| --- | --- |
| `procurement_ocid.value` | `ocds-r6ebe6-0000793231`, portal header OCID. |
| `notice_type.value` and `publication_date` | Incomplete-procedure contract award notice, published 13 March 2025, header. |
| `reported_fields["II.1.1"]` | GGC0952 reference. |
| `reported_fields["IV.2.1"]` | Preceding publication `2025/S 000-009242`. |
| `reported_fields["V"]` and `reported_fields["V.1"]` | No award; procedure discontinued. |
| `reported_fields["VI.3"]` | Notice-level SC reference 793267, distinguished from procedure 793231. |

Source: [PCS MAR525963, header and cited sections](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525963).

The same ledger separately records `MAR525981`, `JUN532735` and `DEC545225`. `procedure_separation_rule` confines discontinuation to procedure `ocds-r6ebe6-0000793231`; it assigns no awarded value or zero-cost estimate to the non-award. MAR525981 and JUN532735 share `ocds-r6ebe6-0000793262`. JUN532735 identifies the successful outcome and preceding publication `2025/S 000-009315`. DEC545225 remains the separate prospective procedure `ocds-r6ebe6-0000817975`.

**Markdown locations.** [Boundary note §1](../research/evidence/NHS_GGC_AGV_BOUNDARY_NOTE.md): the expanded notice comparison table; **“NHS1 — Procedure identity and the successful-award selection”**; and source entry **S5**.

**Source-backed dispatch correction.** [MAR525981 II.1.1, header and V.2.3](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525981) give **GGC0952 / VEAT / Aerocom (UK) Limited**. The dispatch's GGC0972/cleaner wording is not supported and is not inserted. JUN532735 is the successful-award notice. The revision does not infer that discontinuation terminated that successful award.

## 3. NHS2 — Preserve both Sell2Wales values and the conclusion date

**Requirement.** Add MAR505473 II.1.7, V.2.4 and V.2.1, with no speculative accounting or date reconciliation.

**Change.** Added `provenance_disambiguation.notice_records.MAR505473`, using [the official Sell2Wales notice](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=MAR505473&catID=), portal OCID `ocds-h6vhtk-04ecd0`.

| Exact JSON suffix under that record | Preserved reported field |
| --- | --- |
| `reported_fields["II.1.7"]` | Procurement total, GBP **800,000.00**, excluding VAT; exact decimal string `800000.00`. |
| `reported_fields["V.2.4"]` | **Total value of the concession/lot**, GBP **351,621.11**, excluding VAT; exact decimal string `351621.11`. |
| `reported_fields["V.2.1"]` | Conclusion `29/11/2024`; ISO date `2024-11-29`. |
| `reported_fields["II.1.6"]` | Contract not divided into lots. |
| `publication_date` and `reported_fields["VI.5"]` | Portal publication 26 March 2025 and dispatch 13 March 2025, recorded separately. |
| `reported_fields["VI.3"]` | PCS procedure 793231 cross-reference, retained without replacing the Sell2Wales OCID. |

The ledger also records both amount fields and the conclusion date separately for MAR525981 and JUN532735. `source_selection_rule` selects JUN532735's **reported successful-award fields**, because the notice records an awarded outcome and its own II.1.7/V.2.4 agree. It does not label the conflicting fields false or corrected. `observed_institutional_features[1].observation` now explicitly points to this disambiguation ledger.

`reporting_discrepancy` retains the unresolved conflict. It rules out unsupported extra-lot, option, discount, VAT/maintenance, additional-purchase, prior-payment or clerical-error explanations. A reported procurement total is not established as a spending ceiling. No difference, average, extra award or actual-cost estimate is calculated.

**Markdown locations.** Boundary note §1, **“NHS2 — The two values and conclusion-date discrepancy”**, has a side-by-side table for MAR505473, MAR525981 and JUN532735 with exact section labels, amounts, VAT basis and dates. Source entry **S6** and the revised retrieval/null-preservation paragraph explain the separate provenance ledger.

## 4. Framing, auditability and null preservation

The candidate had a source-attributed successful-award observation, rather than a scalar top-level canonical cost. The revision makes its selection rule and contradictory source fields directly inspectable. All values remain notice- and field-specific.

Boundary note **§5D, “Public-procurement auditability across Workstreams H and J,”** links the discrepancy and non-award to reproducible digital extraction and to joined support/mission/payment evidence, following [program-design §§11 and 13](../RESEARCH_PROGRAM_DESIGN.md). The hospital case remains F/G evidence; only the audit method transfers to H/J.

The pair of amounts is not presented as an expenditure interval. Such an interval needs endpoints that bound the same defined quantity under stated coverage or event-order assumptions. Those assumptions are unavailable here, so the appropriate representation is an unresolved set of documentary statements. This clarification prevents the requested auditability discussion from turning an unknown economic parameter into a false bound.

The complete `unidentified_parameters` object and complete four-entry `sources` array match the parent **verbatim in their values and strings**. This preserves every `reason`, `needed_observation` and `hash_null_reason`. The supplemental ledger's `null_reason` explicitly explains why the new documentary fields resolve none of the economic nulls.

| Integrity check | Result |
| --- | ---: |
| Parameter entries with literal-null value | **42/42 preserved** |
| Original source-byte-hash nulls and their reasons | **4/4 preserved** |
| All JSON literal-null paths | **46, identical to parent** |
| Note inventory N01–N42 | **42 matching keys, reasons and needed observations** |
| Original source array length | **4, unchanged** |
| Additional nullable fields in the provenance block | **0** |

## 5. Changed-file digests and verification

| File | Candidate SHA-256 | Revised SHA-256 |
| --- | --- | --- |
| `research/evidence/hospital_agv_nhs_ggc.json` | `a098a9d8f7c537bc32ad6c0e01ddb09ea96ffa95692d5a97a413d5ea75ecf056` | `74bb72d2ef624d1726acf7e3e144871b36c3304a33fc81ee79b91b2033ec3bc3` |
| `research/evidence/NHS_GGC_AGV_BOUNDARY_NOTE.md` | `3e824c2a31ae3e6469d748696a9428150723e4b194e6528e3f959b92627b3abe` | `2f713ea9d925ebacc81aee64d7477f4089c33b94e0693bc5a8ea20bdfb33036f` |

This response is the third authorized file, `reviews/w7_nhs_ggc_agv_response.md`. Its digest and the containing commit SHA belong in the external publication receipt; embedding the response's own complete-file digest here would be self-referential.

Validation uses `python3 -m json.tool research/evidence/hospital_agv_nhs_ggc.json`, duplicate-key checking, exact null-path/subtree comparison against the parent, note-table matching, `git diff --check`, and staged `git diff` against both the parent and `ba1ce23591f8d0a398261db6e44dd64fff3c9728`. No Python verifier file is changed or added. The patch is confined to the two NHS files plus this response.

The six actual canonical packet paths at the pinned base are preserved:

| Frozen packet | Unchanged SHA-256 |
| --- | --- |
| `research/portfolio/empirical_target_symbotic.json` | `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958` |
| `research/recursive_firm/operational_anchor_robin.json` | `0567cc2aeb3005168d539d5d98c287b1321303f506034a0b9c8acbe4b6d649c0` |
| `research/evidence/tender_west_bengal_surgical_robot.json` | `95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70` |
| `research/evidence/installed_base_intuitive_surgical.json` | `4495510e8541ebc87e435a7882ccefc1bd8cc5308fa9e09ed001d86407c9a486` |
| `research/evidence/greenbox_exol_jv.json` | `d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e` |
| `research/evidence/fleet_telemetry_waymo.json` | `0f985b40cc50a6c712430ea987c17922c434a10e688d991841954995ac9be1fa` |

Base, parent and worktree bytes were compared directly for these six packets. Read-only source, schema and methods checks support this response; they do not replace the independent referee's re-review. Publication requires exact remote branch and content readback. No main update, merge, solver, oracle, NumPy sweep, outreach, FOI submission, spending or access change is part of this revision.
