# Canon, ownership and consolidation map

Lane 4 maintains the shared notation, claim ownership and evidence map under the [research charter](../../AGENTS.md). This staging revision uses main `3f7b435d040e7ec0546945bbeb3692752750aabb`. The charter consolidation began at `f3a6d0f8146c773ca7906f395f5eb52ec6fac910` and the original Lane 3 analytical work used `a03659f79395ce9b7d9c06235e660a0d5e704f76`.

## Exactly three active manuscripts

| Lane | Canonical title and file | Current gate | Boundary |
| --- | --- | --- | --- |
| 1 | [Deploying to Learn, Learning to Deploy](../../papers/learning_and_capital/README.md) | A in progress; B and C pending | Deployment order, payer incidence, contractible target tests, qualification observability and three networks |
| 2 | [The Autonomous and Full-Stack Firm](../../papers/autonomous_firm/The_Production_of_Capability.md) | A in progress; B and C pending | Allocation/timing, deadlines, legacy releases, hardware vintages and diagnostic portfolios |
| 3 | [Recursive Firm Theory](../recursive_firm/README.md) | A closed for the restricted core at `77c3645`. **Gate B OPEN (MINOR REVISION)** — ready for final independent re-review. Gate C pending. <!-- P3_GATE_B_STATUS --> | Successor procedures, evidence, identification, organizational boundaries and activation |
| 4 | Empirical identification and canon stewardship | Cross-cutting support; no standalone monograph | Shared notation, source/claim ownership, prior art, empirical records and duplication prevention |

The other five autonomous-firm drafts are historical source editions. Recursive-branch modules are preserved at the pinned revision as proof/evidence appendices or historical witnesses, with owners below. The dated theory-week syntheses are Paper 3 source appendices. The integrated_firm directory is a frozen verification archive. Old PDFs and ZIPs remain historical editions; equivalence to the newly consolidated manuscript is not certified by their existence.

**One-line status toggle.** The tagged Paper 3 row is the sole live Gate B field here. On independent sign-off for B1, B3 and B7, set that field to `CLOSED` with a link to the signed verdict at its commit. Gate C has its own evidence requirement.

**Review history.** Gate A closed for the restricted core at `77c3645`. The independent review at `b877b19` returned major revision. The `8131e74` addendum on `da72b0b` returned minor revision, resolving B2, B4, B5, B6, B8, B9 and B10. Lane 3's `3f7b435` patch and author checks address the three outstanding objections. [Independent addendum](../../reviews/recursive_firm_referee.md#gate-b-re-review-verdict--november-28-2026) · [Author handoff](../recursive_firm/LANE3_HANDOFF.md#current-minor-revision-scope)

## Source pins

| Source | Revision | Treatment |
| --- | --- | --- |
| Charter source on main | f3a6d0f8146c773ca7906f395f5eb52ec6fac910 | Source of the original manuscript inventory, analytical syntheses and frozen solver records |
| research/assistant-led-expansion-20261117 | 8dba84f45e18fe5896e75cd9a98539e4b87a83fb | Historical production-theory source; import named propositions, not the whole overlapping manuscript |
| research/recursive-firm-theory | af1cabb95772524db1b34dda3b2667a54c203b43 | Historical recursive modules; import/reconcile one canon on main, retain module proofs by immutable links |
| research/theory-week-20261125 | fa572f946a2e0a0615addba3df0b1cfbcf283f6c | Earlier scaffold/register only; the later EVIDENCE_REALLOCATION and LEARNING_GENERALIZATION_STRUCTURE come from main |

Source branches are not parallel current manuscripts and are not bulk-merged or rewritten by this consolidation.

## Paper 1: section-level merge map

| Source | Canonical destination | Disposition / guardrail |
| --- | --- | --- |
| Root README, two-proposition core | Opening and P1.1 / P1.2 | Substantive argument consolidated in Paper 1; root becomes navigation |
| research/theory/qualification_finance.md | P1.1 funding feasibility | Retain full funding-cut proof as scoped appendix; max-flow/min-cut is prior art |
| research/theory/learning_funding_alignment.md | P1.1 savings destination and liquidity corollary | Preserve equal-saving comparison, binding payer and pooling/contracting counterexamples |
| research/theory/qualification_observability.md §1 | P1.1 implementation boundary | Financing a test and inducing a test are different; human fallback and admissible records remain explicit |
| Same file §§2–3 | P1.2 disclosure and bidding | Keep public bid-pricing reversal, private-outcome/private-procedure comparison, disclosed-procedure case and quantity boundary |
| Production branch research/theory_integration_2026_11_17/data_value/WHEN_CAPABILITIES_COMPACT_DRAFT.md, Result 2 | P1.X1 signed coordination–grounding extension | Import the result/assumptions; do not reproduce later portfolio or recursion narratives |
| Production branch same directory COORDINATION_ROUTINE_MODEL_AB.md | P1 proof appendix | Joint-event bounds and counterexample; preserve coordination_routine_exact.js |
| Existing papers/learning_and_capital/README.md §§1–3 | Common primitives and financial capital velocity | Accepted-service units, distinct production/learning/financing relations, commissioning and cash-time occupancy |
| Same paper §§4–8 and appendix | Scoped network appendix | Keep fixed-primitive first-generation propagation here; endogenous successor procedures / multigeneration organization belong to P3 |
| research/workcell_cash_decision.md and model/WORKCELL_COMPARISON.md | Matched-service accounting appendix | The 12-kit / $336 result is synthetic; actual costs, permissions, margins and transfer effects stay null |
| reviews/integrated_firm_referee.md | P1 Gate B antecedent | Preserve all objections; a new independent paper-specific pass is still required |
| integrated_firm quantity/null games | Frozen verification appendix | Cite exact institutional restrictions; no combinatorial chronology in the paper’s main argument |

Main statements to preserve: payer-specific feasibility; the difference between unconditional financing and incentive-compatible payment; customer auditability distinct from rival visibility; bid-pricing versus quantity institutions; signed coordination/grounding interaction; separate cash-time occupancy by claimant.

## Paper 2: one manuscript, five results

Canonical file retains the existing The_Production_of_Capability.md path and adopts the user’s title The Autonomous and Full-Stack Firm.

| Result | Current source sections | Merge destination and boundary |
| --- | --- | --- |
| P2.1 Timing and billed service | Choosing_the_First_Deployment: “What does the firm allocate?”, “When the timing of scarcity changes the answer”; The_Autonomous_Firm: “The fleet pays for coincident errors”, “What an error reduction is worth”, “Fixed hourly prices can penalize speed” | One dated-plan foundation; retain E[I(v−X)_+]−k and the conditions for a covariance shortcut. Hourly price/demand assumptions, minimum billing and per-pick alternatives stay explicit |
| P2.2 Deadline learning peak | When_Faster_Learning_Pays §§1–3; The_Production_of_Capability “How experience produces a method” | Preserve Dg²[(ac)^n−(bc)^n], ordinary-learning baseline, fixed-rival restriction, and retimed orders versus new cohorts |
| P2.3 Installed-base release | The_Production_of_Capability “What a working fleet commits the firm to” through “When a robot is worth more off the line” | Shared release, inquiry, variety, last-site hold-up, T_min and reference-cell choice; preserve separate-release/outside alternatives |
| P2.4 Future vintages and rights | FULL_STACK_FIRM: site choice, force-precursor sensing, later hardware generations, three-vintage paid work, future rights, participation/reuse pricing and future demand | One integrated firm’s partial-equilibrium backward induction; future rights can change the first deployment. Preserve the exact reversal interval and sensor mechanism |
| P2.5 Diagnostic portfolios and scale | DEPLOYMENT_PORTFOLIOS_AND_DESIGN §§1–9; FULL_STACK_FIRM “How learning changes the amount and composition of capital” and “From a factory start to accepted robot service” | Complementary identification, repetition floor, design/quantity, joint-source entry, paid external experiment and capacity boundaries; distinguish starts, conforming machines, commissioned robots and accepted service |

**Routes out of Paper 2.** General financing incidence, balance-sheet/Little’s-Law foundations, procurement exclusion and qualification-disclosure competition go to P1. Allocator revision, endogenous deployment-time scaling, persistent feedback, dynamic make/buy, and DEPLOYMENT_PORTFOLIOS §10’s repeated co-evolution agenda go to P3.

**Do not collapse distinct peaks.** The fixed-deadline learning lead, both-sites-before-tooling speed peak and information-value switching tent have different premises. Similarly, more information raises expected manufacturing in the stated uncapped Gaussian model, while a hard cap or finite batch can reverse the quantity effect without reversing its value.

**Archive treatment.** The complete pre-consolidation [The_Production_of_Capability.md](https://github.com/amarmurray/robotics-economics/blob/f3a6d0f8146c773ca7906f395f5eb52ec6fac910/papers/autonomous_firm/The_Production_of_Capability.md) is immutable historical support. Its marginal instrumented-source and installed-base results remain P2 appendices; investment/source-exclusion and qualification-versus-discovery comparisons route to P1; two-regime persistent feedback routes to P3. Original empirical limitations and replication associations travel with each result. The rewritten path does not erase this source.

**Other archived editions.** The_Autonomous_Firm.md, Choosing_the_First_Deployment.md, When_Faster_Learning_Pays.md, FULL_STACK_FIRM.md and DEPLOYMENT_PORTFOLIOS_AND_DESIGN.md retain their text and links as historical source editions, not independently evolving papers. Dated PDFs/ZIPs remain historical. Future derivations go to the canon or a named proof appendix.

## Paper 3: four pillars and all 16 branch documents

The four pillars are connected by an explicit interface table. P3.5a establishes prepaid fixed-technology activation and funding; P3.5b prices a causal two-generation change in next-inquiry technology. Neither identifies a common empirical parameter nor closes a unified competitive economy. [Pillar interfaces](../recursive_firm/README.md#cross-pillar-interface-table) · [Proof appendix](../recursive_firm/PROOFS.md) · [Disposition of all 16 source documents](../recursive_firm/SOURCE_DISPOSITION.md)

The [Lane 3 handoff, §§A and D](../recursive_firm/LANE3_HANDOFF.md) gives the full proposition-local dictionary and requested shared wording. The [scoped Paper 3 record](../recursive_firm/GATE_A_RECORD.json) governs its current claim scope. The portfolio JSON registers retain their input-version status pending a coordinated update.

All branch paths below are relative to research/recursive_firm/ at af1cabb95772524db1b34dda3b2667a54c203b43.

| Source document | Owning destination | Disposition |
| --- | --- | --- |
| README.md | P3 common argument | Import/reconcile into main research/recursive_firm/README.md; archive the earlier study-by-study presentation |
| organizational_recursion/README.md | P3.1 | Successor-production proposition in canon; three-cohort discriminator and derivations as scoped appendix |
| economic_rl/README.md | P3.1 | Shared state/forecast versus reward definitions; historical training comparisons and nulls remain appendix evidence |
| inquiry/README.md | P3.1 | Experiment-choice appendix; standard conditioning value distinct from causal production of a successor inquiry procedure |
| learning_dynamics/README.md | P3.2 | Scaling and procedure-review proofs; integrate optimized evidence crowdout from main |
| inquiry/audit_location/README.md | P3.3 | Joint novelty/transfer laws and sharp audit-ranking bounds |
| reference_coverage/README.md | P3.3 | Selected admission/retention and independent roster-coverage requirement |
| settlement_learning/README.md | P3.3 | Aggregate-payment permutation symmetry; diagnostic operating variation |
| boundaries/README.md | P3.4 | Portable specification, integration then delegation, speed-premium proof and competent hybrids |
| stack_profile/README.md | P3.4 / shared definitions | Retain necessary organization/state definitions; archive numerical-world narrative |
| stack/README.md | P3 definitions appendix | Common accounts and capacity; archive repeated world narrative |
| network_mpk/README.md | P3 typed-return appendix | Physical MPK versus captured value and cross-firm incidence; P1 owns the general three-network foundation |
| inquiry/deployment_portfolio/README.md | P2.5 | Route diagnostic/source portfolio optimization to P2; P3 cites its interface, not a parallel portfolio paper |
| partition_discovery/README.md | P3.3 source appendix | Preserve dated witness/limits; only derived propositions enter the canon |
| transfer_validation/README.md | P3.3 source appendix | Preserve finite transfer-validation evidence and nulls |
| transfer_validation/ADAPTER_REPAIR.md | P3.3 source appendix | Preserve dated repair witness; no empirical or general theoretical promotion by relabeling |

Additional main sources:

| Source | Destination |
| --- | --- |
| papers/theory_week_20261125/EVIDENCE_REALLOCATION.md | P3.2b optimized source workload and effective hours $\mathcal H'= (H^{free})'+(g_I/g_R-1)(I^{elig})'$ in the mixed interior |
| papers/theory_week_20261125/LEARNING_GENERALIZATION_STRUCTURE.md | P3.3a single-reading product $\tau_e^{str}\lambda_e^{meas}$ and the separate stable-pair repeat design |
| Other theory-week README/scaffold/register | Historical synthesis/proposition appendices; no active dated program |
| research/theory/recursive_firm.md | P3 delegation appendix: standard common-versus-contrast filtering and paid regime-report/calibrated authority; do not discard nonredundant derivations |
| papers/recursive_firm PDFs and branch inquiry PDF | Historical source editions; source-equivalence audit remains open |
| P2 allocator-revision and persistent-boundary sections | P3.1 / P3.4 own the procedure and boundary claims. P2 cross-references their results. |

The four identification failures in P3.3 are distinct. More of the same selected logs cannot automatically repair admission bias, aggregate settlement symmetry, an unknown novelty–transfer joint law or structural reliability confounded with measurement reliability.

## Cross-Paper Seam Audit

| Boundary | Ownership and unresolved empirical test |
| --- | --- |
| P1.1 contracting and pledgeability / P3.5 financing (B5) / P2.3 release hold-up | P1 owns who can fund or induce validation when human fallback earns the same service receipt. P3 admits a fair loan against assignable **ordinary** collections that can bridge operations without pledging a successor receipt. Its autarkic comparison excludes assignment, additional credit and outside funds. P2 owns collective migration when the **last customer on a legacy configuration** frees shared validation capacity. The conditional subsidy $T_{\min}$ needs participation and funds on the migration dates. Document the pledged receipt, credit restrictions, release authority and payer separately. [P1 §3](../../papers/learning_and_capital/README.md#financing-a-test-versus-inducing-the-test) · [B5 proof](../recursive_firm/PROOFS.md#a54-dated-finance-and-ordinary-receipt-borrowing) · [P2 §5](../../papers/autonomous_firm/The_Production_of_Capability.md#why-the-last-site-matters) |
| P2.2 deadline / P3.4b persistence | P2 varies source opportunities $n$ before one order pool is due. Its lead $Dg^2[(ac)^n-(bc)^n]$ compares accelerated and ordinary learning at a fixed rival program. P3's speed premium $G_S(\zeta^{d_I}-\zeta^{d_P})$ varies discounted persistence $\zeta=\beta\rho$ at fixed qualification lags $0<d_I<d_P$. Its interior peak must be attainable. Record order timing separately from opportunity survival and partner lags. Adding cohorts or optimizing over partners changes the comparison. [P2 §4](../../papers/autonomous_firm/The_Production_of_Capability.md#2-the-value-of-a-lead-depends-on-when-work-is-due) · [P3 proof A.4.2](../recursive_firm/PROOFS.md#a42-speed-and-the-attainable-domain) |
| P1 cash-time occupancy / P3 dated cash prefixes | P1's $m_j=\int b_j(s)\,ds$ is recoverable cash tied up per project in **money × time**. Under a balanced pipeline its product with starts per unit time gives average funds occupied. P3's $L_t(d)=\sup_{u\ge0}[O_t(u)-A_t(u)]_+$ is the **money** needed for the largest remaining operating deficit on the chosen plan. The empty pipeline can require $wd$ once. Recompute its bridge as receipts mature and test every invoice before same-draw collections. Both measurements require dated payer records. [P1 foundation 3](../../papers/learning_and_capital/README.md#foundation-3-capital-velocity-and-the-decision-to-install) · [P3 invoice prefix](../recursive_firm/README.md#b1-contract-specific-cash-prefix) |
| P2.5 portfolio/design / P3.2b inquiry allocation | P2 owns which sources jointly identify a design parameter in the presence of a nuisance, their entry costs, and the resulting design and manufacturing scale. P3 owns allocation of a shared hour to source workload, incident review, reference work or other service, given the recipient value and evidence technology. A downstream value schedule can pass from P2 to P3. Complementary evidence may violate P3's substitutable-yield assumption. Establish the same target decision and the active hour constraint before using its local derivative. [P2 §7](../../papers/autonomous_firm/The_Production_of_Capability.md#7-p25--complementary-diagnostics-carried-into-manufacturing-scale) · [P3 proof A.2.2](../recursive_firm/PROOFS.md#a22-shared-hour-frontier-and-interior-derivative) |

## One shared notation table

Canonical notation applies to new text. A retained proof using legacy notation must provide an explicit local translation; wholesale silent relabeling is forbidden.

| Object | Shared notation / definition | Do not conflate with |
| --- | --- | --- |
| Accepted service | y^acc_(j,t), task/configuration-specific completed output meeting the stated acceptance rule | Announced units, attempts, raw cycles or benchmark accuracy |
| Embodied capital | K_(r,t), installed/usable embodiment r; pending orders separately | Model weights, qualified policy or cash |
| Accepted-service robot marginal product | MPK_r = directional marginal accepted service from K_r under a stated comparator and horizon | Profit, reward, market value or an untyped scalar intelligence score |
| Firm-value response | Delta V_i / Delta K_r or a stated value derivative, with rivals/markets held fixed or reoptimized explicitly | Physical MPK_r; downstream value must not be added twice |
| Dated spendable cash | B_(a,t), by legal payer a and date t | Receivables, contract liabilities, revenue, project value or capitalized labor |
| Receivables | AR_(a,t), with due date, collectibility and financing terms | Collected cash |
| Qualification probability | p^qual_(s→j), conditional on target, budget, installed hardware, protocol and permitted evidence | Source success, classifier accuracy or unrestricted transfer probability |
| Transfer kernel | $\mathcal T_{s\to j}(\mathrm{outcome}\mid\mathrm{evidence,procedure,configuration,rights,resources})$, a component of the controlled kernel $\mathcal K$ | Production-input adjacency, payment links or the entire transition law |
| Evidence and permissions | D; R^use_(s→j) for lawful use/transfer | Possession, public disclosure or unrestricted AI/ML training rights |
| Retained procedure | psi, with a specified effect on future experiment/qualification choices | The executor’s accuracy alone |
| Three networks | A^Y for production requirements, A^L for qualified learning links, A^F for enforceable funding links | One universal adjacency matrix |
| Cash-time occupancy | m_j = integral b_j(s) ds, in money × elapsed time | A monetary cost or an unrestricted growth rate |
| Opportunity indicator / investment | I^opp for the timing/covariance indicator; i_(j,t) for investment flow | Reuse of an unqualified I in incompatible propositions |
| P3 state and control | $(x_t,m_t)$ is economic state and retained procedure ($m_t=\psi_t$). $K_t,q_t$ are usable capital and execution policy. $\mu_t,D_t,R_t$ are beliefs, retained evidence and rights. $H_t,B_t,\mathbf{AR}_t,\mathcal O_t$ are capacity, cash, dated receivables and obligations. | Use $m^{proc}$ alongside P1 cash-time $m_j$, $q^{exec}$ alongside P2 speed $q^{speed}$, and $D_s,D_{job}$ for demand. |
| P3 decisions and returns | $g_t,\chi_t$ give arrangement and phase. $\mathcal A,\mathcal K,\mathcal U,o,\mathcal F_t$ give the action set, controlled law, successor operator, observation and history. $\pi\in\Pi_i$ is a policy with flow $r_{i,t}$ and claimant value $V_i$ at discount $\beta$. | Operating flow $\pi_g(a)$ belongs to its arrangement. $\widehat{MPK}_{r,t}$ is a forecast of accepted-service marginal product. Account for a realized external receipt once. |
| P3.1b passage and availability (P31.ID) | $Z$ assigns source history, $T^{pass}$ assigns passage after production, and $Y_3$ is the third-cohort outcome. $\mathcal D_3=p_1\nu_1-p_0\nu_0$ uses availability $p_z=\Pr(A_z=1)$ and mean passage gain $\nu_z$ among available artifacts. An arm with zero availability contributes zero and has undefined conditional gain. | Source assignment can change who produces. With carrier exclusions, a common or independently crossed and standardized receiver and all assigned outcomes identify total passage value. Record a sealed null carrier separately from missing follow-up. |
| P3.2 time, hours and yields | $\varepsilon_i$ is reducible execution error. $H^{free},I^{elig},g_I,g_R,z,\mathcal H$ denote free hours, eligible incident hours, incident/reference yields, validated evidence and effective hours. Legacy allocation $B,I,g,e,m,E$ map in that order. $u,k(p),\kappa_u$ describe workload, effective resource draw and curvature. | $B_t$ is cash. $g_t$ indexes arrangements. P3.2's fixed donor-record multiplier $\tau$ has a separate meaning from edge reliability. |
| P3.3 measurement / transfer | $\tau_e^{str}=E[U_e]$ measures structural sign reliability and $\lambda_e^{meas}=E[\eta_e]$ measurement sign reliability on edge $e$. A single reading can confound the two through their product. | Independent repeats on a stable pair identify $(\lambda_e^{meas})^2$. Structural recovery still needs anchors or graph restrictions. |
| P3.3b / P3.5 events and denominators | $j=\Pr(U^{nov}\cap T^{tr})$ joins novelty and favorable transfer. $\lambda_{\rm ev}$ is the useful-record probability per live at-risk opportunity through first arrival, including misses and rejections. With a further gate, $\lambda_{\rm ev}=\Pr(U^{nov}\cap T^{tr}\cap G_{\rm acc})\le j$. $e_{\rm rec}$ is subsequent technical qualification conditional on the useful record. | The two marginals give sharp bounds $\max(0,p_U+p_T-1)\le j\le\min(p_U,p_T)$. For $H_G>C$, a robust positive prepaid margin requires every admissible **post-gate** rate above $\lambda_*$. Funding requires a separate cash-prefix test. |
| P3.4 comparison | $I,P$ denote internal and partner arrangements. $G_S$ is the single captured stake, $d_I,d_P$ are qualification lags, and $\zeta=\beta\rho$ prices frontier persistence. | The switching operator $\mathcal T_g$ prices an arrangement. The historical speed notation $w,x$ becomes $G_S,\zeta$. Settlement lag $d$ and operating outlay $w$ belong to P3.5. |
| P35.T receipt and discount factors | Write $\lambda=\lambda_{\rm ev}$, $a=\beta(1-\delta_{\rm obs})$, $H_G=\theta_{cap}e_{\rm rec}G\beta^d$ (money). $G$ is one recipient cohort's gain over ordinary learning. $D_a=1-a(1-\lambda)$, $K_a=\lambda/D_a$ and $K_\beta=\lambda/[1-\beta(1-\lambda)]$ are dimensionless. | $1/D_a$ weights live draws, $K_a$ a live arrival, $K_\beta$ a physical arrival when billing survives expiry. $H_G$ includes collection lag but excludes later inquiry value. $\theta_{cap}$ and $\gamma_{ev}$ distinguish capture and evidence-starvation elasticity from P2 design coefficients. |
| P35.T economic cost and cash | $(C_0,C_E,C_F)$ price setup, live event before qualification and each live draw before sampling. $(c_0,c_E,c_F)$ are the respective cash portions. $I_E^{contract}(u)$ follows the actual invoice trigger, using $\mathbf1_{\{T_{\rm phys}\le u\}}$ for a surviving physical-record invoice. | Opportunity cost is priced once. The spendable-cash test uses actual debits, net finance and collected receipts at each subdate. |
| P35.D and P3.5a funding | $\mathcal M$ is the saved procedure archive. $U$ here bounds the net continuation on an already-paid cohort. $L_t(d)$ is the current operating bridge, $X_n$ cash beyond it, $s$ guaranteed net refill per period, $Y_n$ settled cohort cash and $M=\lceil c/s\rceil$ refill periods. | $U$ also labels novelty locally in P3.3b. P3.5b's procedure-specific next cost can change. P31.ID uses $M$ locally as an outcome bound. |
| P35.O/S delay and exposure | $\Phi=E[\beta^{T_{ev}}S(T_{ev})]$ weights arrival by discount and a common independent survival law. Nonarrival contributes zero. $n_*=\inf\{n:H_{G,n}\Phi_n\le C_n\}$ is the first weak prepaid standalone stop. | A later delay in first-order stochastic dominance weakly reduces $\Phi$ when discounted survival is nonincreasing. Mean delay cannot rank it. A permanent stop also needs the appropriate tail and continuation bounds. |
| P3.5b continuation (P35.R/RD) | $\Delta_0$ is first-cohort standalone value, $e_0=\Pr(Q)$ first qualification and $\Delta W_1=W_1(m^+)-W_1(m_0)$ the next-inquiry gain over the frozen procedure. $X_\tau^I,X_\tau^O$ include inherited cash and receivables at the next opportunity. | Keep the initial dated return separate from continuation value. With slack cash and matched other states the common-clock premium is $E[\beta^\tau\mathbf1_Q\Delta W_1]$. |

The [Lane 3 local dictionary](../recursive_firm/LANE3_HANDOFF.md#a-notation-delta-for-lane-4) supplies the remaining proof-specific symbols, including $d_t^{obj}$ for A.COST objective weights. Each paper keeps its own notation within the named proposition.

Typed units, claimant, timing and counterfactual are mandatory whenever a marginal object enters Economic RL. Forecasts of MPK_r may inform the state or policy; adding a technical-success reward to cash already reflecting that success duplicates value.

## Unified prior-art positioning

| Prior work | Mechanism already covered | Candidate distinction to test here | Mandatory objection |
| --- | --- | --- | --- |
| Farboodi–Koh–Xia, Data-Driven Automation | Production-driven task data, automation and spillovers in an economic model | Actor-specific qualification/funding incidence (P1), physical release/vintage constraints (P2), endogenous procedure/observation technology (P3) | Does the claim reduce to the source’s accumulation/spillover mechanism after relabeling? |
| Imas–Koh–Legg, Organizing Intelligence | Distinct competence and coordination, replicable AI, sorting and endogenous organization/scale | Grounding/coordination interaction under physical constraints; installed releases; production of successor inquiry procedures | Is this an existing coordination/sorting result with robots substituted for agents? |
| Grossman–Hart, The Costs and Benefits of Ownership | Ownership/control allocation and investment incentives under contractual incompleteness | Integration that endogenously creates a portable specification, followed by economical delegation (P3) | Is the time-varying interface genuinely produced, and does ownership beat feasible contracts/hybrids? |
| Cabral–Riordan, The Learning Curve, Market Dominance, and Predatory Pricing | Strategic dynamic competition with learning-by-doing | Exact qualification-disclosure institutions (P1), installed release/vintage decisions (P2), endogenous learning/observation procedures (P3) | Is the comparative result already dynamic learning competition under another name? |

The [Paper 3 referee brief](../recursive_firm/LANE3_HANDOFF.md#b-gate-b-referee-brief-for-an-independent-author) adds scoped comparisons with dynamic capabilities, absorptive capacity, learning-to-learn, experimentation/active learning, STOP, AIDE² and physical-AI RSI. It preserves the four shared rows here and their ownership. The rows are candidate positioning, not cleared novelty. Preserve the inspected source versions and reading boundaries in research/theory/data_driven_automation.md and organizing_intelligence.md. The Grossman–Hart author source is https://hart.scholars.harvard.edu/publications/costs-and-benefits-ownership-theory-vertical-and-lateral-integration. Cabral–Riordan’s 1994 Econometrica article has the title above; a full mechanism/proof reconstruction remains a Gate B obligation. Adding references is not that reconstruction.

### Paper 3 claim grades

| Claim | Grade, comparator and limit |
| --- | --- |
| P3.1b | **Candidate design contribution.** Cohen–Levinthal, Stiglitz, Sah–Stiglitz, Zollo–Winter, STOP, AIDE² and Luo et al. already address learning capacity or improving procedures. The distinctive proposed test seals the producer's artifact, randomizes passage to a common or independently crossed receiver and keeps all assigned failures. Availability and conditional productivity can move separately. Conditional quality across source arms needs a common production opportunity and availability or justified selection assumptions. |
| P3.2b | **Candidate model-specific comparison.** Against Gittins, Keller–Rady–Cripps and Cohn–Ghahramani–Jordan, the result concerns profitable expansion of source workload. With $k>0$, $ku'>-k'u$ crowds recipient evidence in the mixed interior with incident review exhausted, positive reference work and positive other service. Corner allocations and changes in prices or yields require their own comparison. |
| P3.3b | **Candidate model-specific result.** Against Hui–Walter and Manski, the claim is the crossing of source and recipient audit rankings and sharp dependence bounds in the specified payoff and observation model. The P3.5 sign bound additionally assumes an IID useful-record filter on the full opportunity population. |
| P3.4a/b | **Restricted applications.** Grossman–Hart, Langlois and Jacobides–Winter already treat control, capability and changing market costs. P3.4a prices two arrangements with stationary failure resets. P3.4b fixes a lag pair. A joint lab, reserved partner slot or turnkey contract needs its own dated price and feasible continuation. |
| P35.T/D and P3.5a, including funding invariance | **Restricted timing, stopping and financing formalizations.** McDonald–Siegel, Pindyck and Jovanovic–Nyarko already price commitment and continuation. P35.F constructs a pathwise funded policy under guaranteed refill and fresh cohort opportunities. An expected surplus alone gives no solvency bound. |
| P3.5b two-generation threshold | **Restricted recursive formalization.** Relative to absorptive capacity, learning-to-learn and standard backward induction, the economic restriction is an acquired procedure that changes the next inquiry's cost or yield. With a common date-one continuation, the first loss is worth taking exactly when $\beta e_0\Delta W_1>-\Delta_0$. Equality gives a tie. |
| P3.1a,c, P3.2a, P3.3a,c,d and A.COST | **Restricted formalizations or boundaries.** These use option and information value, a change of clock, observational equivalence and a common feasible policy tree. A.COST and P3.5 hold rivals fixed. Strategic learning in Cabral–Riordan and the portfolio's production-data and organization comparators leave the reoptimized industry response open. |

Priority for the three candidates remains unverified. [Manuscript §7](../recursive_firm/README.md#7-contribution-grades-ownership-and-empirical-limits) · [Independent objection B8](../../reviews/recursive_firm_referee.md#b8--fixed-rivals-and-economic-novelty--strategic-boundary-upheld-priority-claim-unearned)

## Reproduction ownership and completeness

Keep existing code bytes and output provenance. Do not run frozen exhaustive scripts for a documentation change.

| Owning claim | Existing reproduction source | Status / boundary |
| --- | --- | --- |
| P1 matched workcell | tests.test_workcell_comparison, tests.test_automotive_workcell; scripts/export_workcell_comparison.py --check; scripts/build_workcell_comparison.py --check | Preserved references; synthetic fixture dollars remain synthetic |
| P1 coordination/grounding | Production-branch coordination_routine_exact.js | Preserve exact source pin and complete proof assumptions |
| P1 networks / cash-time | papers/learning_and_capital/replication.py | Legacy first-generation illustration; no new world authorized |
| P2.1 | autonomous_firm/replication/deployment/allocation_and_bids.py check_allocation(); labor_checks.py; physics_checks.py as the separate correlated-fault appendix | Same file may contain a P1 procurement check; retain function ownership |
| P2.2 | autonomous_firm/replication/capability/learning_deadlines.py | Fixed-rival/deadline claims separated from P1 competition sections |
| P2.3 | autonomous_firm/replication/capability/installed_base.py | Release, variety, migration and test-cell checks |
| P2.4 | autonomous_firm/replication/capability/full_stack_vintages.py | Rights, sensing, vintages, yield and demand restrictions |
| P2.5 | autonomous_firm/replication/capability/diagnostic_portfolios.py and saved results | NumPy/SciPy and stated tolerances; not rational-arithmetic verification |
| P3.1–P3.4, A.COST | [Proofs A.0–A.4 and A.6](../recursive_firm/PROOFS.md), pinned module scripts, `evidence_reallocation.js` and `generalization_allocation.py` | Analytical claims. A.1.2 separates passage and availability, A.3.5 supplies the post-gate sign boundary, and A.6 gives the fixed-rival limit. Historical sweeps have archival scope. |
| P35.T, payment timing | [A.5.1](../recursive_firm/PROOFS.md#a51-timing-and-commitment-lemma-p35t) and [contract-specific cash prefix](../recursive_firm/README.md#b1-contract-specific-cash-prefix) | The committed hybrid has value $(H_G-C_E)K_a-C_0-C_F/D_a$. A live-event-only fee $C$ has sign set by $H_G-C$ for $\lambda>0$. Per-live-draw billing has sign set by $\lambda H_G-C$. If the event invoice survives expiry, its expected deduction is $C_EK_\beta$. A risk-neutral supplier recovering prepaid $C$ only on live records needs $C/K_a$ for $K_a>0$. Equal expected cost still requires cash on each billing subdate. |
| P35.D, primitive dormant region | [A.5.3](../recursive_firm/PROOFS.md#a53-primitive-dormant-set-and-separate-all-histories-certificate) | In the constructed market the exclusive stake, natural arrival cap and prices of fresh tests bound net value after setup at $3/4$. Every new setup costs at least $1$ in the model's units. The proof covers retained procedures, waiting, rollback, adaptive testing, a turnkey supplier and a joint lab. All optimal policies keep the viable ordinary core and open no new cohort, even with slack cash. A cheaper provider can defeat total dormancy. Richer menus require a separate all-histories certificate. |
| P3.5a, fixed-technology activation, funding and stopping | [A.5.2, A.5.4–7](../recursive_firm/PROOFS.md#a52-threshold-algebra-and-domains) | P35.3 applies to prepaid $C$ with slack cash. Strict standalone gain requires $H_G>C$ and $\lambda>C(1-a)/(H_G-aC)$. Under P35.F, $X_n\ge c$ and $M=\lceil c/s\rceil$ give $X_{n+1}\ge X_n-c+sM+Y_n\ge X_n$ on every history. Renewal also requires collectible accepted receipts, guaranteed net refill, retained ability to retry, IID fresh opportunities/stakes and opportunity-specific expiry. B5 admits ordinary-receipt credit. Bounded stakes, a positive prepaid cost floor and diverging arrival times in probability give eventual **standalone** losses. One donor/recipient pool can instead deplete the stake. All-action stopping requires bounds on all reachable alternatives and later gains. |
| P3.5b, two-generation start | [A.5.8](../recursive_firm/PROOFS.md#a58-two-generation-recursion-dated-completion-and-cash) and [qualified-history timing](../recursive_firm/README.md#b3-qualified-history-timing) | Compare the acquired procedure with the frozen control that faces the same future opportunity. For constant positive $\Delta W_1$, $e_0>0$, common clock $\tau\ge1$, slack cash and matched other states, the date-one premium applies exactly when $\Pr(Q,\tau>1)=0$. If starting changes clocks or interim choices, price each full action value. Skipping the first start can still leave a profitable second one. |
| Frozen integrated games | Existing pinned exact JS/Python and saved outputs | Oracle-only; registration required before a new invocation |

The old autonomous_firm/replication/run.py does not cover all five capability scripts. Its success must not be reported as full Paper 2 replication. Reconcile the complete claim-to-function map in Gate A before a named reproduction request.

The P3.5 rows share the [Fraction checker](../recursive_firm/verify_p35_dormancy.py). Lane 3 recorded a 208-line checker importing only `fractions` and a run of 0.021901097 seconds at `3f7b435`. Its exact identities and synthetic witnesses are distinct from the general proofs and field evidence. [Lane 3 verification record](../recursive_firm/LANE3_HANDOFF.md#current-minor-revision-scope)

## First Lane 4 empirical target

**Symbotic–Walmart: acceptance, data permissions and cash timing within one commercial relationship.**

Primary sources: October 29, 2026 Enterprise Master Automation Agreement, https://www.sec.gov/Archives/edgar/data/1837240/000119312526437874/d182210dex101.htm; FY2026 Form 10-K, https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm.

The first question is whether actual contractual architecture supports or defeats the assumed separation between a customer-verifiable target test, a payment condition, lawful data use and a rival’s information before bidding. Map those separately. The extraction record is [empirical_target_symbotic.json](empirical_target_symbotic.json). It is preparatory evidence for later Gate C; A and B are not bypassed.

Exact site-level test criteria, contingent payment amounts, cash paths, binding liquidity, permitted learning uses, causal transfer and pre-bid rival observability remain null where not established. Aggregate contract balances do not equal project cash B. Their September 26, 2026 measurement also predates the October 29 agreement; they are corporate context, not outcomes under that agreement. Do not fit the synthetic $336 gap to the filing or claim the contract demonstrates the proposed hidden-action wedge.

The [Gate C empirical portfolio plan](GATE_C_EMPIRICAL_PLAN.md) maps these **16 parameter nulls** and the separate [Amazon Robin packet](../recursive_firm/operational_anchor_robin.json) with **22 parameter nulls**. Robin supplies author-reported Layer 1 execution and researcher-selected sampling. The two unknown layer outcomes and the missing source-byte hash are additional. Each case needs its own rights, denominator, dates and counterfactual.

## Editorial corrections recorded in this consolidation

The new canon defines Gaussian measurement errors where Gaussian conditioning is used, restores the option to keep the original machine in the sensor/redesign value, separates current return and fundability from cash-time notation, handles zero cash occupancy explicitly, and states linear monetary utility/perfect recall/common feasibility in A.COST. These are assumption and presentation repairs in Gate A; the historical sources and script bytes remain preserved. The independent editorial audits do not constitute Gate B.

## Next work and gate discipline

1. Continue the remaining Gate A integration in Papers 1–2. Paper 3’s restricted core is closed in its current scoped record; no new monograph is needed.
2. Respect the fixed-rival restrictions of P3.5 and A.COST. The globally reoptimized equilibrium correspondence is `null`.
3. The final Paper 3 re-review concerns the invoice trigger (B1), the qualifying-history clock (B3) and the post-gate probability (B7). The independent referee owns sign-off. [Scoped handoff](../recursive_firm/LANE3_HANDOFF.md#current-minor-revision-scope)
4. Use the [empirical plan](GATE_C_EMPIRICAL_PLAN.md) to assess a named case against each paper's states, decisions, information and outcomes after its own A and B gates.
5. No next step reopens the exhaustive integration queue.

The original [claim register](CLAIMS.json) assigns 14 consolidated claim groups. For the P3.5a/b split, P35.T/D, current assumptions and review provenance, use the [scoped Paper 3 record](../recursive_firm/GATE_A_RECORD.json) and this staging register.

## Referee and handoff protocol

A referee packet identifies paper/claim IDs, source version, proposed contribution, closest prior art, precise assumptions, proof/replication references and empirical scope. The reviewer is not the author. Each objection receives an ID, severity, proposed defeating case, disposition (resolved by proof / narrowed claim / explicit unresolved boundary), evidence and author response. Gate B passes only when each substantive objection is resolved by evidence or proof, or the affected claim is narrowed so that the objection becomes an explicit valid boundary. The [manuscript register](#exactly-three-active-manuscripts) carries the live status for each paper.

Every lane handoff records input SHA, claim owner, files changed or proposed, evidence classification, explicit nulls, tests actually performed, gate status and the next falsifiable question. The coordinator and canon steward reject duplicate claim ownership or an unregistered monograph before publication.
