# The Autonomous and Full-Stack Firm

**Canonical Paper 2 · Working paper v1.0 · Wave 5.** P2.1–P2.5 and their existing proofs retain **PASS (GATE B CLOSED — 68e6e9b)**. P2.J1–P2.J2 are **candidate extensions pending independent scoped Gate B+C**. The bounded institutional evidence in §9 is ready for that review; Gate C remains open. The version number records this manuscript edition, not a gate verdict. [Signed core verdict](https://github.com/amarmurray/robotics-economics/blob/68e6e9becf79957118f6de38521d9461a071fedf/reviews/autonomous_firm_referee.md#5-gate-b-re-review-verdict--2026-11-29) · [Wave 5 claim record](P2_JOURNAL_RECORD.json) · [Handoff](LANE2_HANDOFF.md)

## Abstract

A firm that learns through production chooses more than where to earn its next service margin. It also chooses which evidence becomes available before future commitments and which installed obligations constrain its use. We study these choices across deployments, shared releases and hardware vintages. Future permission to reuse a customer's records can reverse the first paid deployment, while equivalent later access caps the advantage of committing early. A competitive used-fleet extension derives that access price from depreciation, transferable hardware, transferable rights and market scarcity. A separate screening extension shows that a fully funded sponsor can prefer to leave the final legacy customer in place even when an efficient buyout is feasible: serving the high-cost type raises the rent due to the low-cost type. Both results have explicit contracting and timing boundaries. The signed core also separates deadline effects from ordinary learning and diagnostic complementarity from duplicate discoveries, carrying information into a subsequent design and manufacturing decision. Intuitive Surgical's reported billing, compatibility and upgrade arrangements provide a bounded institutional mapping; sixteen economic quantities remain unidentified. The new market and screening results are submitted for scoped audit, with no claim of an industry equilibrium, identified causal effect or established top-journal priority. [Core proofs](PROOFS.md) · [Secondary-access proof](P2_J1_SECONDARY_ACCESS.md) · [Screening proof](P2_J2_PRIVATE_LEGACY_COSTS.md)

## 1. Introduction: deployment choices create later options and obligations

A robotic firm can take a profitable routine job or accept a lower current margin at a site that makes a future machine easier to design. The second choice pays only if useful evidence arrives before a commitment, the firm may lawfully reuse it, and a feasible release carries the improvement to work that still matters. The same installation can later become an obligation: supporting its configuration may occupy a validation window needed elsewhere. A deployment decision therefore changes both an information set and a set of future feasible actions. Its value cannot generally be recovered from current throughput or a standalone score for the data it produces.

This paper develops that argument through one allocation problem and five restricted core results. The common question is how dated paid work, diagnostic access and installed obligations change the firm's next site, release, design or batch. P2.1 distinguishes observing congestion before validation from reserving a slot in advance, and distinguishes payment for hours from payment for accepted service. P2.2 values an accelerated learning program against ordinary production that also learns; a fixed rival and dated order book make the usable lead decisive. P2.3 identifies the discontinuity at the last migration of a supported configuration, while retaining the complete-information buyout that can clear it. P2.4 carries a later customer's reuse permission backward through hardware access to the first paid site. P2.5 shows why two sources may be complements for diagnosis yet substitutes when either would deliver the same release, and how that distinction reaches manufacturing.

Two candidate extensions address the most restrictive institutions in the core. In P2.J1, an outside access price is determined by a competitive market in older machines with transferable eligibility for a later learning opportunity. A plentiful market can leave future reuse valuable without changing the first site. Scarcity, depreciation or the separation of reuse rights from the physical machine can restore the early commitment premium. The rights restriction acts as a commitment device only under a stated policy incentive and a credible limit on later renegotiation. The result concerns the initial paid deployment; it does not solve unrestricted monopoly pricing or choose the durability of the product.

P2.J2 replaces the core's assumed payment ceiling with private migration costs in a separate economy. A sponsor representing the release beneficiaries has ample funds and can legally make any contingent payment. Yet its optimal deadline offer can exclude a high-cost legacy customer whose migration has positive joint surplus. The reason is informational: an offer that covers the high type must also compensate the low type more generously. Efficient clearance remains available, and a fully informed sponsor would choose it. The obstruction is private cost combined with offer power and a binding decision deadline. A new bargaining round or a verifiable cost can remove it.

These extensions join established economic methods to specific operational decisions. Coase's durable-goods commitment problem and Bulow's secondary-market analysis already explain why future opportunities constrain a seller. Waldman's obsolescence analysis already treats the consequences of a new vintage for installed goods. Our candidate addition prices *equivalent hardware, qualification and data access* and traces that price to the firm's earlier sampling choice. The information-rent argument uses established screening logic; its proposed application is the release gain unlocked by retiring the final supported configuration. Neither backward induction nor the screening cutoff is claimed as a new general theorem. [Coase (1972)](https://doi.org/10.1086/466731) · [Bulow (1982)](https://doi.org/10.1086/261058) · [Waldman (1993)](https://doi.org/10.2307/2118504) · [Baron–Myerson (1982)](https://doi.org/10.2307/1912769)

The empirical section asks which parts of those decision problems public evidence can actually map. Intuitive Surgical's Xi-to-5 transition supplies reported contract categories, component-specific compatibility and upgrade options. It does not identify a hospital's private migration cost, a final-customer veto or the price of equivalent access to a later learning opportunity. The case therefore disciplines the observation design without estimating the synthetic model. Its sixteen explicit nulls are retained individually, each with the missing observation needed to resolve it. A per-procedure lease also supplies a useful boundary for a result about hourly billing. [Evidence packet](../../research/evidence/installed_base_intuitive_surgical.json)

### Contribution and manuscript architecture

| Decision | Result and location | Current scope |
|---|---|---|
| Which work supplies a timely improvement? | P2.1–P2.2, §§3–4 | Signed conditional timing, tariff and fixed-rival learning results. |
| Which installed obligation can be retired? | P2.3, §5; P2.J2, §8 | Signed complete-information benchmark; candidate private-cost screening extension. |
| When does future access change the first paid site? | P2.4, §6; P2.J1, §8 | Signed secondary-access ceiling; candidate competitive price and conditional rights commitment. |
| Which sources change the next design and batch? | P2.5, §7 | Signed discrete and Gaussian results on their separate domains. |
| What could distinguish the mechanisms in operation? | Intuitive mapping, §9; boundaries and proof map, §10 | Bounded institutional evidence; matched economic effects remain unidentified. |

### Common economic state

The common state contains the dated order book and accepted-service criteria; installed machines and legacy obligations; the joint posterior over production and diagnostic uncertainties; retained procedures and authorized records; engineering, training and release capacity; feasible contract rights; and dated payer-specific cash. A feasible policy specifies what the firm does after each observed result. It may retain an old policy, use human or fixed-machine service, shelve a discovery, buy an equivalent outside experiment, or wait when deadlines permit.

Current contribution, a report's usefulness and the ability to act on it must be distinguished. Information has economic value through a changed feasible decision. A source can have no standalone value and still improve another source's interpretation. A better design can reduce the need to manufacture a particular machine while raising optimized value.

The five results use explicit restrictions of this common problem. They are not asserted to hold simultaneously in an already solved general equilibrium. Paper 1 owns payer incidence, qualification disclosure and product-market bidding. Paper 3 owns production of successor decision procedures, endogenous deployment-time scaling and dynamic firm boundaries. This paper cites those interfaces rather than recreating their arguments.

## 2. State, units and scope

Use accepted service, physical robot marginal product, firm value and spendable cash as different quantities, following the [shared notation table](../../research/portfolio/CANON.md#one-shared-notation-table). Track shipments, manufacturing starts, conforming hardware, installed units, successfully commissioned usable machines and accepted service separately. Commissioned machines enter usable capital; a start or shipment need not. Data possession does not establish training permission or compatibility. A shared test consumes its resources once only if its result really covers the named configurations.

<a id="p2-notation"></a>

| Local object | Meaning and units | Translation for cross-paper use |
|---|---|---|
| P2.1 $I$, P2.3 $I$ | Trace indicator, installed-obligation set | Use $I^{opp}$ and $\mathcal I_{legacy}$ respectively. |
| P2.2 $B_t$, $m_t$, $S_t$ | Known-minus-searching continuation, dated incremental settlement margin, current success stake. Each is money. | Use $\Delta V^{know}_t$, $m^{settle}_t$, $S^{gain}_t$. P1's $m_j$ is cash × time. P3's $m_t$ is a procedure. |
| P2.3 $B$, P2.5 $B_R$ | Captured release/retirement gain across the stated beneficiaries, incumbent recipient stake | Use $B^{ret}$ and $B^{rec}$ in shared summaries. $B_{a,t}$ is spendable cash by legal payer and date. In P2.3 account separately for shares outside a bargaining coalition. |
| P2.2 $S_j(n)$, P2.5 $S,T,s$ | Survival of search, prior design and nuisance variances, posterior design variance | Survival is a probability. The three variances have squared parameter units. |
| P2.4 $A,f$, P2.5 $\theta,\gamma$ | Gross value of later access and its net acquisition cost, latent design requirement and manufacturing-cost curvature | $A,f$ are dated money. P3's capture $\theta_{cap}$ and evidence parameter $\gamma_{ev}$ have different denominators. |
| $N$, $MPK_r$, $\Delta V$ | Manufacturing quantity, directional accepted-service response of one commissioned machine, monetary response | Keep starts, qualified installed units and accepted work by vintage. Count avoided costs once. |
| P2.J1 $p_{used},P,S,s,d,\kappa$ | Net access price, gross used price, terminal salvage, base reservation value, salvage-loss fraction, reservation-premium slope | Write $p^{used},P^{used},S^{salv},s^{reserve},d^{salv},\kappa^{supply}$ outside the appendix. These are distinct from P2.5 design variances and mismatch curvature. |
| P2.J1 $h,b,e=hb,M,w,K$ | Hardware-transfer fraction, conditional licence portability, equivalent share, old-stock mass, incremental OEM margin and policy cost | Use $h^{hw},b^{lic},e^{elig},M^{used},w^{OEM},K^{policy}$. Shares are probabilities; mass and per-unit money retain their stated denominators. |
| P2.J1 aggregate $q$ (main text $\bar q$), $m_F(q),u,\tau,K_0$ | Mean timely-report probability, uncovered focal-buyer mass, all-in licensed access price, fixed licence fee and aggregate commitment cost | Use $q^{rep},m_F^{access},u^{lic},\tau^{lic},K_0^{commit}$; these differ from the low-cost probability in J2 and salvage loss $d$. |
| P2.J2 $B^J,c_L,c_H,q,x_i,t_i$ | Captured retirement gain, private net moving costs, low-type probability, migration probability and expected payment | $B^J=B^{ret}$ in this extension, not cash. Use $q^{low},x_i^{mig},t_i^{buyout}$ in shared summaries; $q$ in P2.1 measures accepted units per hour. |

Each comparison fixes the named claimant, recipient, dates, rights and ordinary alternative. The full source and function dispositions are in the [Lane 2 record](GATE_A_RECORD.json).

## 3. P2.1 — Timing covariance and the unit sold



### When the timing of scarcity changes the answer

*Allocation  /  A derived implication*

Two firms can have identical demand, robots, error rates, teleoperator costs and available compute, yet rationally collect different data.

An operator can handle a paying job today or sample a fault at site A. Sampling gives up k in contribution. With probability one half it yields a usable trace (I = 1). Tomorrow, validating that trace delivers target contribution v by the deadline. It consumes a slot otherwise earning X on another job. Without a trace the other job runs. The authorized scheduler observes I and X before committing the slot. All amounts are in present-value units.

Gain from sampling = E[I × max(v − X, 0)] − k

Suppose k = 7, v = 24, and the alternative job earns either 2 or 18 with equal probability. The slot is always worth using when there is a trace. The two schedules differ solely in which state coincides with a usable trace.

| Timing of useful traces | Alternative displaced when I = 1 | Gain from sampling | Allocate operator to |
| --- | --- | --- | --- |
| All arrive in quiet windows | 2 | ½(24 − 2) − 7 = +4 | Sampling |
| Timing is independent | 10 on average | ½(24 − 10) − 7 = 0 | Either use |
| All arrive in busy windows | 18 | ½(24 − 18) − 7 = −4 | Paying job |

<a id="p21-slot"></a>

#### When covariance is sufficient

Write $p=\Pr(I=1)$. If $X$ is observed before validation, the exact gain is

$$p(v-E[X])-\operatorname{Cov}(I,X)+E[I(X-v)_+]-k.$$

The correction vanishes exactly when $\Pr(I=1,X>v)=0$. If the firm must reserve the slot after seeing $I$ but before seeing $X$, a trace earns $[v-E(X\mid I=1)]_+$ at that decision. With $v=2,k=1/4$, two schedules can have identical marginals and zero covariance yet give sampling gains of $+1/4$ and $-1/4$. Record when $X$ becomes observable as well as when the trace arrives. [Derivation and matched schedules](PROOFS.md#a1-slot)

An operating prediction follows. Retiming an unrelated batch job, without adding compute or improving the model, can make a previously rejected demonstration worth collecting. The prediction requires a shared, deadline-bound slot. If traces can wait costlessly until spare capacity arrives, the relevant alternative is whatever that later slot would displace. The immediate congestion effect can disappear.

#### A test at the level of the firm

Randomize and announce eligible batch-job schedules before sampling decisions, holding total capacity and booked work fixed. Record the trace yield with occasional assigned sampling shifts, including windows the controller would normally skip. Then observe its discretionary sampling choices, accepted target work and displaced jobs. This tests a change in the allocation ranking and the firm-wide contribution it predicts. Samples gathered only on chosen shifts would confound the decision with the evidence used to evaluate it.


<a id="p21-tariff"></a>

### Fixed hourly RaaS can penalize a speed improvement

Let r be the contracted price per robot-hour, q accepted units per billable hour, c(q) supplier cost per hour and epsilon the constant elasticity of demand for accepted service. With slack capacity, full pass-through of r/q into the service price and a nonbinding billing minimum,

$$H(q)=D(r/q)/q\;\propto\;q^{\varepsilon-1}.$$

For a $g$-fold speed improvement at fixed $r$ and nonzero initial operating contribution,

$$\frac{\Pi_1}{\Pi_0}=\frac{r-c_1}{r-c_0}\,g^{\varepsilon-1}.$$

For general positive differentiable demand define $\varepsilon(p)=-d\log D/d\log p$ and $\eta=-d\log p/d\log q$. Then $d\log H/d\log q=\eta\varepsilon(p)-1$. Use the actual demand ratio for a finite change and profit levels if the initial margin is zero. A binding minimum, capacity, renewal option or second paying queue changes the billed or displaced hours. For intermediate services $\eta$ includes actual pass-through into the buyer's price.

Hold two accepted, on-time units fixed. Doubling speed saves one operating hour worth 1, with a development outlay of $3/4$. All four contracts start at payment 4 and supplier operating profit 2. Higher speed changes that profit by $-1$ under a rate of 2 per hour, $+1$ under a capacity fee of 1 plus $3/2$ per accepted unit, $+1$ under a lease paying 4 for the completed outcome, and $+1/2$ under verified cost reimbursement plus half the saving. Under half sharing the supplier declines an investment with joint gain $1/4$. A fixed fee layered onto the hourly meter leaves the lost-hour margin intact. These comparisons condition on verifiability, the same quality, slack capacity and participation. [Payment rules and finite-demand check](PROOFS.md#a2-tariffs)

Tutor's historical posted hourly palletizing and per-pick alternatives identify billing units. Signed customer terms, cost pass-through, realized utilization, development expense and margins remain unobserved. [Posted terms](https://tutorintelligence.com/pricing) · [Archived contract discussion](The_Autonomous_Firm.md#fixed-hourly-prices-can-penalize-speed)

## 4. P2.2 — When a learning lead covers its cost



### 1. What a shift can teach

At an Amazon Robin workcell, a robot faces several possible grasps. Testing every candidate for reachability and collisions would take too long. The team trained a model on outcomes of actual picks to rank the candidates it would check first. Trying a grasp reveals whether it worked. The untried alternatives leave no physical outcome on that attempt. Some failures also reflected suction-cup wear, a factor absent from the model’s inputs. These features give the firm a meaningful choice over what to attempt, what to record, and whether to spend the next engineering hour on learning or on maintenance. [Li et al., §§ IV–VI](https://roboticsproceedings.org/rss19/p023.pdf)

The field study shows that experience from production can improve a grasp-ranking policy. Our model asks a further question. Can experience yield a procedure for choosing which *fresh test* to run on an unfamiliar installation? A transferable diagnostic can make a technician’s hour more productive while the new fixture still requires local validation. We allow ordinary service and deliberate investigation to teach the procedure at different rates. That difference is an assumption whose size a matched comparison could measure. It can pay to accelerate discovery only on work that falls within a usable lead, given a fixed rival. A rival that observes a qualification may also revise its own investigation.

Ordinary work and accelerated learning can yield a procedure during source shifts. A setup $F$ pays for a capture protocol relative to ordinary production and includes displaced work. Write $S_j(n)$ for the probability of still searching after $n$ exposures under program $j\in\{0,1,r\}$ (ordinary, accelerated, fixed rival), with $S_j(0)=1$. Heterogeneous hazards may depend on age. In the constant-hazard illustration $0<u_0<u_1<1$ and $S_j(n)=(1-u_j)^n$. A discovered procedure persists through the last dated order.

An ordinary target team qualifies the cheaper method with probability $h$. At the same execution model and target test budget the retained procedure adds $g$. Thus

$$p_j(n)=h+g[1-S_j(n)],\qquad 0\le g\le1-h.$$

For example, if the right diagnostic is one of $K$ equally likely tests, $m$ prepaid tests are available, and the procedure covers a fraction $\tau$ of authorized and compatible targets, then $h=m/K$ and $g=\tau(1-h)$ for $m\ge1$. With zero tests, $g=0$. The [preserved foundation](https://github.com/amarmurray/robotics-economics/blob/f3a6d0f8146c773ca7906f395f5eb52ec6fac910/papers/autonomous_firm/The_Production_of_Capability.md#how-experience-produces-a-method) derives this from the diagnostic choice. This extension holds the work available to learn from fixed while solving what firms do with it. Source jobs and target orders have reserved capacity, and only source feedback reveals the reusable procedure during the horizon. Each target purchase is counted once.

### 2. The value of a lead depends on when work is due

Two suppliers can perform the same accepted job. A qualified supplier saves $d$ on real cost relative to a feasible fallback. In one-shot reverse second-price procurement the sole low-cost supplier earns $d$. If both have low cost, the buyer receives $d$ through the price. Let $w_t$ denote discounted target volume times the saving per order at date $t$. Conditional on date and target type, the two firms’ qualification draws are independent in this section. With a fixed rival qualification path $p_r(t)$, upgrading from ordinary to accelerated learning is worth the following amount **before** paying $F$:

$$G_r=\sum_t w_t\,[p_1(t)-p_0(t)]\,[1-p_r(t)].$$

This compares the accelerated program with the firm’s own ordinary learning path. A higher eventual success rate on a benchmark need not imply a larger $G_r$. Orders may be due too early, too late, or where another supplier already qualifies.

<a id="p22-survival"></a>

**P2.2a. Profitable exposure counts.** Hold the discounted stake $D$ of one pool of orders fixed and set $R_n=1-h-g+gS_r(n)$. With common target coverage and conditionally independent qualification across firms,

$$G(n)=Dg[S_0(n)-S_1(n)]R_n,\qquad \mathcal W_{>}=\{n\in\mathbb Z_{\ge0}:G(n)>F\}.$$

At equality the two programs tie. The set can be disconnected even when acceleration strictly raises the discovery hazard at every age. For full coverage ($g=1-h$) and geometric survival $(a^n,b^n,c^n)$ with $0<b<a<1$, $0<c<1$, this specializes to $Dg^2[(ac)^n-(bc)^n]$. Only in this benchmark do we invoke the single-crossing proof to obtain one investment interval, possibly empty, with a possible adjacent tie at the peak. Different hazard laws can also yield a single interval when their forward differences cross once. [Exact increment and geometric proof](PROOFS.md#a3-windows)

With $D=g=1$, the first three ordinary hazards $1/4$ and accelerated hazards $(1/2,1/3,7/8)$ give premiums $3/16,33/256,657/4096$ against rival survival $(3/4)^n$. From shift four use ordinary and accelerated survival factors $n/(n+1)$ and $n/(n+2)$. At $F=9/64$ the entire strict investment set is $\{1,3\}$. Every premium from shift four onward is bounded by $2187/20480<F$. Two opportunities can therefore warrant the same setup on opposite sides of an unprofitable one. The following table uses the geometric benchmark.

| Shifts before the deadline | Value against an ordinary rival | Value against an accelerated rival |
| ---: | ---: | ---: |
| 1 | 6.75 | 4.50 |
| 2 | 9.11 | 4.05 |
| 3 | 9.35 | 2.77 |
| 4 | 8.64 | 1.71 |
| 5 | 7.57 | 1.00 |
| 8 | 4.45 | 0.17 |

Illustrative values use $D=100$, $h=g=0.5$, $u_0=0.1$, $u_1=0.4$. At a setup cost of 8 the firm invests at two through four exposures against an ordinary rival. Now hold target demand, resources and five total source shifts fixed. Move the target deadline from after shift five to after shift three. The decision flips from passing at 7.57 to investing at 9.35, in undiscounted units. This isolates timing from customer volume.

If another paying cohort is *added* after each shift, the gain through $N$ sums nonnegative dated gains. Spreading the *same* unit mass equally between exposures $n$ and $n+1$ can retain an interior peak. At $(a,b,c)=(2/3,1/3,3/4)$ and $D=g=1$, the first three two-date premiums are $1/8,7/32,19/128$. Moving a calendar deadline with discounting also reprices the stake. Flexible delivery requires the buyer's cost of waiting.

In the geometric case set $x=ac$, $z=bc=x^d$, and $y=x^n$. The normalized curve is $y-y^d$. P3.4b varies per-period commercial survival at two fixed organizational lags. Its curve agrees pointwise on the common domain when $d_I=1,d_P=2,\zeta=2^{-n}$ in the example above. Changing the number of exposures before a sale and changing persistence at fixed lags are different experiments. [P3.4b and attainable endpoints](../../research/recursive_firm/README.md#p34b-the-fixed-pair-speed-premium-can-peak-in-the-interior) · [Proof](PROOFS.md#a3-windows)

<a id="p22-state"></a>

### When to spend the next engineering shift

Now let the firm choose separately on each source shift. While searching it can do ordinary work or give up $k_t$ in current net contribution to raise that shift’s discovery probability from $u_0$ to $u_1$. It observes its own discovery immediately. Once acquired, the procedure already works, and further investigation cannot improve it. Target orders are dated, the rival follows a fixed path, and the firm observes no signal that changes its forecast of that path. This is an adaptive alternative to committing the full setup cost in advance.

Let $m_t$ be the **undiscounted** incremental margin at date $t$ if the firm knows the procedure by settlement rather than remaining without it. With target value $d_t$ times volume $N_t$, $m_t=N_td_t g[1-p_r(t)]$. Write $B_t$ for the difference in optimized value, before the source shift, between already knowing and still searching. With one-period discount factor $0<\delta\le1$ and $B_{T+1}=0$, define

$$S_t=m_t+\delta B_{t+1}.$$

**P2.2b.** If age is a sufficient state after a miss and either action reaches the same next failure state, buy extra investigation when $(u_1(t)-u_0(t))S_t>k_t$. Skip below the threshold and allow either choice at equality. Relative to the same failure continuation, ordinary work already earns $u_0(t)S_t$. Subtract the better unknown-firm payoff from the known-firm payoff to obtain

$$B_t=(1-u_0(t))S_t-[(u_1(t)-u_0(t))S_t-k_t]_+.$$

This recursion permits heavy-tailed discovery. With a single terminal order and cost $1/5$, one such law gives an early gain $1/4$ and a final gain $1/6$, so the firm buys only early. If a failed test also changes a belief about fixture type, two firms still searching on the same date can choose opposite actions. The continuation then conditions on the posterior generated by the chosen test. [Two-date decisions and belief recursion](PROOFS.md#a4-failure)

**Why waiting can be optimal.** Suppose only the final cohort pays, costs and yields are constant, and the rival path is given. Before the deadline $S_t=\delta B_{t+1}\le\delta(1-u_0)S_{t+1}\le S_{t+1}$. Thus, conditional on still searching, the dates on which extra investigation is strictly preferred form a suffix. Early ordinary production has time to reveal the answer. As the deadline approaches, the option to wait expires. Earlier orders can reverse the timing of investment.

For five shifts, $u_0=0.1$, $u_1=0.4$, $k=4$, $\delta=1$, and $m_5=20$, the firm buys extra investigation only on shifts three through five if still searching. Move the same margin of 20 to shift one and it buys only on shift one. In both cases it stops paying for investigation as soon as the procedure is found. This comparison gives a fleet planner a different metric from total hours logged. The planner needs the dated work a discovery could change and the remaining chances that routine service will teach it anyway.


## 5. P2.3 — Installed obligations and the last legacy customer

A discovered procedure must pass through a feasible release arrangement. Separate interfaces, adapters, outside testing and a retained old version belong in the comparison. The following result isolates a configuration-level obligation rather than assuming every customer adds an identical cost.

### What a working fleet commits the firm to

In November 2024, Universal Robots told owners moving certain arms from a PolyScope 5 controller to PolyScope X that programs and settings had to be recreated and earlier plug-ins could not simply be reused. Its announcement to developers described a period of parallel support for the two platforms. The physical task could still be familiar to a gripper supplier while the implementation needed fresh work. An industry standard can change this margin too. VDA 5050 specifies the exchange of jobs and status between a fleet controller and mobile robots from different manufacturers. The documents establish feasible engineering arrangements. The economic costs, deadlines and customer commitments below are model assumptions. [Universal Robots migration guidance](https://www.universal-robots.com/articles/ur/documentation/upgrading-from-a-polyscope-5-controller-to-a-polyscope-x-controller/) · [Developer announcement](https://forum.universal-robots.com/t/polyscope-x-open-beta-announcement/36988) · [VDA interface specification](https://www.vda.de/en/news/publications/publication/vda-5050)

Two relationships matter. **Where can this experience teach?** A trace from a jam can identify which fresh test to run on a different fixture. **Whose existing work must remain qualified if that test-selection procedure goes into production?** The procedure might run inside a release that also dispatches older arms, or as a separate advisory tool on one cell. Retaining a trace, authorizing its reuse, changing a shared release, and accepting a physical installation are different rights. Competent people and digital agents face the same economic comparison when they have the same information, authority and resources.

Let $I$ be the installed obligations, each defined by an acceptance condition, a supported configuration and a date. Let $H$ be the validation hours available before the next opportunity expires. For a specific discovery, enumerate feasible release plans $a$. A plan specifies who receives the update, which configurations stay on old versions, and all tests, labor, cash and permissions required. Let $W_1(I,H)$ and $W_0(I,H)$ be the best date-one net values with and without the discovered procedure. The second value conditions on reaching this decision without the focal source discovery. Both programs can still learn locally or catch up before expiry. The conditional value of the discovery is

$$R(I,H)=W_1(I,H)-W_0(I,H).$$

The firm can shelve a discovery, so this option is nonnegative when acquiring it adds no obligation. A plan can pool tests, isolate a pilot, migrate customers, buy outside testing, or wait if the opportunity survives. A test shared by three sites occupies its resources once when its result is genuinely reusable. If the sites need independent checks, each consumes time. Holding the beneficiaries fixed, an extra obligation can lower $R$. Duplicating an already covered configuration adds no check in this case. An extra buyer that also benefits from the change can raise $R$.

<a id="p23-migration"></a>

### Why the last site matters

Suppose several customers use one legacy configuration. Each can migrate to a supported alternative. As long as one customer remains, the same legacy check is required whenever a common change is released. Migrating the first customer can improve its own operation. Migrating the last one can also free a validation window for an unrelated buyer. The additional benefit comes from eliminating a distinct obligation. If every site instead requires its own additive checks, that particular discontinuity disappears.

Let $B$ be the present value of the shared continuation gain from retiring this final obligation. Calculate it after both regimes choose their best investigation and release paths, including an adapter or outside support if feasible. Exclude the customers' separate migration costs. There are $n\ge2$ customers with net moving costs $c_i>0$ after direct local benefits. Suppose configuration-wide learning and release benefits change only at collective migration. If all migrate, customer $i$ receives share $\alpha_i$ of $B$. Count gains across beneficiaries once. A payment from one participant to another reallocates the gain.

**P2.3.** When $B>0$, retiring the configuration is jointly worthwhile if $B>\sum_i c_i$. In a simultaneous, uncoordinated decision, staying put is a strict equilibrium. A lone mover pays and leaves the common obligation in place. Full migration is also an equilibrium precisely when $\alpha_i B\ge c_i$ for every customer. With positive costs, any partial set of movers includes someone who could save money by staying. Thus a jointly valuable transition can fail even when everyone knows the technology and its costs.

The customer shares $\alpha_i$ and sponsor share $\alpha_S$ are nonnegative, nonoverlapping claims on the same benefit $B$, with $\sum_i\alpha_i+\alpha_S\le1$. If the sponsor is also a customer, count its claim and migration cost once. A sponsor with share $\alpha_S$ and authority to sign a binding, all-party migration agreement can offer conditional payments. If it can subsidize but cannot charge other beneficiaries, the smallest total subsidy making full participation individually rational is

$$T_{\min}=\sum_i\max(0,c_i-\alpha_i B).$$

The sponsor can cover it from its gain when $\alpha_S B\ge T_{\min}$ and the required financing is available on the migration dates. A fleet owner, a controller supplier or a buying cooperative can play this role. Ownership matters through the claims, authority and financing it conveys.

**Buyout and enforceable sunset.** Normalize each participant's disagreement payoff to zero after pricing its best feasible retained-release arrangement. With symmetric information, transferable surplus, enforceable contingent transfers and financing through the due date, the beneficiaries can share a strictly positive captured gain net of all moving costs. $T_{\min}$ above is the minimum under one-way sponsor payments for weak participation. At that price a customer can be indifferent. Simultaneous signatures conditional on unanimity can also support a weak all-refuse equilibrium.

For $B=6$, customer costs $(1,2)$ and gross claims $(5,0,1)$ across the two customers and sponsor, the sponsor's 1 falls short of the required 2. A binding payment of $5/2$ from the first customer to the last gives net payoffs $(3/2,1/2,1)$. A jointly signed sunset with that dated compensation also clears the obligation. Now preserve an enforceable veto until expiry, bar any outside funding, and cap all payments from the first customer at $\ell\ge0$. At most $1+\min(\ell,4)$ can reach the last customer without making another signer worse off. If $\ell<1$, no individually rational agreement clears this release by its deadline. At $\ell=1$ clearance is feasible with indifferent signers. With $\ell>1$ strictly positive shares can be arranged. Physical revalidation and a persistent contractual delay require separate evidence. [Implementation proof](PROOFS.md#a5-migration) · [P1 payer and incentive conditions](../learning_and_capital/README.md#3-p11--where-the-saving-lands)

**The legacy site may also be a teacher.** With useful-discovery probabilities $s,s'$ and conditional payoffs $r,r'$ before and after retirement, the change in fixed-policy return is $s(r'-r)-(s-s')r'$. It can have either sign. Retiring a software obligation and disposing of a physical reference machine are separate decisions.


## 6. P2.4 — Future rights can change the first deployment

The installed base has two roles: it supplies current obligations and can receive improvements discovered by a later vintage. Backward induction must value future rights before choosing the first site. The exact example below is synthetic and uses fixed prices, funded builds and a restricted information technology. It establishes a strict mechanism within those assumptions; it does not estimate the magnitude in a commercial fleet.

### Three vintages with paid customer work

A legacy robot has one operating shift. The firm chooses a routine or unusual site. It must then commit design 1, standard or specialized. Commissioning reveals the first bottleneck regardless of whether a diagnosis arrived early. Design 1 fills one order window, then operates a separate shift that can produce evidence for design 2. Design 2 is the final build. One unit per build is already commercially justified and funded. This restriction isolates the composition of new machines. Optional manufacturing starts are treated separately in the historical source appendix and in P2.5 below.

Each generation has an independent mechanical or control bottleneck, equally likely. A routine site's conclusive report is timely with probability $1/4$, an unusual site's with probability $3/4$. Without a report the firm retains its prior. The standard machine earns 4 units of contribution on routine work. A specialized machine can do the same work, costs 4 extra to build, and can qualify for a higher-paying order in the mechanical state. That order earns 10 in the first generation and 14 in the second, before the extra build cost. The firm chooses the best qualified buyer. All values are illustrative, after common costs, in one numeraire with $\beta=1$.

| Field decision | Routine customer | Unusual customer |
| --- | --- | --- |
| Contribution from the legacy robot's shift | 2 | $11/8$ |
| Contribution from design 1's later field shift | 2 | $1/2$ |
| Access to that later shift | Always | Requires the first specialized design and successful mechanical-state qualification |
| Chance of a reusable model candidate in the later shift | $1/4$ from the common source | $3/4$ with permission and $1/4$ from the common source alone |

A retained model candidate in the later shift can be trained for 1. It lets a separate surviving old workcell accept two additional orders at contribution 2 each. The old unit has the spare time and rights to serve those orders. Training therefore earns 3 net when the candidate exists. The model does not affect qualification for the new unit's higher-paying order in this restriction. Local disclosure of the bottleneck for hardware diagnosis remains available in both permission regimes. The permission change governs reuse of the future trace for fleet training. The candidate is independent of the bottleneck and the timing of its diagnosis. The first field shift has no differential trainable-candidate return. Common training or production can be added to both first-site alternatives.

### A future customer's data rights change the first deployment

Start with the final factory decision. Gross advantages are $a_M=14-4=10$ and $a_C=0$, with switching cost 4. The firm ordinarily specializes. A timely control-state diagnosis avoids spending 4. Thus the expected value of a conclusive final-factory diagnosis is $I_2=(1/2)4=2$. At the later unusual site the extra probability of timely diagnosis earns $(3/4-1/4)2=1$. With reuse permission, the extra probability of a trainable candidate adds $(3/4-1/4)3=3/2$. The sacrifice in current site margin is $3/2$. Access to this customer is worth 1 after the firm chooses its best site. Without reuse, the extra return to training disappears and the firm chooses the routine site even when the unusual one is accessible.

At the first factory, the specialized design's mechanical-state advantage is $10-4=6$ for the first service window. If its successful qualification opens the valuable subsequent shift, that advantage becomes 7. In the control state the advantage stays zero. With cost 4 the firm would ordinarily build the standard version in either permission regime. The value of an early diagnosis is 1 with future reuse denied and $3/2$ with future reuse permitted. The first unusual site's reporting advantage of $1/2$ is therefore worth $1/2$ or $3/4$. The initial service margin forgone is $5/8$. The optimal first site changes strictly.

| Outcome from the initial decision | Future reuse denied | Future reuse permitted |
| --- | --- | --- |
| First deployment | Routine | Unusual |
| Expected optimized net contribution | $29/2$ | $59/4$ |
| Probability of a specialized first build | $1/8$ | $3/8$ |
| Probability of a specialized second build | $7/8$ | $25/32$ |
| Expected additional accepted orders on the old workcell | $1/2$ | $7/8$ |

The first build specializes more often because evidence can authorize entry to a customer whose traces now have a future use. The second specializes less often because better evidence sometimes cancels a poor hardware change. The surviving old workcell gains more accepted work through its own model update. Both new units still get built. Those three outcomes are compatible inside one firm at the same prices and order book.

The first-site reversal holds for every forgone initial margin strictly between $1/2$ and $3/4$. Timely local diagnosis is available under both rights regimes. The training right matters when its record is incremental and initial hardware secures access to the later shift. A posted-price extension allows the customer to refuse service. It gives optimized access values $1/4$ and $49/64$ under its two rights regimes. [Customer participation and reuse pricing](FULL_STACK_FIRM.md#how-much-future-demand-changes-an-earlier-machine) · [Historical contingent-plan check](replication/capability/full_stack_vintages.py)

<a id="p24-secondary"></a>

### Secondary-Access Ceiling Corollary

Let $A\ge0$ be the value of direct access to the later customer over the routine continuation in the mechanical state. Suppose a firm that built standard can wait until that state is known, buy *equivalent* access at an all-in net cost $f\ge0$, or decline it. Equivalence includes funding at purchase, the same slot, qualification, information, customer acceptance and lawful reuse. Then standard earns $[A-f]_+$ from later access and first specialization retains only

$$a=A-[A-f]_+=\min(A,f).$$

In the three-vintage economy above the unusual-minus-routine first-site difference at the original $5/8$ forgone margin is

$$\Delta_{\rm site}(A,f)=\tfrac14\min(A,f,2)-\tfrac18.$$

This bound holds on both sides of the prior first-build switch at $a=2$. With the right denied the gap is $-1/8$. With the right granted, a strict switch requires *both* $A>1/2$ and $f>1/2$, and $\min(A,f)=1/2$ gives indifference. Buying for 1 and reselling for $3/4$ gives $f=1/4$. Even with $A=1$ the gap is $-1/16$. The permission is valuable to a later customer relationship while the optimal first deployment stays routine. [Proof, entry and salvage alternatives](PROOFS.md#a6-access)

Two other changes independently overturn the original first-site ranking. A rival with value 2 enters an exclusive second-price sale of that later slot at cost $1/4$ and wins against the incumbent's value of at most 1. The incumbent's first-site gap is $-1/8$. If training is paid before the old cell's independent $5/8$ survival draw, a candidate yields $3/2$ net. The later access premium falls to $1/4$ and the first-site gap to $-1/16$. A field comparison should hold diagnosis rights fixed and record the used unit's qualification, intermediate cash requirements and realized salvage, together with the remaining paid work on the old cell.

<a id="p24-sensing"></a>

### Why better hardware can increase the demand for sensing

The site-choice result conditions on how evidence is produced. The firm can also change that technology in the factory. Consider one source workcell and a horizon with $N$ other compatible uses. A mechanical fix eliminates a fraction $h$ of the otherwise informative failures on the source cell. Let $p_f$ be the initial probability of a useful failure and $q_c$ the probability of capturing a usable record conditional on that failure. For a single source opportunity, yield falls from $p_f q_c$ to $(1-h)p_f q_c$. Suppose the downstream demand for the learned correction survives the source redesign. A usable record creates expected incremental saving $b$ per reachable target after local costs and ordinary learning.

Let $G$ be the discounted direct net gain from improving source reliability, including design, installation and displaced work. Under failure-based recording, the value of redesign is $G-\beta h p_f q_cNb$. A sensor costing $C$ can recover a fraction $\lambda$ of the *useful records lost to the fix* by measuring force precursors on otherwise successful picks. If the sensor has no other use on the original machine, the optimized gain from the option to redesign is

$$\left[G-\beta h p_f q_cNb+[\beta\lambda h p_f q_cNb-C]_+\right]_+.$$

Writing $L=\beta h p_f q_cNb$, the undominated choices pay $0$, $G-L$ and $G-L+\lambda L-C$. If sensing also pays $R_0$ gross on the original machine, that machine is worth $[R_0-C]_+$ relative to keeping it bare. At fixed $G=1,\lambda=1/2,C=1/4$, increasing $L$ through $1/2,5/4,2$ gives an optimized sensor-option value of $0,1/8,0$. At the last point the sensor would gain $3/4$ conditional on redesign, yet the original machine wins. An increase in lost *recoverable* records raises the conditional return to measurement. Actual orders for sensors depend on which hardware the firm chooses. [Analytical option proof and old-machine outside option](PROOFS.md#a7-sensor)

Replace $Nb$ by $\sum_j N_j b_j$ for different tasks, remaining service lives and compatible vintages. A sensor on the new batch can pay because its records improve old machines that will never receive it. Imminent retirement of that installed base can change the new bill of materials. If the same mechanical fix removes the need for the learned correction everywhere, the downstream value must be recomputed. The relative return to operating a reference cell, retaining an archive or simulating rare events depends on whether it supplies equally useful diagnoses on fresh physical jobs.

A recovered trace can supply a trainable policy and can change the information available for the next hardware choice. These are separate margins only after conditioning on what the trained policy itself reveals; assigning both an independent premium can double-count information.


## 7. P2.5 — Diagnostic portfolios, recipient work and manufacturing scale

<a id="p25-release"></a>

### Timely qualification and the sign of the portfolio interaction

A deployment can supply a correction to other sites and earn on a correction found elsewhere. Fix a claimant, a deadline, a validation program and the recipient jobs. Let $C$ denote incumbent qualification, $E_i$ the event that source $i$ alone could qualify on time, $F_C=\Pr(C)$ and $u_i=\Pr(C^c\cap E_i)$. Incumbent recipients earn $B_R$ from one useful release. Site $i$ can earn $b_i$ from receiving it and has net ordinary operating contribution $\pi_i$ with that release withheld. With fixed nonnegative stakes and one sufficient discovery, the site's incremental value is $\pi_i+F_C b_i+u_i(B_R+b_i)$. For two candidates with the same $b$, a higher-yield site 2 beats the higher-margin site 1 exactly when $(B_R+b)(u_2-u_1)>\pi_1-\pi_2$. [Routed source, single-site comparison](https://github.com/amarmurray/robotics-economics/blob/af1cabb95772524db1b34dda3b2667a54c203b43/research/recursive_firm/inquiry/deployment_portfolio/README.md#L20-L38)

For two sources define $\Delta V=V_{11}-V_{10}-V_{01}+V_{00}$. Let $s_i,s_j,d$ be the **unconditional** masses of incumbent misses on which only $i$, only $j$, or both sources would individually succeed. With additive ordinary operating payoffs,

$$\Delta V=b_j s_i+b_i s_j-B_Rd.$$

The pair is complementary, neutral or redundant according as the first two terms sum to more than, equal to, or less than $B_Rd$. Adding recipient-only work of stake $\Delta B$ raises the separate source values by $\Delta B\,u_i,\Delta B\,u_j$ while reducing their interaction by $\Delta B\,d$. Correlation of technical scores alone does not measure timely overlap.

When qualification can require *both* records, let $X_{ab,\ell t}$ mark a usable release on recipient $\ell$ at date $t$ under source grants $ab$. Let $w_{\ell t}\ge0$ be the captured incremental contribution at that date, common across the four grants on the same history. With monotone availability, the recipient contribution to the interaction is

$$\sum_{\ell,t}\beta^t E[w_{\ell t}(\mathbf1_{J_{\ell t}}-\mathbf1_{R_{\ell t}})],$$

where $J$ requires both sources and $R$ succeeds with either alone after an incumbent miss. Its sign is exactly the sign of weighted joint necessity less weighted redundancy. With unit stake and the same event of probability $1/2$, two duplicate discoveries give $\Delta V=-1/2$, while two jointly required records give $+1/2$. An overwritten release, a displaced validation or a changed order book requires the actual four policies and their costs. [Event proof and restrictions](PROOFS.md#a8-release)

<a id="p25-audit"></a>

**Paying to learn whether to buy another source.** A single commissioning expense $c$ buys incremental qualification probability $a_L$ or $a_H$, where $0<a_L<a_H$ and $\Pr(H)=q$. A perfect timely audit earns $E[(a B_R-c)_+]-(E[a]B_R-c)_+$. It peaks at the ordinary purchase threshold $c/E[a]$ and vanishes at or below $c/a_H$ and at or above $c/a_L$. For $(a_L,a_H,q,c)=(1/4,3/4,1/2,1/2)$ its value is $0,1/8,0$ at stakes $2/3,1,2$. The varying quantity is the stake in a prospective source purchase. [Proof and zero-low-yield boundary](PROOFS.md#a8-audit)

<a id="p25-scores"></a>

**What three observed cells identify.** The selected emergent-skills scores in Open X Table II imply a nominal four-cell interaction of $603/10-x$ percentage points, where $x$ is the missing Google-plus-Bridge-only score. The observed conditional Bridge gain is 33 points. Missing scores of 50 and 70 both respect monotone inclusion on that suite and imply opposite interaction signs. These are contrasts among reported evaluation protocols. The missing cell, effective mixture comparability, qualified recipient work and captured value remain unidentified. To test the economic prediction, assign neither source, each alone and both across independent release groups. Cross those grants with recipient-only work at reserved capacity, hold ordinary learning available, and price displaced validation. Record the resulting batch commitment and accepted work. [Sharp score bounds for both suites](PROOFS.md#a8-scores) · [Open X, Table II](https://arxiv.org/html/2310.08864v9)

<a id="p25-gaussian"></a>

### A design decision with two unresolved causes

For a continuous hardware design, information instead changes the action that minimizes a loss. A calibration record that never changes that action on its own can become valuable after a mixed reading.

Let $\theta$ be a parameter relevant to the next hardware design. Let $\nu$ be a shared nuisance parameter affecting the interpretation of operating records. Before the focal experiments,

$$
\theta\sim N(\mu_0,S),\qquad
\nu\sim N(\nu_0,T),\qquad \theta\perp\nu,
\qquad S,T>0.
$$

Here $S$ and $T$ are variances. The prior includes what the firm has already learned through ordinary work. The comparison does not make the ordinary firm forget its existing evidence.

Two feasible source configurations produce

$$
y_A=\nu+\varepsilon_A,\qquad
y_B=\theta+\nu+\varepsilon_B,
$$

where measurement errors are mutually independent Gaussian variables, independent of $(\theta,\nu)$, with zero means and variances $r_A,r_B>0$. Gaussianity is required for the conditioning and ex ante formulas below; moments alone are insufficient.

For an applied interpretation, suppose the next design must accommodate a task-specific load, while an uncertain calibration parameter affects the readings used to infer that load. Production configuration $B$ mixes the two. A reference operation at $A$ isolates the calibration parameter. This is a local, stylized measurement model. It requires a reason that the same nuisance affects both records; arbitrary sites do not satisfy it.

The firm first chooses a source portfolio $E\subseteq\{A,B\}$. Its current net cost includes hardware, integration, measurement, permissions, support and the value of ordinary service displaced. After the records arrive, the firm chooses its next design and manufacturing quantity. Both sources and all subsequent designs satisfy the maintained service requirements. Failure to meet those requirements is not a free learning technology.

#### The state must preserve relationships between unknowns

Let $s_E$ denote the posterior variance of $\theta$. Gaussian conditioning gives

$$
s_\varnothing=s_A=S,
$$

$$
s_B=S-\frac{S^2}{S+T+r_B}.
$$

Observing $A$ first leaves nuisance uncertainty

$$
T_A=\frac{Tr_A}{T+r_A}.
$$

Therefore,

$$
s_{AB}=S-\frac{S^2}{S+T_A+r_B}
<s_B<S.
$$

The order of acquiring the two measurements does not change this final posterior. After $B$, the posterior covariance between $\theta$ and $\nu$ is

$$
\operatorname{Cov}(\theta,\nu\mid y_B)
=-\frac{ST}{S+T+r_B}.
$$

This covariance explains the mechanism. If the firm subsequently learns that more of the observed discrepancy came from calibration, it revises how much came from the task requirement.

A scalar record of current task performance is not generally a sufficient state for this subsequent decision. The firm needs the relevant joint posterior, or records and a valid likelihood from which it can recover it. Retaining raw files is not itself necessary if a sufficient statistic preserves the required relationships. Retaining files without an interpretable measurement model is not sufficient either.

### 3. Proposition: individually weak sources can be jointly valuable

Begin with a fixed recipient exposure $W>0$. The firm's future design $x$ incurs expected loss

$$
W E[(x-\theta)^2\mid D].
$$

The optimal design is the posterior mean, $x^*=E[\theta\mid D]$, and its remaining expected loss is $Ws_E$. Define gross information value relative to the existing prior as $L_E=W(S-s_E)$.

It follows that

$$
L_A=0,\qquad
L_B=\frac{WS^2}{S+T+r_B},
$$

while

$$
L_{AB}=\frac{WS^2}{S+T_A+r_B}.
$$

Hence

$$
\boxed{
L(A\mid B)
=
\frac{WS^2(T-T_A)}
{(S+T_A+r_B)(S+T+r_B)}
>0=L(A\mid\varnothing).
}
$$

**Proof.** The posterior mean minimizes quadratic loss. Substituting the posterior variances and subtracting gives the displayed expression. Since a finite-precision observation of $\nu$ reduces its variance, $T_A<T$, and every denominator is positive.

The information sources are complements for this decision. A site supplying no standalone improvement to the target design can belong in the optimal portfolio because it explains a different site's evidence. Ranking each deployment by its standalone data contribution would miss that portfolio.

The inequality is for this quadratic decision and observation law. A common independent outage that observably erases both readings half the time halves the fixed-exposure gain. Correlated measurement errors can erase it entirely even with a shared nuisance. With $S=T=1$, $r_A=r_B=2$ and error covariance $-1$, $s_{AB}=s_B=3/4$. The discrete duplicate-source result above uses separate counterfactual release events. [Conditional-covariance criterion](PROOFS.md#a9-gaussian)

#### Faster accumulation can increase the value of a different source

Suppose $B$ is observed $n$ times with independent measurement errors but the same $\theta$ and $\nu$. Its mean reading has noise variance $r_B/n$. Replacing $r_B$ by this quantity gives

$$
s_{B,n}=S-\frac{S^2}{S+T+r_B/n}.
$$

Thus

$$
\lim_{n\to\infty}s_{B,n}=\frac{ST}{S+T}>0.
$$

The repetition identifies $\theta+\nu$ increasingly well. It does not identify the decomposition.

In the fixed-exposure benchmark, more precise $B$ observations also increase the marginal value of $A$. Writing $r$ for the remaining noise of the average $B$ observation,

$$
\frac{\partial L(A\mid B)}{\partial r}
=
-L(A\mid B)
\left[
\frac{1}{S+T_A+r}+\frac{1}{S+T+r}
\right]<0.
$$

This contrasts with independent chances of finding the same rule: for a fixed prize and common success probability u, discovery probability 1-(1-u)^n has diminishing increments across n opportunities. One source can then substitute for another. When one source separates causes mixed by another, improving the latter can make the former more valuable. “Faster learning” has to identify which part of the learning technology improved.

For a fixed cost of obtaining $A$, a firm can therefore initially concentrate on $B$ and later add $A$ as the accumulated $B$ evidence makes the contrast worth buying. That is a comparative static holding the recipient exposure and costs fixed. Aging recipients, shorter remaining deadlines or changing demand can reverse the chronological prediction.

The information floor also has a sharp boundary. If each $B$ observation redraws an independent nuisance with a known mean, averaging removes nuisance uncertainty. If the firm can vary $B$'s known loading on $\nu$, it may generate the necessary contrast without another site. A cheap factory test may dominate a new deployment.

### 4. The next design and fleet are choices

A fixed $W$ makes the recipient fleet an external input. To endogenize it, let one unit of the next vintage produce operating surplus

$$
m+a\theta-\kappa(x-\theta)^2.
$$

The constant $m$ is captured service value net of ordinary linear costs, including the relevant per-unit manufacturing expense. The coefficient $a$ lets the same unknown influence the attractiveness of the opportunity. The mismatch term prices avoidable rework, adjustment or another real cost of choosing the wrong design. It is a cost specification, not a formula for physical throughput.

Let expanding the cohort to $N\geq0$ units incur an additional cost $\gamma N^2/2$, with $\gamma>0$ and $\kappa>0$. This represents a specified increasing marginal manufacturing or integration cost. An appropriate declining marginal demand value can produce the same reduced form. We do not count both explanations as separate costs. Capacity is continuous here; integer units require finite differences.

After evidence $D$, suppose $\theta\mid D\sim N(\mu_D,s)$. Expected profit is

$$
\Pi(N,x\mid D)
=
N\left[m+a\mu_D-\kappa\{(x-\mu_D)^2+s\}\right]
-\frac{\gamma}{2}N^2.
$$

Both design and quantity are chosen after the observations and before the new batch is committed.

#### Proposition: evidence changes design, scale and entry

For positive production, the optimal design is

$$
\boxed{x^*(D)=\mu_D.}
$$

The optimal manufacturing quantity and continuation value are

$$
\boxed{
N^*(D)=\frac{[m+a\mu_D-\kappa s]_+}{\gamma},
\qquad
V(D)=\frac{[m+a\mu_D-\kappa s]_+^2}{2\gamma}.
}
$$

Here $[z]_+=\max(z,0)$.

**Proof.** Conditional expected squared mismatch equals $(x-\mu_D)^2+s$, minimized at $x=\mu_D$. The remaining objective is a strictly concave quadratic in $N$; its nonnegative maximizer gives the two expressions. If $N=0$, the unused design is immaterial.

There are two effects. A more accurate design reduces expected mismatch costs. The content of the evidence also changes the chosen quantity: favorable evidence can justify a larger batch, while unfavorable evidence can stop a batch. Information is valued against a competent manufacturer that already chooses its best design and quantity from its prior.

#### An exact ex ante value

For a predetermined Gaussian experiment portfolio, posterior variance $s$ is nonrandom and

$$
\mu_D\sim N(\mu_0,S-s).
$$

Define

$$
M(s)=m+a\mu_0-\kappa s,\qquad
\omega(s)=|a|\sqrt{S-s},\qquad z(s)=M(s)/\omega(s).
$$

Let $\Phi$ and $\phi$ be the standard normal distribution and density. Integrating the positive part of the optimized profit gives

$$
\boxed{
H(s)
=
\frac{
\{M(s)^2+\omega(s)^2\}\Phi(z(s))
+M(s)\omega(s)\phi(z(s))
}{2\gamma}.
}
$$

For $\omega(s)=0$, the expression is understood as $[M(s)]_+^2/(2\gamma)$. The corresponding expected quantity and entry probability, when $\omega>0$, are

$$
E[N^*]=\frac{M\Phi(z)+\omega\phi(z)}{\gamma},
\qquad
\Pr(N^*>0)=\Phi(z).
$$

These moments apply before a fixed portfolio's outcomes are seen. If the firm selects further measurements in response to early signals, the selection must be integrated explicitly; the unconditional formula cannot simply be applied to the selected sample.

<a id="p25-cap"></a>

### What determines the marginal value of learning?

Differentiating the preceding continuation value yields

$$
\boxed{
-H'(s)
=
\kappa E[N^*]
+
\frac{a^2}{2\gamma}\Pr(N^*>0).
}
$$

**Proof.** Write optimized value as $Z_+^2/(2\gamma)$ for a normal variable $Z$ of mean $M$ and variance $\omega^2$. Its expected derivative with respect to $M$ is $E[N^*]$. Its derivative with respect to $\omega^2$ is $\Pr(Z>0)/(2\gamma)$. Since $dM/ds=-\kappa$ and $d\omega^2/ds=-a^2$, the result follows. The formula holds in the interior with positive dispersion; at degenerate boundaries use one-sided limits.

The first term values reducing mismatch on the units the firm ends up manufacturing. The second values adapting entry and scale. Under a physical cap $\bar N$, write $Z=m+a\mu_D-\kappa s$ and $N_c=\min(\bar N,[Z]_+/\gamma)$. The Gaussian interior gives $-H_c'(s)=\kappa E[N_c]+a^2\Pr(0<Z<\gamma\bar N)/(2\gamma)$. At a saturated batch, an extra favorable signal can improve design but cannot increase quantity. A finite two-state example raises optimized value from $1/2$ to $9/4$ while expected units fall from 1 to $1/2$. [Capped envelope and finite example](PROOFS.md#a9-cap)

This is a concrete replacement for multiplying a learning gain by an externally fixed fleet. The exposure that makes precision valuable is partly created by the same precision. For a finite variance reduction, integrate the marginal expression over the interval; adding a separate data premium to $H$ would double-count its effect on production value.

For the next investment, the marginal expected net surplus conditional on the chosen design is

$$
m+a\mu_D-\kappa s-\gamma N.
$$

At an unconstrained interior optimum it is zero. An improvement can initially raise this margin, induce a larger batch, and leave the margin on the final chosen unit back at zero. This is an investment condition in value units. It is not a claim that physical $MPK_r$ equals zero.

The existing definition of physical $MPK_r$ remains the vector of additional accepted services from a specified commissioned robot, holding other stocks and the order book fixed while reoptimizing dispatch. Knowledge can change that vector when it changes physical feasibility. The present mismatch-cost model can instead increase investment value by reducing costs without changing accepted physical output. The two outcomes must be measured separately.

<a id="p25-joint"></a>

### Joint source entry with endogenous manufacturing

Let $\beta$ discount the manufacturing continuation to the source decision date, and let $d_A,d_B$ be the sources' current net costs relative to the maintained ordinary-production alternative. Define

$$
G_B=\beta[H(s_B)-H(S)],
\qquad
G_{AB}=\beta[H(s_{AB})-H(S)].
$$

The four feasible portfolio values, relative to neither new source, are

| Source portfolio | Incremental optimized value |
| --- | --- |
| Neither | $0$ |
| $A$ | $-d_A$ |
| $B$ | $G_B-d_B$ |
| Both | $G_{AB}-d_A-d_B$ |

#### Proposition: the portfolio can pay when neither site pays alone

For $d_A,d_B\geq0$, both sources are optimal, allowing ties, exactly when

$$
\boxed{
d_A+d_B\leq G_{AB},
\qquad
d_A\leq G_{AB}-G_B.
}
$$

**Proof.** The first inequality compares both sources with neither. The second compares both with $B$. Since $A$ alone has nonpositive value, those comparisons also dominate $A$. Necessity follows from the same comparisons.

Because $H$ falls with residual variance, the extra contrast can produce a strictly positive gap $G_{AB}-G_B$. Costs can then satisfy $d_A>0$, $d_B>G_B$ and $d_A+d_B<G_{AB}$. Neither source is attractive alone, but the pair is.

If source costs are negative because current service earns sufficient contribution, retain the additional comparison $d_B\leq G_{AB}$. If source obligations create shared costs, replace $d_A+d_B$ with the actual portfolio cost. If cash, engineering or customer permissions rule out a portfolio, remove it from the feasible menu. Positive expected value does not establish dated funding feasibility.

At independent unit variances with $a=0,m=\kappa=\gamma=\beta=1$, the two sources together earn $1/100$ net at costs $(1/100,3/50)$, and each alone loses. A shared engineering obligation of $1/50$ turns the joint net value into $-1/100$. Requiring each source to use the same sole validation slot before tooling removes the pair from the feasible menu. The information conditional on receiving both records has precisely the same value. [Cost and feasibility calculation](PROOFS.md#a9-entry)

<a id="p25-external"></a>

**An equivalent outside experiment.** An onboard reference costs $F_h$ to install, followed by $c_{on}$ per use. Without it the firm may buy an equally timely, lawful external contrast for $c_{ext}\ge c_{on}$. Let $g_B$ be the conditional gross gain from that contrast after seeing $B$. The hardware premium is $\beta E[(g_B-c_{on})_+-(g_B-c_{ext})_+]-F_h\le\beta(c_{ext}-c_{on})-F_h$. At equal prices $1/4$ and setup $1/8$ the onboard option loses $1/8$ for every posterior. This bound prices a supplier that can reproduce the same decision. [Proof and adaptive versus prepaid acquisition](PROOFS.md#a10-external)

#### A conditional competitive implication

In this uncapped expansion model, reducing posterior variance weakly increases expected manufacturing quantity. Also $H_m(s)=E[N^*(s)]$. Thus

$$
\frac{\partial}{\partial m}
\{H(s_{AB})-H(s_B)\}
=
E[N^*(s_{AB})]-E[N^*(s_B)]\geq0.
$$

A reduction in captured unit margin can weaken the firm's incentive to acquire the complementary source, even with the same observation technology. This is a partial-equilibrium comparison in a stipulated margin. Competition, customer pricing and industry-wide quantities are not solved here.


<a id="p2-journal"></a>

## 8. P2.J — Candidate market and information extensions

P2.J1 and P2.J2 add separate institutions to P2.4 and P2.3. They do not alter P2.1–P2.5 or inherit the core's signed verdict. All examples in this section are exact synthetic economies. Their analytical proofs and boundary cases are in two named appendices; the combined [Fraction verifier](verify_p2_journal.py) checks named finite witnesses without a solver or parameter sweep.

<a id="p2-j1"></a>

### P2.J1 — A competitive price for equivalent later access

Preserve the paid-work, information and funded-build primitives of P2.4. A negligible focal operator makes the same per-unit first-site decision while taking prices in a larger secondary market. An older rival fleet supplies equivalent later access to a successor cohort. Equivalence includes the required hardware, timely admission, qualification and lawful reuse. The focal firm's direct admission credential is personal, and its own units remain committed to service through the relevant window. Their common terminal value is already included. Selling, subletting, licensing a report or hiring a substitute cannot release a cheaper equivalent package in this institution. If one can, its net proceeds or cost belongs in the comparison and the inherited first-site formula must be rederived.

There is mass $M>0$ of older rival machines. Owner type $x$ has density $1/\kappa$ on $[0,\kappa M]$, with $\kappa>0$, and total keep/disposal value $s+x$. After one transfer-and-use window a competitive outside sector pays $S=(1-d)s$, where $s>0$ and $0\le d\le1$. The owner's total reservation value already includes $S$: the residual use component is $ds+x$. These are two-vintage supply primitives, not an additional salvage receipt on top of $s+x$. A fraction $h$ of each owner type can transfer the hardware; conditional on that eligibility, fraction $b$ carries the required transferable reuse licence. Eligibility is independent of $x$, with effective fraction $e=hb$. New users of mass one have access values uniformly distributed on $[0,1]$. At gross purchase price $P$, net round-trip access costs $p=P-S$. No price quoted here is a customer-specific empirical estimate.

Competitive buyer and seller optimization gives, for $0\le p\le1$,

$$D(p)=(1-p)_+,\qquad Q_s(p)=e\min\{(p-ds)_+/\kappa,M\}.$$

**P2.J1.** For $e>0$ and $c=ds<1$, the unique active secondary-market price and quantity are

$$\boxed{p_{\mathrm{used}}^*=\max\left\{\frac{\kappa+ec}{\kappa+e},\ 1-Me\right\},\qquad Q^*=1-p_{\mathrm{used}}^*,\qquad P^*=S+p_{\mathrm{used}}^*.}$$

The first price clears the sloping supply branch; the second clears the stock-constrained branch. Stock binds when $1-c\ge M(\kappa+e)$, with the two formulas meeting at equality. More transferable equivalent stock weakly lowers the price; greater depreciation raises its sloping-branch component and leaves a binding stock price unchanged. If $e=0$ or $c\ge1$, no positive mass of equivalent bundles trades. That case has no observed equivalent-access transaction price; it is not represented by a fictitious infinite sale.

With future reuse denied, optimized access remains $A=0$ and unusual minus routine is $-1/8$. With reuse permitted, $A=1$ and the signed secondary-access ceiling gives

$$\boxed{\Delta_{\rm site}=-\frac18+\frac14\min\{1,p_{\mathrm{used}}^*\}.}$$

An active market keeps the first site routine strictly when

$$\kappa<e(1-2ds)\quad\text{and}\quad Me>1/2.$$

Replace both signs with weak inequalities to characterize $\Delta_{\rm site}\le0$; equality in at least one yields a site tie. Otherwise an active-market price above $1/2$ makes the unusual first site strictly optimal. Without equivalent access, the original permitted-right gap is $+1/8$. This is a shift relative to the no-rights/current-margin benchmark, not a welfare-inefficiency theorem. Depreciation here concerns rival used equipment; it does not change the surviving beneficiary workcell's demand or survival in P2.4.

For $s=M=h=b=1$, $d=1/8$ and $\kappa=1/6$, equilibrium gives $S=7/8$, $P^*=9/8$, $p_{\mathrm{used}}^*=1/4$ and $Q^*=3/4$. The first-site gap is exactly $-1/16$. Both the price and its resale deduction are derived within this market. Cutting effective transferable stock enough can instead put the price above $1/2$; zero transferable reuse rights restores $+1/8$ while physical machines may still trade for other purposes. [Supply, demand, cutoff and no-arbitrage proof](P2_J1_SECONDARY_ACCESS.md)

**Rights as a conditional commitment device.** Suppose an OEM controls the relevant transferable license and, before the first site is chosen, can commit to either open secondary licensing or a restricted regime that puts access strictly on the other side of the cutoff. Let $w$ be its incremental margin on a specialized first build, already inside P2.4's stated build cost, and $K$ its incremental private policy cost, including its own lost receipts, on the same program denominator. The probability of that first specialized build rises from $1/8$ to $3/8$, giving conditional policy gain $w/4-K$. If the policies induce the same first site, this probability channel creates no gain. This price-taking comparison alone does not solve an aggregate demand response or a later incentive to waive the restriction.

The appendix supplies a separate, fully repriced commitment corollary. Add a mass-one continuum of focal operators with independent core states to the outside secondary market. Let $\bar q\in[1/4,3/4]$ be their mean probability of a timely first report. The mass that builds standard and later discovers a mechanical state is $m_F(\bar q)=(1-\bar q)/2$; those operators strictly buy equivalent access at any all-in price below 1. Set $s=M=h=1$, $d=1/8$, $\kappa=1/6$, and a public, binding administrative licence fee $\tau=1/8$. Opening the secondary licences after the first builds are sold yields a competitive all-in access price and quantity

$$u(\bar q)=\frac{\kappa[1+m_F(\bar q)]+ds+\tau}{\kappa+1}=\frac{6-\bar q}{14},\qquad Q(\bar q)=1-u(\bar q)+m_F(\bar q)=\frac{15-6\bar q}{14}.$$

Hardware sellers receive the net price $u-\tau$; the OEM receives $\tau Q$. These receipts are positive after either earlier site choice, so an uncommitted OEM opens licensing once build margins are sunk. Every possible mixture gives $u<1/2$. Anticipating the waiver, all focal operators therefore choose routine uniquely: $u_R=23/56$, $Q_R=27/28$, royalty receipts $27/224$, and first-site gap $-5/224$. An enforceable no-transfer policy instead gives the unusual first site and no licence receipts. With aggregate incremental policy cost $K_0$, its ex ante gain is

$$\boxed{\Delta\Pi^{commit}=\frac{w}{4}-\frac{27}{224}-K_0.}$$

At $w=1,K_0=1/16$ this is $15/224>0$: the OEM prefers to commit beforehand but would reopen licensing later if able. At $K_0=1/3$ the gain is $-137/672$, so the OEM declines commitment. All margins, quantities and royalties now use the same mass-one program; focal demand is included in clearing. The new result still fixes the administrative fee, primary prices, inherited stock and durability. Optimizing monopoly royalties or allowing a separately available cheap licence changes the game. The enforceable instrument and actual data-use authority are assumptions, not facts inferred from hardware title. [Policy game, timing and proof](P2_J1_SECONDARY_ACCESS.md)

<a id="p2-j2"></a>

### P2.J2 — Privately optimal exclusion despite a feasible buyout

All but the last customer have migrated. The final site's exit removes a shared release obligation that survives its best retained-version, adapter, outside-test and waiting alternatives. A sponsor represents all retirement beneficiaries and captures known gain $B^J$, excluding the customer's own net moving cost. The customer privately knows whether its cost is $c_L$ or $c_H$, where $0<c_L<c_H$ and $\Pr(L)=q\in(0,1)$. Transfers are legally unrestricted, enforceable and fully financed. The sponsor makes one binding offer at the last decision point permitting the release. Rejection retains legacy service and expires this opportunity; a further effective offer would define a different game.

For a direct menu let $x_i$ be migration probability and $t_i$ expected compensation after report $i$. Individual rationality requires $t_i-c_i x_i\ge0$; incentive compatibility requires each type to prefer its own report. These constraints imply $x_L\ge x_H$. Their minimum feasible transfers are

$$t_H=c_Hx_H,\qquad t_L=c_Lx_L+(c_H-c_L)x_H.$$

Both parties are risk neutral. Weak IC/IR uses truthful reporting and acceptance when indifferent; the appendix gives strict-offer robustness. The sponsor's expected profit is

$$q(B^J-c_L)x_L+\big[(1-q)(B^J-c_H)-q(c_H-c_L)\big]x_H.$$

**P2.J2.** For $B^J>c_L$, low types migrate. The high type is excluded below $\overline B^J=c_H+q(c_H-c_L)/(1-q)$, migrates above it, and may receive any migration lottery at equality. The allocation statement holds over all incentive-compatible, individually rational menus, including randomized release and signed transfers. In the open region

$$\boxed{0<c_L<c_H<B^J<c_H+\frac{q}{1-q}(c_H-c_L),\qquad 0<q<1,}$$

both types could migrate efficiently, but the sponsor chooses low-only migration. The last obligation persists with probability $1-q$ and expected lost release surplus is $(1-q)(B^J-c_H)$. Serving the high type would also pay the low type rent $c_H-c_L$. The sponsor optimally declines that rent expense. [Full IC/IR proof, no-trade region, equalities and strict participation](P2_J2_PRIVATE_LEGACY_COSTS.md)

At $(c_L,c_H,q,B^J)=(1,2,3/4,3)$, low-only profit is $3/2$ versus $1$ under pooling, and lost joint surplus is $1/4$. Keeping costs and gain fixed but changing $q$ to $1/4$ makes full migration optimal. At $q=3/4$, $B^J=5$ is the high-type tie; $B^J=6$ strictly clears both types. An efficient payment of $c_H$ remains feasible and profitable on the exclusion region. With complete information the sponsor can pay each realized cost and clear both types. With enough time to renegotiate after rejection, it can profitably raise its offer to a high type, and low types can anticipate that. The candidate result therefore concerns private cost, offer power and commitment, rather than an impossibility of efficient bargaining. Its screening tools are established; the paper-specific object is the common release unlocked by the final configuration. [Baron–Myerson](https://doi.org/10.2307/1912769) · [Different two-sided information environment: Myerson–Satterthwaite](https://doi.org/10.1016/0022-0531(83)90048-0)

<a id="p2-gatec"></a>

## 9. Bounded institutional evidence: Intuitive Surgical's Xi-to-5 transition

**Prepared for independent scoped Gate C review; no Gate C pass or causal estimate is claimed.** The fixed source is [installed_base_intuitive_surgical.json](../../research/evidence/installed_base_intuitive_surgical.json) at base `8b951d979a64deffdf945b28a1d6cad57c2c1059`. It contains sixteen explicit unidentified-parameter values, all `null`, and remains byte-identical. The packet's earlier Gate B status is preparation provenance; the subsequent [signed referee verdict](https://github.com/amarmurray/robotics-economics/blob/68e6e9becf79957118f6de38521d9461a071fedf/reviews/autonomous_firm_referee.md#5-gate-b-re-review-verdict--2026-11-29) governs the core. It does not sign the new extensions.

### States, choices, information and observable outcomes

The observation unit needed for the theory is a hospital, its supported configuration, executed contract and dated release decision. The current sources are product-level disclosures and company reports. Their mapping is therefore institutional rather than a matched hospital panel.

| Reported feature | Formal state or decision it helps specify | Boundary for interpretation |
|---|---|---|
| Purchases, sales-type leases and fixed-payment or usage-based operating leases; usage fees generally billed monthly in arrears by procedure. | P2.1: acquisition arrangement and billing unit. | A per-procedure lease cannot calibrate the fixed-hourly speed mechanism. Executed rates and margins are unknown. |
| X, Xi and 5 generally share instruments; Si instruments are incompatible with those platforms; force-feedback instruments require 5. | P2.3–P2.4: supported configuration and a possible recipient vintage. | Component compatibility does not establish complete interchangeability, qualification or data transfer. |
| Negotiated trade-ins, some specified-price trade-in rights, and some lease upgrade options whose terms await negotiation. | P2.3/J2: a feasible migration bargain and retained-equipment alternative. | The disclosures identify neither a last-customer veto nor private-cost screening or bargaining failure. |
| Traded-in systems can generally be reconditioned and resold. | P2.4/J1: a potential physical secondary route. | Equivalent access still requires timing, qualification and lawful reuse; no equilibrium access cost is observed. |

Source for these reported features: [FY2025 Form 10-K, filed February 3, 2026, Instruments and Accessories; Note 2, System sales, Transactions involving system trade-ins, and Intuitive System Leasing](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000010/isrg-20251231.htm). These are reported commercial structures and component capabilities, rather than the terms of an identified hospital transaction.

For the quarter ended December 31, 2025, Intuitive reported 532 da Vinci placements, of which 303 were da Vinci 5. Separately, 250 placements used operating leases, including 150 usage-based leases. The release supplies no model-by-lease cross-tabulation. These counts establish coexistence of vintages and acquisition arrangements; they cannot assign a tariff to a named Xi-to-5 transition. [Q4 2025 earnings release, January 22, 2026, system placements and operating leases](https://www.sec.gov/Archives/edgar/data/1035267/000103526726000006/q425ex-991earningsrelease.htm)

### The sixteen explicit nulls

Every key below names `unidentified_parameters.<key>.value` in the unchanged packet. `null` means unidentified, never zero. The reason and required observation are retained in full in the packet; this table makes every missing quantity visible in the manuscript.

| Exact key | Value | Missing identifying observation |
|---|---|---|
| `site_tariff_and_capital_price` | `null` | Dated site contract, fee schedule, service bundle and invoice. Aggregate categories reveal no site price or minimum. |
| `per_procedure_margin` | `null` | Claimant-specific receipts and incremental consumables, labor and service costs. Company revenue does not supply a case margin. |
| `procedure_demand_response_to_speed` | `null` | Matched tariffs, an identified speed change, assigned work, capacity and displaced alternatives. Placement counts do not identify demand response. |
| `site_specific_accessory_compatibility` | `null` | Site SKUs, software versions, permitted combinations and qualification results. Selected component examples are incomplete. |
| `actual_xi_to_5_trade_in_terms` | `null` | Signed credit and invoice linking old/new serial numbers, site and dates. Aggregate trade-ins do not establish this pairing. |
| `legacy_customer_reservation_values` | `null` | Keep-Xi outside option, net moving requirements and dated offers, acceptance or refusals. Negotiation rights do not reveal a reservation value. |
| `last_legacy_customer_veto` | `null` | Configuration obligations and consent rights joined to the validation queue, last exit and subsequent release. A transition alone does not identify a veto. |
| `shared_release_validation_hours_freed` | `null` | Version-level labor and configuration rosters across earlier and final exits, with alternatives priced. No released hours are reported. |
| `retirement_gain_to_other_customers` | `null` | Other-site gains attributable to the freed check, net of separate-release alternatives. A causal shared gain is unobserved. |
| `minimum_funded_migration_subsidy` | `null` | Reservation values, common gain, enforceable transfer terms and dated funds. A trade-in credit alone does not identify the minimum. |
| `release_interval_by_configuration` | `null` | Version IDs, release and installation dates, markets and support obligations. General update statements do not measure intervals. |
| `telemetry_reporting_cadence` | `null` | Eligible cases, versioned capture/upload/delivery timestamps and omissions. Report availability does not establish cadence. |
| `future_data_reuse_permission_at_first_decision` | `null` | Grants or denials by category, recipient and purpose as known initially. User access to records does not establish training rights. |
| `cross_vintage_transfer_yield` | `null` | An authorized later record linked to a change and comparable accepted older-system work with/without it. Compatibility does not measure yield. |
| `secondary_market_equivalent_access_cost` | `null` | A feasible quoted route including qualification, delay, finance, net resale and equivalent rights. Potential resale is insufficient. |
| `effect_of_future_rights_on_first_deployment` | `null` | Matched initial menus and choices under allowed/denied later reuse. Product documentation supplies no choice counterfactual. |

### What the extensions would require observing

P2.J1 requires the supply of *equivalent* bundles, reservation values, depreciation, transfer eligibility, actual prices and the availability of separate relicensing. None is estimated by substituting the synthetic market formula into the packet. P2.J2 additionally requires the support and probability of private migration costs, the sponsor's captured gain, who knows the cost, the actual offer sequence, and why another bargain cannot clear the same release. The reservation-value null does not identify a two-type distribution.

A discriminating release study would follow the same supported configuration through successive migrations, compare labor and releases after earlier exits with the final exit, and price a separate version, adapter, outside testing and waiting. A secondary-access study would record the full later-access menu known at the first deployment choice and trace permissions to accepted work by vintage. Evidence that another offer or an equally timely licensed used machine was feasible would challenge the proposed obstruction directly. These are identification requirements, not reported field results.

Cross-case references have separate jobs. The [Symbotic–Walmart packet](../../research/portfolio/empirical_target_symbotic.json) concerns category-specific contractual permissions. The [Robin packet](../../research/recursive_firm/operational_anchor_robin.json) concerns physical attempts, selected records and execution-policy improvement. Neither identifies Intuitive's contract, private migration costs, used-access price or economic cross-vintage yield. No null is filled by borrowing a quantity from another case.

## 10. Contribution boundaries and proof ownership

<a id="p2-priority"></a>

| Claim | Closest existing result | Incremental claim and observable |
|---|---|---|
| P2.1 | Conditional option value and performance contracting already price contingent decisions and service quality. [Kim, Cohen and Netessine](https://doi.org/10.1287/mnsc.1070.0741) | Assign a job schedule before sampling and record when the displaced job becomes observable. At equal accepted output, compare meter-specific supplier receipts with development expense. |
| P2.2 | Cabral–Riordan endogenize how winning a sale changes accumulated experience and current price. [Learning-curve model](https://pages.stern.nyu.edu/~lcabral/publications/Econometrica%201994.pdf) | Here an ordinary team also learns and the rival path is supplied. Measure incremental qualification at preassigned exposures against unchanged orders, including early and late misses. |
| P2.3 | Installed-base incompatibility can delay adoption. Complete contracting can reallocate gains from a technical change. [Farrell–Saloner](https://www.jstor.org/stable/1816461) · [Coase](https://doi.org/10.1086/466560) | Observe whether migrating the last site actually removes a reusable check before another order expires. Recover the consent right, credible alternative and transferable claims. |
| P2.4 | Durable-goods commitment, resale, obsolescence and cumulative innovation already price the effects of later vintages and rights on earlier investment. [Coase](https://doi.org/10.1086/466731) · [Bulow](https://doi.org/10.1086/261058) · [Waldman](https://doi.org/10.2307/2118504) · [Scotchmer](https://doi.org/10.1257/jep.5.1.29) | A future training permission can switch the *first paid site* at fixed local diagnosis rights. Measure its incremental value against qualified secondary access, remaining orders on old machines and the best feasible rival. |
| P2.5 | Signal complementarity has general decision-theoretic characterizations. Production data can already spill across tasks. [Börgers, Hernando-Veciana and Krähmer](https://doi.org/10.1016/j.jet.2012.12.012) · [Farboodi, Koh and Xia](https://www.nber.org/papers/w35320) | Vary two source grants and the recipient work that can use the correction. Measure signed interaction, validation displacement, design loss and the batch actually committed. |
| P2.J1 · candidate | Coase/Bulow/Waldman already make durable supply, resale and commitment consequential. [Coase](https://doi.org/10.1086/466731) · [Bulow](https://doi.org/10.1086/261058) · [Waldman](https://doi.org/10.2307/2118504) | Derive the equivalent-access price and first-site cutoff; in the aggregate corollary, distinguish a binding licence restriction from a profitable later waiver. Observe portable rights, actual quotes, stock, resale and the dated ability to relicense. |
| P2.J2 · candidate | One-sided screening already trades off allocation and information rents. [Baron–Myerson](https://doi.org/10.2307/1912769) | Apply the rent cutoff to a final configuration's shared release. Observe private net moving requirements, feasible offers, the cost-verification opportunity and whether another offer could clear the same release. |


P2.4 and P2.5 retain their signed workshop-level contribution grades. P2.J1 adds a conditional competitive secondary market and a rights-policy comparison; P2.J2 applies one-sided screening to the last release obligation. Their journal contribution grades await independent assessment. No general equilibrium of durability and primary pricing, general signal ordering, or estimate of returns to vertical integration is claimed. Grossman–Hart derive investment incentives from residual control, and Imas–Koh–Legg derive organizational outcomes from competence and coordination. Our comparisons preserve competent contractual alternatives. Tutor identifies posted billing units, Universal Robots identifies migration work for specified controllers, and Open X reports technical outcomes on selected suites. Intuitive's bounded mapping is in §9. Case-specific margins, exact release costs, implementation dates, reuse yields, the missing evaluation cell and causal effects on manufacturing remain unidentified. [Grossman–Hart](https://doi.org/10.1086/261404) · [Imas–Koh–Legg](https://arxiv.org/abs/2611.05417)

<a id="p2-proof-map"></a>

### Proof and replication map

| Claim | Analytical location and current finite checks | Historical coverage and owner |
|---|---|---|
| P2.1 | [Observed slot](PROOFS.md#a1-slot), [tariff menu](PROOFS.md#a2-tariffs). Checks B1–B2. | [Choosing the First Deployment](Choosing_the_First_Deployment.md) and [The Autonomous Firm](The_Autonomous_Firm.md). `check_allocation` and `fixed_rate_case` cover the original comparisons. Correlated rescue faults are a distinct operating appendix. |
| P2.2 | [Exposure set](PROOFS.md#a3-windows), [adaptive investigation](PROOFS.md#a4-failure). Checks B3–B4. | [When Faster Learning Pays](When_Faster_Learning_Pays.md) §§1–3, `check_deadlines` and `check_adaptive_schedules`. Rival response belongs to P1. |
| P2.3 | [Pure moves, transfers and the last veto](PROOFS.md#a5-migration). Check B5. | [Original capability paper](https://github.com/amarmurray/robotics-economics/blob/f3a6d0f8146c773ca7906f395f5eb52ec6fac910/papers/autonomous_firm/The_Production_of_Capability.md#what-a-working-fleet-commits-the-firm-to), `migration_game`. Reference-cell and alternative-release results stay in that source. |
| P2.4 | [Vintage induction and secondary-access ceiling](PROOFS.md#a6-access), [precursor option](PROOFS.md#a7-sensor). Checks B6–B7. The sensor result is an analytical maximum over feasible machines. | [Full-stack source](FULL_STACK_FIRM.md), `check_vintages` and `check_market_entry` for the paid-work and customer-participation economies. The historical informative-silence check uses a different information structure. |
| P2.5 · discrete releases | [Source/recipient interaction](PROOFS.md#a8-release), [audit tent](PROOFS.md#a8-audit), [missing fourth cell](PROOFS.md#a8-scores). Check B8. | [Immutable routed module, inputs, program and results](https://github.com/amarmurray/robotics-economics/tree/af1cabb95772524db1b34dda3b2667a54c203b43/research/recursive_firm/inquiry/deployment_portfolio). Fixed programs and monotone availability where stated. |
| P2.5 · design and capacity | [Gaussian design](#p25-gaussian), [noise and outages](PROOFS.md#a9-gaussian), [entry with joint costs](PROOFS.md#a9-entry), [manufacturing cap](PROOFS.md#a9-cap), [adaptive outside experiment](PROOFS.md#a10-external). Checks B9–B10. | [Deployment Portfolios and Design](DEPLOYMENT_PORTFOLIOS_AND_DESIGN.md) §§1–9. Saved numerical Gaussian integration has its original tolerance. §10's repeated reorganization agenda belongs to P3. |
| P2.J1 · candidate | [Secondary market, cutoff and conditional OEM policy](P2_J1_SECONDARY_ACCESS.md); `check_j1` in [journal verifier](verify_p2_journal.py). | New scoped extension of the signed P2.4 outside-option bound. Fixed inherited stock, primary prices and focal price-taking; pending independent scoped audit. |
| P2.J2 · candidate | [IC/IR menus, exclusion region and feasible buyout](P2_J2_PRIVATE_LEGACY_COSTS.md); `check_j2` in [journal verifier](verify_p2_journal.py). | New information economy beside signed P2.3. Ample financing, known sponsor gain, private moving cost and binding final offer; pending independent scoped audit. |

The unchanged [core verifier](verify_paper2_core.py) and separate [journal verifier](verify_p2_journal.py) check named finite witnesses. The all-exposure, all-posterior, Gaussian-envelope, market-region and screening claims rest on their analytical proofs. The original [claim/gate record](GATE_A_RECORD.json) remains an unchanged author-checkpoint snapshot; its old open Gate B label predates the independent signed pass. The [Wave 5 record](P2_JOURNAL_RECORD.json) and [Lane 4 handoff](LANE2_HANDOFF.md) distinguish inherited core closure from pending extension and institutional-evidence review. P1 owns payer-specific finance and disclosed qualification competition. P3 owns successor procedures, endogenous scaling and dynamic organizational boundaries. [P1](../learning_and_capital/README.md) · [P3](../../research/recursive_firm/README.md)

