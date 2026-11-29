# Deploying to Learn, Learning to Deploy

**Canonical Paper 1 — GATE A CLOSED / GATE B REVISION READY FOR INDEPENDENT RE-REVIEW.** Gate B remains **OPEN**; Gate C remains pending. This is the Lane 1 revision of `cdbc497075b50867a93e7911fb27cded87b6275d` responding to the independent report at `e372b51026aed0dae622f09b2ab59eeb8525cda5`. Gate A closes only the restricted claims and completed source dispositions recorded in [GATE_A_RECORD.json](GATE_A_RECORD.json). The author does not certify Gate B.

[Proof appendix](PROOFS.md) · [Source and notation reconciliation](SOURCE_DISPOSITION.md) · [Response to B1–B10 and R1–R5](../../reviews/learning_and_capital_response.md) · [Exact verifier](verify_paper1_core.py) · [Lane 4 handoff](LANE1_HANDOFF.md). The shared [CANON](../../research/portfolio/CANON.md) is unchanged pending Lane 4 incorporation of the explicit deltas.

## 1. The deployment decision and the contribution being tested

A deployment can deliver accepted work to one party, create useful experience for another site, and leave a third party responsible for funding qualification. Where a saving arrives matters only through the constraints and contracts that connect those parties. Qualification can also change a rival's information before pricing. A customer-enforceable certificate and a rival-visible certificate are separate economic objects.

**P1.1** characterizes dated funding cuts and the additional requirements for implementing a target test. **P1.2** gives a strict profit reversal in a specified differentiated-product, two-price institution and shows why its sign does not carry over to arbitrary procurement. **P1.X1** decomposes coordination–grounding interaction for one order, while separating identification of the net interaction from identification of its two mechanisms. **P1.F** provides cash-time accounting with an explicit scheduling constraint and a restricted first-generation network decomposition.

These are conditional applications of established finance, agency, pricing, partial-identification and occupancy arguments. The candidate contribution is a discriminating deployment design: vary enforceability or pre-bid visibility of the same target record while holding the physical test and funding fixed, or measure the signed overlap between newly usable capacity and routine qualification. Priority for those designs is **not established**. Numerical examples are exact synthetic witnesses; none is a calibrated robotics economy.

A competent alternative retains its old policy, can learn from routine production, and can use human or fixed-machine service when feasible. Waiting, ordinary credit, direct procurement of a test, separate-firm contracts and abstention must be included when their institutions permit them. A combined-surplus ranking is not an individual firm's equilibrium choice.

## 2. Common primitives and financial foundations

### 2.1 Accepted service, physical capital and captured value

Accepted service specifies task, configuration, deadline, rights and acceptance criterion. Let $Y_m$ be original accepted service in market $m$, and $K_r$ installed usable embodiment $r$. Under a stated service mix or dispatch-value weights, with other endowments and original offers fixed,

$$\mathcal J_{mr}=\frac{Y_m^*(K+\Delta K_r e_r)-Y_m^*(K)}{\Delta K_r}.\tag{F.MPK}$$

This is accepted service per added machine over the declared horizon. Dispatch may adapt; select a tie rule or report a range. An increase in one coordinate can displace another market's work. Operating value also includes avoided scarce time, maintenance and shutdowns. Investment value compares two complete feasible programs, subtracts acquisition once and retains ordinary learning in both. Neither value is the physical marginal product itself.

For one machine stage and one support stage, output $\min(D,aK,bH^{free})$ can stop responding to machines when demand or support binds. A faster executor can exhaust demand; better exception handling can instead release support and make another machine useful. The historical [Robin study](https://roboticsproceedings.org/rss19/p023.pdf) supplies an operational learning example, not an estimate of these marginal effects.

### 2.2 Useful records and the collection decision

A source generates attempts, including failures and recovery. Let $A_i^{att}$ be attempts per period; $q_{0i}$ ordinary useful records per attempt; and $q_{1i}z_i$ the added useful yield from collection intensity $z_i\in[0,1]$. Marginal validated transfer $\tau^{learn}_{ji}$ includes compatibility and lawful use. With locally fixed captured value $\lambda_{fj}$, delay $\ell_{ji}$ and incremental collection cost per attempt $\omega_i z_i+\kappa_i z_i^2/2$, $\kappa_i>0$,

$$z_i^*=\operatorname{clip}_{[0,1]}\frac{q_{1i}\sum_j\beta^{\ell_{ji}}\lambda_{fj}\tau^{learn}_{ji}-\omega_i}{\kappa_i}.\tag{F.COL}$$

This is a concave choice under fixed marginal values, not an endogenous learning law. Use a joint expectation when usable evidence, rights and recipient opportunity covary. Include displaced production in costs and do not add a second data premium to downstream receipts. Under incident-only collection, fewer failures can reduce the stream of useful records even as accepted output rises. Endogenous successor procedures belong to Paper 3; manufacturing and diagnostic portfolios belong to Paper 2. The retained calculation and its corner conditions are proved in [A0](PROOFS.md#a0-primitives-and-scope).

### 2.3 P1.F-CASH — conservation, peak cash and attainable starts

Operating turnover, commissioning velocity and financial capital velocity have different denominators. For a single legal claimant, let $b_j(s)\ge0$ be the recoverable cash occupied at project age $s$ by one type-$j$ start. Define $m_j=\int_0^\infty b_j(s)\,ds$ in money-times-time. The principal is returned once; permanent asset cost belongs in the investment account. A customer advance is an outflow in the customer's account even if it reduces supplier occupancy. A flat simple financing rate $r$ charges $rm_j$; with elastic credit this is ordinary working-capital pricing.

For a stable pipeline with long-run start rate $i_j$, common integrable balance profile, and boundary occupancy negligible relative to elapsed time, summing project balance areas gives

$$\overline O_j=i_jm_j\le W_j,\tag{F.CONS}$$

where $W_j$ is the claimant's revolving cash base. The same identity follows for stationary starts with finite intensity and occupancy. This is **a necessary upper bound, not a sufficient admissions rule**. The flow/occupancy relation is established mathematics; see [Little (1961)](https://doi.org/10.1287/opre.9.3.383).

For indivisible starts at dates $\tau_n$, feasibility also requires

$$O_j(t)=\sum_{n:\tau_n\le t}b_j(t-\tau_n)\le W_j\quad\text{at every commitment/release date},\tag{F.PEAK}$$

with releases credited before new commitments at a common date. For arbitrary profiles, impose the inequality at every time their sum can change. Dated applicants, commissioning crews and payment rights must also be jointly feasible. An average cash-time budget does not supply intraperiod liquidity.

Let eligible profitable applicants arrive at mean rate $\nu_jF_j(v_j)$ and let $S_j^{inst}$ be an installation-rate ceiling. Then

$$i_j^{feas}\le\bar i_j:=\min\{\nu_jF_j(v_j),W_j/m_j,S_j^{inst}\}.\tag{F.BND}$$

Equality requires an actual feasible schedule attaining all relevant constraints jointly. A sufficient restriction is divisible project mass in a balanced pipeline with constant eligible supply, divisible crew capacity, and no additional dated constraints; it is also valid when a cash- and resource-feasible schedule is proved directly. Contracted liquidity smoothing can help only through its explicit dated credit balances and cost, not by assuming away (F.PEAK). If $m_j=0$, this particular average finance ceiling is infinite. A separate instantaneous obligation can still require a dated cash test; zero dollar-period occupancy alone does not waive (F.PEAK).

**Exact homogeneous lumpy theorem.** With integer dates, abundant profitable applicants, ample crews, advance $w>0$ fully occupied for integer duration $d\ge1$, and no credit, a start sequence $n_t\in\mathbb Z_{\ge0}$ must satisfy

$$w\sum_{\ell=0}^{d-1}n_{t-\ell}\le W,\qquad i^{max}=\frac{\lfloor W/w\rfloor}{d}.\tag{F.DISC}$$

Averaging proves the upper bound. Start $Q=\lfloor W/w\rfloor$ jobs every $d$ dates, or distribute $Q$ starts over the $d$ residues, to attain it. A uniform random starting phase makes this pipeline stationary. Here the finance ceiling $W/(wd)$ is attainable exactly when $W/w$ is an integer, absent other constraints. [A1 proof](PROOFS.md#a1-cash-time-conservation-and-attainability).

| Referee B8 witness | Advance $w$ | Duration $d$ | Cash-time $wd$ | Feasible stationary start rate with $W=3$ |
| --- | ---: | ---: | ---: | ---: |
| A | 1 | 2 | 2 | $3/2$: alternate 1 and 2 starts; each two-period window occupies 3 |
| B | 2 | 1 | 2 | $1$: two simultaneous starts require 4 |

At $r=1/4$ both pay $1/2$ per start for financing. Equal dollar-periods and equal financing prices nevertheless support different quantities. This directly replaces the old unrestricted minimum-equality.

A stationary private service-value example remains $v_j=\beta^{d_j}\pi_j(h)/[1-\beta(1-\delta_j)]-P_j$, for constant operating margin, geometric retirement after commissioning, and acquisition charged once. Derivatives of the minimum formula apply **only in a locally attainable differentiable regime**: profitability gives $\nu_jF'_j(v_j)\partial_hv_j$, cash gives $-i_j\partial_h\log m_j$ at fixed $W_j$, and crews give $\partial_hS_j^{inst}$. At ties use directional comparisons; for indivisible programs use actual feasible differences. Earlier supplier collection can constrain a customer, so a supplier-level acceleration is not automatically a chain-wide increase in starts.

### 2.4 P1.F-NET — three networks and their identification grade

$A^Y$ records complete production requirements, $A^L$ qualified rights-permitted learning links, and $A^F$ enforceable funding links. They do not form one interchangeable adjacency matrix. Under a fixed differentiable regime of **actual attainable admissions**, let $\mathsf U$ be starts induced by orders, $\mathsf C$ starts per method unit, $\mathsf F$ starts per financing dollar, $\Lambda$ methods generated by active capital, $\mathsf P$ new retained cash per active capital, and $\mathsf R$ new retained cash per method on the incumbent base. Let positive diagonal loss matrices be $D_K,D_h,D_w$.

Suppress descendants while attributing one source's first generation. The accounting kernel is

$$\mathsf G=[\mathsf U+\mathsf C D_h^{-1}\Lambda+\mathsf F D_w^{-1}\mathsf P+\mathsf F D_w^{-1}\mathsf R D_h^{-1}\Lambda]D_K^{-1}.\tag{F.NET}$$

It is a fixed-primitive path sum, proved in [A2](PROOFS.md#a2-first-generation-path-accounting), not a network-identification or global-equilibrium theorem. Recovered principal is already in occupancy and is excluded from $\mathsf P,\mathsf R$. With one-period stock lives, $\mathsf U=\mathsf R=0$, one type reduces to $\mathsf C\Lambda+\mathsf F\mathsf P$. Values $(1,0)$ and $(0,1)$ for those two paths produce the same one additional start at the same lag. Starts and their dates alone do not identify either path. Production obligations, qualified source-target changes and payer-specific cash/credit must be observed separately. Lumpy regimes without a derivative require finite schedule comparisons instead of this linearization.

The historical multigeneration, saturation, capital-adjustment and value-chain examples retain their source status in [SOURCE_DISPOSITION](SOURCE_DISPOSITION.md#source-disposition). They are not newly certified claims of this core. Endogenous procedure/organization extensions remain routed to Paper 3.

## 3. P1.1 — Where the saving lands

### 3.1 Funding cuts and the limits of the ranking

For a fixed complete target bundle at commitment date 0, $B_{a,0}$ is free spendable cash of payer $a$ and $k_a$ its prerequisite bill. A receivable becomes cash only through actual collection or a specified admissible advance. Let $\tau_{ab}^{pay}$ be the capacity of a dated, enforceable transfer from $a$ to $b$. In the single-date benchmark with divisible costless transfers, no double pledge, and no other timing or collateral constraints, funding is feasible iff

$$k(U)\le B_0(U)+\tau^{pay}(\operatorname{in}U)\quad\text{for every payer subset }U.\tag{P11.FC}$$

The physical bundle remains indivisible. Only cash transfers are divisible. [A3](PROOFS.md#a3-funding-cuts-directed-learning-and-contracts) proves the standard min-cut reduction. With nonnegative directed cost reductions $k_a(e,j)=k_a(0)-\ell_a(j)e$ on $0\le e\le\bar e$ with nonnegative costs, define $D_U=k(U)-B_0(U)-\tau^{pay}(\operatorname{in}U)$ and $L_U(j)=\sum_{a\in U}\ell_a(j)$. A deficient cut with zero loading is fatal within that technology; otherwise

$$e_j^*=\max\{0,\max_{U:L_U(j)>0}D_U/L_U(j)\},\quad e_j^*\le\bar e.\tag{P11.LEARN}$$

This proves a funding threshold, not implementation. The local linear domain, pooling and sufficient target value are essential. The original equal-saving case $B_0=(5,1)$, $k=(2,2)$, no transfer, gives thresholds: supplier-only loading $(1,0)$ cannot repair the operator cut; operator-only $(0,1)$ needs 1; broad $(1/2,1/2)$ needs 2. At experience 1, only operator-side learning funds the bundle. With a permitted transfer of 1, all three one-unit-saving cases fund it and have equal combined terminal cash 13 for future captured receipts 10.

In the verifiable-action benchmark, after establishing participation and implementation, current combined return $\pi_j^0$ and incremental follow-on net return $g_j$ yield $\pi_j^0+\chi_j^{fund}\max(0,g_j)$. If $H$ earns more now and only $L$ funds implementation, $L$ wins iff $g_L>\pi_H^0-\pi_L^0$. When implementation has not been established, replace $\chi^{fund}$ by an indicator for an available **funded, incentive-compatible, individually rational** contract; otherwise do not use that ranking. The claim does not solve bargaining or private equilibrium selection.

**B1 ordinary-invoice counterexample.** With cash $H=(5,1)$, $L=(2,2)$, bills $(2,2)$ and captured service receipts $(5,5)$, zero transfer makes $H$ wait at 6 and $L$ invest for 10. Add to the operator under both sources the same certain, unencumbered invoice 1, due after commitment and payable even under human fallback. Without assignment it only adds 1 to both totals. A competitive zero-interest factor pays 1 before commitment and collects that invoice exactly once at maturity. Then $H$ finishes at $(8,5)$, versus $(5,6)$ for $L$ keeping its invoice. Net of the common ordinary receipt, totals are **12 versus 10**. Both $H$ participants clear no-project balances $(5,2)$, but the operator prefers its 6 under $L$ to 5 under $H$. An agreement is still needed to choose the combined-surplus winner. Factoring an action-invariant invoice supplies liquidity and **zero validation incentive**.

### 3.2 A dated implementable menu

The operator chooses validation or human fallback after the commitment funding is available. Both can fill the same shipment. Let $k_O$ be avoidable validation expenditure and $v_O$ the operator's incremental private value; the supplier has prerequisite $k_S$ and value $v_S$. Risk neutrality, fixed gains, no hidden diligence inside the specified complete run and the stated transfer menu are maintained here.

At date 0 an ordinary invoice of face $A_O$ may be assigned once for advance $f_O$; unrestricted supplier advance $a$ can be kept under either action. A supplier may instead procure $\ell$ of the **specified complete run** through lab escrow released directly when that run is performed, conditional on operator copayment $k_O-\ell$. It cannot be diverted. A bonus $z(Z)\ge0$ is paid after an admissible record $Z$ at date 1. Denote $\bar z_x=E[z(Z)\mid x]$ and $\Delta_z=\bar z_{run}-\bar z_{fallback}$.

The following tests are joint requirements, not interchangeable remedies:

$$B_{O,0}+f_O+a\ge k_O-\ell,\qquad B_{S,0}\ge k_S+a+\ell,\tag{P11.CASH}$$

$$v_O+\Delta_z>k_O-\ell,\tag{P11.IC}$$

$$a+v_O+\bar z_{run}-(k_O-\ell)-(A_O-f_O)\ge0,\qquad
v_S-k_S-a-\ell-\bar z_{run}\ge0.\tag{P11.IR}$$

The IR comparison is with keeping the ordinary invoice and declining the project; invoice cost $A_O-f_O$ appears once. Take $A_O=f_O=0$ without factoring. Supplier factoring, other obligations and fees require their own accounts. Beyond these expected-payoff tests, every path must meet the dated cash prefix, including bonus settlement: cumulative own/contract receipts and committed borrowing, less prerequisite payments, advances, escrow, bonuses and debt service, must be nonnegative. A promise funded only by a possible future success is not a funded bonus in every branch. In the implementing perfect-run-certificate witness, supplier retained cash covers the bonus without relying on an early service receipt. If bonuses must be prefunded, their required escrow also enters the date-0 cash test.

| Contract, with $B_0=(5,1)$, supplier-saving bills $(1,2)$, $(v_S,v_O)=(4,3/2)$ | Result and exact boundary |
| --- | --- |
| Unrestricted advance 1, bonus only on identical delivery records | Cash is sufficient; IC margin $3/2-2=-1/2$. Increasing the advance does not change that difference. |
| Hold the needed 1 until a later pass | Operator has 1 when 2 is due. An eventual bonus does not repair commitment cash. |
| Direct lab escrow $\ell=1$, operator copays 1 | IC gain $1/2$ and supplier gain 2. Enforceable procurement of the complete versioned run suffices; a generic-hours receipt does not. |
| Advance 1 plus bonus $3/4$ for a perfect run certificate | IC margin $1/4$, supplier gain $5/4$. A perfect deterministic pass certificate has the same effect in this special technology. |
| Informative but noisy pass record, $\Pr(+\mid run)=3/4$, $\Pr(+\mid fallback)=5/8$ | Nonnegative bonuses require $z_+-z_->4$, hence expected run bonus $>3$, exceeding supplier participation cap 2. Informativeness alone is insufficient. |

A run attestation, a successful pass and shipment are distinct records. Their laws need not coincide. Equality of the **joint law of every admissible settlement record** implies $\Delta_z=0$ for all contracts on those records; identical shipments alone do not. The weak-signal impossibility is only for the stated nonnegative bonus menu without bonds, fines, additional credit, direct procurement or changed ownership/control. Control is assigned exogenously; this is not a Hart–Moore ownership theorem.

### 3.3 Renewal and the empirical decision rule

The no-incentive result is one-round, or requires that every history usable for renewal also has the same law under both actions. Under repeated interaction, a reliable privately observed execution signal can support continuation rewards even when the court sees identical invoices. In B3, honest gains are $1/2$ for the operator and 2 for the supplier each round. Diversion gives the operator 1 now. Renew after a run and terminate forever after diversion; with discount $\delta\in[0,1)$ the forgone continuation rent is $\delta(1/2)/(1-\delta)$. Honesty is strict iff $\delta>1/2$; at $\delta=2/3$ the lost continuation is 1, above the one-round temptation $1/2$. The specified no-advance punishment is credible in this restricted game; no renegotiation-proofness is claimed. [A3](PROOFS.md#a3-funding-cuts-directed-learning-and-contracts).

For a target, first establish dated funding and pledge priority; then distinguish execution, passing and shipment; next test incentive and participation feasibility under **all institutionally available remedies**; finally record private renewal signals. A proposed certificate-access experiment crosses equal-saving destination with admissible target-record access, holding test technology and funding fixed. Count actual runs on **all assigned offers**, including refusals, independently of shipments. A sufficient affordable bonus predicts removal of the destination gap in this restriction. Merely observing more shipments cannot distinguish funding, incentives and commercial disclosure.

## 4. P1.2 — Who sees qualification

### 4.1 The actual pricing institution and its timing

The strict reversal is **differentiated-product price posting with simultaneous quotes**, not a winner-take-all procurement auction. Firms quote $p_i\in\{2,4\}$ and both may sell. Their quantities are $q_i=7-2p_i+p_j$; each receives its own quoted price times its own quantity. Unit costs are $(0,1)$; capacities are $(4,8)$ after firm-1 failure and $(8,8)$ after success. A quote is admissible only if the firm can fill its demand against either rival quote. No rationing, winner, ranking or award tie rule is used: equal quotes still allocate each firm's own demand. Firm 1 must quote 4 on failure and can use either quote after success.

| Firm 1 quote | Rival quote 4 | Rival quote 2 |
| --- | ---: | ---: |
| 4 | $(12,9)$ | $(4,7)$ |
| 2, success only | $(14,3)$ | $(10,5)$ |

Procedure choice and qualification precede irrevocable simultaneous financial quotes. With public outcome, failure has unique quotes $(4,4)$; success has unique quotes $(2,2)$. Firm 1 gets 12 versus 10, while success against the old rival quote would give 14. Thus equal-cost attempts satisfy

$$\Delta\Pi_1=-2\Delta p^{qual}.\tag{P12.PUBLIC}$$

This is an existence result under this allocation and payment rule. Abstention, procedure costs and any value of remaining unqualified must be included before ranking a full research policy.

**Tender timing boundary.** When technical and financial bids are submitted simultaneously, and the buyer evaluates the technical evidence only afterward, that evaluation cannot inform the initial financial bid. Applying this mechanism requires an informative certificate or binding procedure disclosure available to the rival **before** its irrevocable quote, or a separately specified later repricing round. Confidential buyer verification may affect eligibility or settlement without changing rival pre-bid beliefs. Do not infer a price effect merely from a later technical evaluation.

### 4.2 Private information, announced procedures and posterior switches

Firm 1 observes its own state before quoting. At rival posterior success probability $\mu$, the rival's advantage of quote 4 over 2 is

$$(9-6\mu)-(7-2\mu)=2-4\mu.\tag{P12.SWITCH}$$

Thus it quotes 4 for $\mu<1/2$, 2 for $\mu>1/2$, and can mix at equality. If procedure and outcome are both hidden with no other signal, a unilateral procedure deviation leaves the rival belief fixed; success adds 2 against quote 4 and 6 against quote 2. Higher success at equal cost helps against that fixed information strategy.

If only a binding procedure probability $p$ is announced, expected profit is $12+2p$ for $p<1/2$ and $4+6p$ for $p>1/2$. The change $p=1/4\to3/4$ gives $25/2\to17/2$. At $p=1/2$ rival mixing gives every firm-1 return in $[7,13]$. No voluntary disclosure equilibrium or inference from silence is derived.

If a public report of symmetric accuracy $q\in(1/2,1]$ also arrives before quotes, Bayes' rule gives

$$\mu_+=\frac{pq}{pq+(1-p)(1-q)},\qquad
\mu_-=\frac{p(1-q)}{p(1-q)+(1-p)q}.\tag{P12.BAYES}$$

For interior $0<p<1$, the rival quotes 2 after a positive report iff $p>1-q$ and after a negative report iff $p>q$. Thresholds permit mixing. Below the switching interval it always quotes 4; above it always quotes 2. In $1-q<p<q$, success and failure profits are $14-4q$ and $4+8q$, hence

$$\frac{d\Pi_1}{dp}=10-12q.\tag{P12.NOISE}$$

The same increase $2/5\to3/5$ raises payoff by $1/5$ at $q=3/4$, lowers it by $1/5$ at $q=11/12$, and leaves it unchanged at $q=5/6$. Even an informative public report has no institution-free sign. [A4 proof and exact checks](PROOFS.md#a4-pricing-procurement-and-information).

### 4.3 Procurement and quantity boundaries

A distinct sealed procurement buys one indivisible six-kit lot; firm 1's capacity is again $4\to8$, total lot costs are $(1,3)$, reserve 4, bids $\{0,1,2,3,4\}$, only complete-lot-capable firms are eligible, and ties favor the rival. Failure excludes firm 1. After success, first-price bids $(3,4)$ form a Nash equilibrium and pay firm 1 profit 2. In second-price procurement, truthful bids $(1,3)$ pay 3 and profit 2; reserve 4 caps payment when only one eligible supplier exists. These are explicitly different allocation/payment institutions, not a causal experiment changing visibility alone.

For multi-unit Vickrey procurement of eight units, with costs 1 per unit for firm 1, 3 for the rival (capacity at least 8), and standing outside supply at 4, the externality payment is $24-3(8-k)=3k$. Profit $2k$ rises from 8 to 16 when firm-1 capacity rises from 4 to 8.

Under continuous quantity competition with the pricing example's inverse demand $p_i=7-(2q_i+q_j)/3$ and costs $(0,1)$, unique quantities change from $(4,7/2)$ to $(22/5,17/5)$; firm-1 profit rises from $38/3$ to $968/75$, an increase of $6/25$. Retaining an old quantity establishes a nonnegative change only if the rival's response weakly improves its payoff at that old quantity. These examples defeat a universal public-qualification or quantity sign claim. A field comparison must hold its actual institution fixed and record both offers, losing bids, eligibility, abstention, report errors and pre-bid disclosure timestamps.

## 5. P1.X1 — Coordination, grounding and what a trial identifies

### 5.1 The single-order identity

Consider two dates, one original target order, fixed contribution $v\ge0$, stable demand, no competing orders, no residual terminal value, no cross-program interference, and additive early receipts/costs. Let $H$ indicate authorization, $L$ baseline timely qualification, $T$ incremental qualification from grounding $G$, and $S$ routine qualification produced by coordination $C$. Binary usable capacity satisfies $W_0\le W_1$. These are **potential gates on a common original-order law**; realized gates needed for the assigned dispatch are observable lawfully, but unassigned potential gates are not assumed observed. Qualification composes by OR, with no joint-only learning. Routine learning in the $C$ comparator continues to evolve.

For $c,g\in\{0,1\}$, early net coordination contribution $a_C$ and grounding cost $k_G$,

$$J(c,g)=a_Cc-k_Gg+vE[H W_c(L\lor cS\lor gT)].\tag{X.PROGRAM}$$

Here $W_c$ is a binary capacity gate, distinct from financial cash base $W_j$ in Section 2. Define $R=H(1-L)T$. The net interaction is

$$\mathcal I=J_{CG}-J_C-J_G+J_P=D_+-D_-,\tag{X.ID}$$

$$D_+=vE[R(W_1-W_0)(1-S)],\qquad D_-=vE[RW_0S].\tag{X.CHANNELS}$$

$D_+$ counts newly serviceable grounding-relevant orders where routine qualification still fails; $D_-$ counts grounding made redundant on previously usable capacity. Both are nonnegative within this model. Pure capacity release ($S=0$) weakly complements grounding; unchanged capacity ($W_1=W_0$) with routine learning weakly substitutes. These signs do not extend to shared dispatch or jointly learned qualification. [A5 proof](PROOFS.md#a5-signed-interaction-identification-and-sharp-bounds).

### 5.2 Substitution threshold and sharp conditional bounds

For $\rho=\Pr(R=1)>0$ define $a=\Pr(W_0=1\mid R)$, $b=\Pr(W_1=1\mid R)$, $s=\Pr(S=1\mid R)$ and $j=\Pr(W_1S=1\mid R)$, with $0\le a\le b$. Then

$$\mathcal I=v\rho(b-a-j).\tag{X.THRESH}$$

For $v\rho>0$, substitution occurs exactly at $j>b-a$ and the zero boundary is $j=b-a$. If $v\rho=0$, the interaction is zero. Given **these audited conditional marginals**, the sharp bounds are

$$j\in[\max(0,b+s-1),\min(b,s)],\quad
\mathcal I\in v\rho[b-a-\min(b,s),\ b-a-\max(0,b+s-1)].\tag{X.BOUNDS}$$

The endpoints are attainable in a divisible probability law by constructing the binary $(W_1,S)$ table and selecting a nested $W_0$ subset of mass $a$. Separate trial-arm averages do not automatically identify the conditioning event $R$ or these marginals.

**B6 matched-marginal witness.** On eight equiprobable orders, $R=v=1$, $W_0=\{1,2,3,4\}$, $W_1=\{1,2,3,4,5,6\}$. Setting $S=\{1,7,8\}$ or $S=\{1,2,3\}$ gives the same $(a,b,s)=(1/2,3/4,3/8)$ but $j=1/8$ or $3/8$, hence $\mathcal I=1/8$ or $-1/8$. Assuming conditional independence gives $-1/32$; those marginals do not justify it.

### 5.3 Four identical arm averages: cancellation versus no mechanisms

**B6 cancellation counterexample.** On four equiprobable original orders let $R=v=1$, early costs zero, $W_0=\{1,2\}$ and $W_1=\{1,2,3\}$.

| Potential routine event | $(J_P,J_G,J_C,J_{CG})$ | $D_+$ | $D_-$ | $\mathcal I$ |
| --- | --- | ---: | ---: | ---: |
| $S=\{1\}$ | $(0,1/2,1/4,3/4)$ | $1/4$ | $1/4$ | 0 |
| $S=\{3\}$ | $(0,1/2,1/4,3/4)$ | 0 | 0 | 0 |

Thus even perfectly measured four-arm means identify the **net** interaction, not its cancellation mechanism. The single-order identity is unchanged.

A sharper decomposition is available with additional paired information. Let $h_0=\Pr(W_0S=1\mid R)$. Given audited $(\rho,a,b,j)$,

$$h_0\in[\max(0,a+j-b),\min(a,j)],\quad
D_-=v\rho h_0,\quad D_+=v\rho(b-a-j+h_0).\tag{X.MECH}$$

These bounds are sharp by allocating the $W_0$ subset within $W_1\cap S$ and $W_1\setminus S$. In the witness they give $D_+=D_-\in[0,1/4]$, including both worlds. They are conditional structural bounds, not quantities recovered from the four averages alone.

**One sufficient panel restriction.** Use paired exact replicas or genuinely resettable episodes of the same original order, with stable potential gates, common exogenous realized shocks, identical lawful baseline versions, no carryover or cross-replica checkpoint pooling, and independent valid audits of $(H,L,T,S,W_0,W_1)$ under the relevant programs. These strong conditions identify the paired products in (X.CHANNELS). An ordinary longitudinal panel, matching observables, or re-running a changed robot later does not establish them.

**An alternative experimental restriction.** Add a randomized routine-only program $C_R$ and $C_RG$ that reproduces the full $C$ joint routine event $S$ with $(R,W_0)$ while preserving capacity $W_0$, all other gates and additive costs, with the same incremental grounding cost $k_G$ in $C_RG-C_R$ and $G-P$. Then

$$(J_{C_RG}-J_{C_R})-(J_G-J_P)=-D_-,\qquad D_+=\mathcal I+D_-.\tag{X.EXTRA}$$

This requires a justified separable routine intervention. Freezing the learner or changing the exposure distribution can invalidate the restriction. Neither panel nor extra experimental data is claimed to exist.

### 5.4 Assignment, interference and the complete-program boundary

Randomize $P,G,C,CG$ independently across **entire interference catchments containing the shared crew, capacity pool and learner/checkpoint**. Predeclare original eligible offers and the follow-up horizon; match baseline versions and rights, retain all refusals, no-service outcomes and failures, and account for program costs and accepted receipts at consistent dates. With positive assignment probabilities, consistency, no cross-catchment interference and complete follow-up, the four means identify intention-to-treat fixed-program returns and their net cross-difference. Assigned programs can evolve through their own routine learning. They do not identify the optimum over untried policies, nor all cross-arm potential gates.

Two referee extensions preserve old options but violate the single-order structure:

| B7 extension | $(J_P,J_G,J_C,J_{CG})$ | Interaction | Broken premise |
| --- | --- | ---: | --- |
| One shared crew slot; G qualifies order A worth 1; C opens a route to already-qualified B worth 2 | $(0,1,2,2)$ | $-1$ | Competing orders: CG optimally displaces A, despite pure capacity expansion and no new routine learning |
| Fixed capacity; G reveals fair bit $u$ and C's routine learner reveals independent fair bit $v$; qualification requires knowing $u\oplus v$ with certainty | $(0,0,0,1)$ | $+1$ | Joint-only learning violates OR composition |

If all arms share the pooled XOR checkpoint before dispatch, all can qualify and the observed interaction becomes zero, although isolated programs have interaction 1. Whole-program assignment must contain the shared resource and information structure; a site label alone is insufficient.

## 6. Evidence grades and preserved archive boundaries

### 6.1 Automotive replay: exact synthetic accounting

The saved prepared-input fixed-cell/human pair meets the same twelve job IDs and due dates and clears due bills. Human cash is $500+72=572$; fixed-cell cash is $500+272+136=908$; difference **336 synthetic dollars**. Station work falls from 360 to 60 person-seconds; preparation rises from 0 to 360, so total modeled work rises by 60. The station staff bill remains 500. Conditional on unchanged service and other bills, parity permits at most $572-(272+136)=164$ for that bill.

Eight of fourteen pairs qualify for bounds; all six failed comparisons retain null bounds. This is not a staffing plan or a measured customer loss. With omitted human/fixed costs $(100,100)$ the difference remains 336; with $(500,100)$ it becomes $-64$. The recorded window allows both completions. Provider resource costs/profit, actual qualification expense, required advance, incentive payment, avoidable payroll, useful transfer, reuse permission and lifecycle value remain **null**, not zero. [Saved accounts](../../model/results/workcell_comparison.json) · [Matching rules](../../model/WORKCELL_COMPARISON.md) · [Perimeter](../../research/workcell_cash_decision.md). [A6 arithmetic](PROOFS.md#a6-evidence-and-frozen-game-arithmetic).

### 6.2 FUNDED_EMBODIED: two selected archival nulls

The frozen funded game assumes nonnegative receipts, bounded outlays, additive terminal wealth and a **cash-independent continuation selector**. Initial cash $B=120>4\cdot23=92$ ticks funds all histories and unilateral deviations under that convention. Both pure-equilibrium selectors—highest and lowest total payoff, then highest firm-0 payoff, then stable action order—are reported. Neither is the complete equilibrium correspondence.

For the four-date cap-2 calibration, each selector has **413,584 gains, 239,456 ties and 0 losses out of 653,040 retained adjacent-probability action comparisons**, including off-path states. Each comparison fixes the rival's simultaneous action and every other own action field while allowing subsequent equilibrium responses. These are menu comparisons, not empirical frequencies. The separate cap-0/1/2 selected roots all have wealth $(321/2,159)$ and zero successor attempts. The $B=16$ binding-cash record is a budget stop, not an equilibrium or economic nonexistence result.

For fixed actions/cost and a continuation convention,

$$\Delta V=\Delta p(V_S-V_F).\tag{ARCH.PROB}$$

In the separate reservation/suffix off-path witness, $(V_F,V_S)=(45,42)$ and $p:1/2\to3/4$ lose $3/4$; holding failure-branch rival quantities fixed gives $V_S=50$ and gain $5/4$. Abstention dominates the exhibited expensive attempts; selected initial outcomes do not reverse. This counterexample blocks extrapolation of the funded null to universal quantity, binding-cash or hidden-validation claims. [Funded restriction](../integrated_firm/FUNDED_EMBODIED.md) · [Archive ledger](../integrated_firm/CLAIM_LEDGER.md). **No frozen solver, oracle or legacy checker was run.**

### 6.3 Operational sources and Gate C

Robin, National Grid Sandy Pond and Symbotic document different operational or contractual features; they are not a joined causal panel. The [Symbotic–Walmart packet](../../research/portfolio/empirical_target_symbotic.json) separates acceptance, payment, rights and information. Its company balance date predates the cited agreement and does not identify target cash. Project-level funding, certificate access and error rates, actual runs, pre-bid rival beliefs, causal transfer and paired potential gates remain unidentified. Evidence collection can prepare Gate C, which remains pending the independent Gate B decision and a sufficient case mapping.

## 7. Contribution, priority and the next independent test

| Claim | Established foundation | Warranted grade and discriminating observation |
| --- | --- | --- |
| P1.1 | Standard min-cut reduction; Holmström–Tirole (1997, 1998) on incentives, pledgeable returns and liquidity; Hart–Moore (1990) on ownership/control; Levin (2003) on relational enforcement | Restricted finance/agency application. Candidate test: target-certificate access at fixed test/funding plus payer destination. Ordinary factoring, complete-run procurement and renewal must be documented. No new theory of ownership or financing. |
| P1.2 | Differentiated pricing; Cabral–Riordan (1994) on learning and competition; Colucci–Doni–Valori (2015) and Haruvy–Katok (2013) on procurement information | Synthetic existence example and proposed conditional disclosure design. Observe allocation/payment/tie rules, reports and both initial bids. No first disclosure-result or universal adverse-qualification claim. |
| P1.X1 | Cross-differences/complementarity and classical partial identification, including Manski (1990) and binary joint-table bounds | Restricted signed-overlap estimand. Four arms identify net interaction only; paired lawful gate evidence or justified extra intervention separates mechanisms. No new identification method or established priority. |
| P1.F-CASH / P1.F-NET | Little's occupancy relation, ordinary working-capital pricing and linear path accounting | Conservation upper bound plus explicit attainability; measurement architecture. Observe actual peak balances and schedules and separate production/learning/funding records. No general network-identification or equilibrium-growth theorem. |

Literature links and inspected-source boundaries are in [A7](PROOFS.md#a7-prior-art-and-reading-boundaries). The shared positioning table belongs to Lane 4; this claim-level grading does not establish a competing canon. Historical PDF and NumPy replication remain preserved source artifacts, **not** current revision reproductions. The only new runnable verification is `python papers/learning_and_capital/verify_paper1_core.py`: exact rational checks of the repaired identities and named referee witnesses, under 200 lines, with analytical proofs carrying the general claims.

Gate A closure consists of these explicit assumptions/proofs, local notation translations, one owner per claim, complete source dispositions and claim-to-verifier coverage. The independent reviewer must decide whether all B1–B10 objections have been resolved by proof or properly retained as boundaries. This revision leaves **Gate B open** and does not advance Gate C.
