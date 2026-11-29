# Paper 2 — The Autonomous and Full-Stack Firm

The sole active manuscript is [The_Production_of_Capability.md](The_Production_of_Capability.md), retaining its existing path with the new canonical title. It unifies timing covariance/hourly RaaS, deadline learning peaks, legacy release hold-up, three hardware vintages and complementary diagnostic portfolios with manufacturing scale.

The_Autonomous_Firm.md, Choosing_the_First_Deployment.md, When_Faster_Learning_Pays.md, FULL_STACK_FIRM.md and DEPLOYMENT_PORTFOLIOS_AND_DESIGN.md are historical source editions. Their bodies, links, scripts and saved outputs are retained; new derivations go into the canonical manuscript or a named scoped appendix. The original contents of the canonical path are preserved at [input main](https://github.com/amarmurray/robotics-economics/blob/f3a6d0f8146c773ca7906f395f5eb52ec6fac910/papers/autonomous_firm/The_Production_of_Capability.md).

[Full merge and route-out map](../../research/portfolio/CANON.md#paper-2-one-manuscript-five-results). Paper 1 owns general financing and qualification disclosure. Paper 3 owns allocator recursion, deployment-time scaling and dynamic firm boundaries. Dated PDFs remain historical editions; no new PDF equivalence is claimed.

**Working paper v1.0 / Wave 5.** The independent referee at [68e6e9b](https://github.com/amarmurray/robotics-economics/blob/68e6e9becf79957118f6de38521d9461a071fedf/reviews/autonomous_firm_referee.md#5-gate-b-re-review-verdict--2026-11-29) closed Gate B for P2.1–P2.5 after Gate A closure. Their analytical text, [proofs](PROOFS.md) and [core verifier](verify_paper2_core.py) are preserved. New P2.J1–P2.J2 and the bounded Intuitive Surgical integration remain **pending independent scoped Gate B+C audit**. Gate C remains open; the historical `GATE_A_RECORD.json` retains the earlier author-checkpoint status.

| Current reading route | File / section |
|---|---|
| Canonical introduction, core, candidate extensions and institutional mapping | [The Autonomous and Full-Stack Firm](The_Production_of_Capability.md) |
| Competitive secondary access and conditional rights commitment | [P2.J1 proof appendix](P2_J1_SECONDARY_ACCESS.md) |
| Private-cost screening and the last legacy customer | [P2.J2 proof appendix](P2_J2_PRIVATE_LEGACY_COSTS.md) |
| Intuitive Surgical mapping and all sixteen explicit nulls | [Manuscript §9](The_Production_of_Capability.md#p2-gatec) |
| Exact new finite witnesses | [135-line Fraction verifier](verify_p2_journal.py) |
| Scope, provenance and proposed canon changes | [Wave 5 claim record](P2_JOURNAL_RECORD.json) · [Lane 2 handoff](LANE2_HANDOFF.md) |

Both current verifiers pass; exact runtimes and byte hashes are in the handoff. Historical replication scripts and saved results are unchanged and were not rerun. The historical omnibus runner remains incomplete; its existence is not proof of coverage for the new claims.


## Archived source — no execution authority

The following input at f3a6d0f8146c773ca7906f395f5eb52ec6fac910 is preserved for provenance. Its dates, old task queues, one-agent restriction and solver instructions are retired wherever they conflict with AGENTS.md. It is not an active deadline, schedule, lease or standalone-paper assignment.

<details>
<summary>Historical autonomous-firm paper/PDF index</summary>

# Autonomous Firm Theory

How should a firm allocate a teleoperator hour, a robot, or a compute slot when delivering work today changes what its fleet can learn tomorrow?

| Paper | Read on GitHub | PDF edition |
| --- | --- | --- |
| **The full-stack robotic firm** · November 25, 2026 | [Site choice, training and successive hardware generations](FULL_STACK_FIRM.md) · [Replication](replication/capability/full_stack_vintages.py) | [Download](The_Full_Stack_Robotic_Firm.pdf) |
| **When Faster Learning Pays** · November 25, 2026 | [A learning lead, customer deadlines, and rival investment](When_Faster_Learning_Pays.md) · [Exact replication](replication/capability/learning_deadlines.py) | [Download](When_Faster_Learning_Pays.pdf) |
| **The Production of Capability** · November 25, 2026 | [Learning to choose the next test and support an installed fleet](The_Production_of_Capability.md) · [Foundations](replication/capability/check_foundation.py) · [Installed-base replication](replication/capability/installed_base.py) | [Download](The_Production_of_Capability.pdf) |
| **Choosing the First Deployment** · November 22, 2026 · 17 pages | [Allocation, site selection, learning, and competition](Choosing_the_First_Deployment.md) | [Download](Choosing_the_First_Deployment.pdf) |
| **The Autonomous Firm** · November 20, 2026 · 15 pages | [The opportunity cost of learning across digital agents, physical fleets, and human operators](The_Autonomous_Firm.md) | [Download](The_Autonomous_Firm.pdf) |

A useful starting point is the [timing example](Choosing_the_First_Deployment.md#when-the-timing-of-scarcity-changes-the-answer). Keeping average compute load and the chance of a useful demonstration fixed, changing which jobs coincide with a trace reverses the value of collecting it. The [linked procurement example](Choosing_the_First_Deployment.md#when-the-weaker-learner-wins-the-site) asks how that valuation changes when a rival can learn from winning. The papers distinguish conditional model results, motivating observations, and tests that could reject the proposed mechanisms. The numerical examples use illustrative parameters.

## Replication

From the repository root, with Python 3.10 or newer:

```sh
python -m pip install -r papers/autonomous_firm/replication/requirements.txt
python papers/autonomous_firm/replication/run.py
```

The runner checks the November 20 and 22 papers and regenerates their figures. The November 25 papers have four standalone checks using the Python 3.10+ standard library.

```sh
python papers/autonomous_firm/replication/capability/check_foundation.py
python papers/autonomous_firm/replication/capability/learning_deadlines.py
python papers/autonomous_firm/replication/capability/installed_base.py
python papers/autonomous_firm/replication/capability/full_stack_vintages.py
```

To regenerate [Figure 1](figures/full_stack_site_choice.svg) with Matplotlib installed, pass `--figure papers/autonomous_firm/figures/full_stack_site_choice.svg` to the full-stack replication.

The first paper’s six model checks can also run with the Python standard library alone.

| Material | Location |
| --- | --- |
| First paper’s calculations and recorded output | [Six model checks](replication/README.md) · [Reference output](replication/reference_output.txt) · [Original downloadable replication package](Autonomous_Firm_Replication.zip) |
| First deployment and learning over repeated orders | [Site and price choice](replication/deployment/first_site.py) · [Learning dynamics](replication/deployment/learning_state.py) · [Independent policy enumeration](replication/deployment/check_stationary_policy.py) |
| Conditional allocation and competitive effects | [Allocation and two linked auctions](replication/deployment/allocation_and_bids.py) · [Adoption, capacity, and market shares](replication/deployment/competition.py) |

## Related research

[When Capabilities Become Production](https://github.com/amarmurray/robotics-economics/blob/research/assistant-led-expansion-20261117/research/theory_integration_2026_11_17/data_value/WHEN_CAPABILITIES_COMPACT_DRAFT.md) develops the production and qualification argument. [Recursive Firm Theory](https://github.com/amarmurray/robotics-economics/blob/research/recursive-firm-theory/research/recursive_firm/README.md) develops the organization and learning experiments. The links follow the respective working branches. [Dated PDF editions](../README.md) provide a fixed reading copy.

[Original typesetting sources and PDF rebuild instructions](replication/Typesetting_sources.zip)



</details>
