# Deploying to Learn, Learning to Deploy

**Canonical Paper 1 · v1.0 working-paper manuscript.** The restricted core **P1.1, P1.2, P1.X1 and P1.F is Gate B CLOSED**, signed at `de09eecaee3b1a6ab87d1fbe6863e41c7b1b3b4b` for the revision at `7c05af1`. **P1.J1–P1.J2 are candidate extensions pending independent scoped Gate B; the bounded institutional integration remains pending scoped Gate C.** The edition label is packaging, not a scientific verdict. This Wave 5 branch starts at `8b951d979a64deffdf945b28a1d6cad57c2c1059`.

[Proof appendix](PROOFS.md) · [Signed independent report](../../reviews/learning_and_capital_referee.md) · [Core verifier](verify_paper1_core.py) · [Journal-extension verifier](verify_p1_journal.py) · [Lane 1 handoff](LANE1_HANDOFF.md). The [source reconciliation](SOURCE_DISPOSITION.md), [Gate A record](GATE_A_RECORD.json) and [author response](../../reviews/learning_and_capital_response.md) preserve the earlier revision's provenance; their author-stage banners predate the independent pass. Shared [CANON](../../research/portfolio/CANON.md), all referee reports and all evidence packets are unchanged.

## Abstract

Which deployment should a firm undertake first when operating receipts, transferable experience and validation obligations belong to different parties? A technically useful deployment need not finance its successor, and a verifiable qualification record need not preserve the supplier's commercial rent. We separate production, learning and funding networks and retain dated cash constraints. The signed core characterizes funding cuts, implementable target tests, qualification disclosure under a specified pricing institution, and the overlap between capacity release and routine learning. A candidate extension optimizes financing contracts under hidden validation effort and limited liability. It identifies an exact pledgeable-income wedge and shows that equal net-present-value savings can have different financing consequences depending on whether they reduce the initial bill or the hidden effort cost. A second candidate solves an asymmetric continuous first-price procurement game: disclosing qualification before prices lock removes an information rent that can change the decision to pay for qualification. Three public-record packets delimit enforceability, legal payers and the information clock. They leave 41 structural quantities unidentified and support an explicit field-identification protocol, not a calibration.

## 1. Introduction and contribution

A first deployment has at least three economically distinct consequences. It delivers accepted service, it creates experience that may make another configuration usable, and it changes the funds available to whoever must pay for that configuration. These consequences need not reach the same party or arrive on the same date. A supplier may learn how to adapt a system while the customer still has to fund commissioning. A customer may accept service delivered through competent human fallback without observing whether the operator performed the intended validation. A successful qualification may open a procurement opportunity while changing how a rival prices it. Deployment order therefore depends on more than the engineering gain or the project's total surplus.

The paper studies the contractual and informational links between these consequences. Its central object is a target record with separately specified audiences: the operator that acts on it, the buyer that can enforce a payment against it, the financier that can pledge the associated receipt, and the rival that may see it before bidding. These audiences cannot be inferred from one another. Nor does a contract liability establish usable cash, a shipment establish validation, or a data license establish technical transfer. The empirical section maps these distinctions onto the Symbotic–Walmart agreement, GreenBox/Exol's contracting structure and a West Bengal surgical-robot tender. Each is a separate institutional observation with its own missing project quantities.

The first contribution is a precise account of financing incidence. The signed P1.1 core gives dated funding and implementation conditions while allowing ordinary invoice assignment, direct procurement of a complete test and relational incentives where available. Candidate **P1.J1** replaces a stipulated transfer with an optimized limited-liability financing menu. Ordinary collateral can fund the initial bill while leaving the operator's project incentive intact. Borrowing beyond that collateral requires an enforceable target-contingent claim and enough retained reward to induce hidden effort. The resulting wedge distinguishes positive private NPV from pledgeable income. Its deployment-specific implication is an equal-saving comparison: reducing the upfront bill and reducing hidden effort cost raise private NPV equally, but the latter can release additional pledgeable income. One project then finances while the equally valuable comparator does not. This is an application and extension of the Holmström–Tirole agency mechanism; neither a new general financing theorem nor literature priority is asserted.

The second contribution concerns the commercial audience for the record. The signed P1.2 core proves a reversal in differentiated two-price competition and preserves its procurement and quantity counterexamples. Candidate **P1.J2** adds a fully specified first-price sealed procurement game with continuous bids, asymmetric costs and uncertain eligibility. It derives both bid distributions, including a reserve-price atom, and compares the same allocation and payment rules under concealed versus pre-bid public qualification. Early disclosure lowers the qualified supplier's rent in the constructed equilibrium and can reverse the net return to undertaking a costly qualification attempt. Gross profit on success remains nonnegative. Simultaneous technical and financial submission prevents a later official technical finding from entering the initial price information set; it does not conceal an already public procedure or fix beliefs across publicly announced technologies.

The third contribution is a measurement architecture that keeps those two channels testable. P1.X1 separates the complementarity from newly usable capacity from the substitution caused by routine learning. Four randomized program means identify their net effect under the stated assignment conditions, but can leave both component mechanisms unidentified. P1.F distinguishes average cash occupancy from the peak cash needed by indivisible installations and separates production, qualified-learning and funding paths. These restrictions prevent apparent scale, data or financing advantages from entering the model through an unobserved overlap or an unattainable schedule.

The institutional evidence constrains the admissible model rather than supplying its parameters. Public acceptance and payment clauses do not prove a binding incentive or liquidity problem. JV commitments do not supply dated site cash. A tender timetable can exclude an official information channel without identifying a bidder's private beliefs. The proposed field design therefore joins legal claims, actual cash and information timestamps to the same original offers, preserves refusals and failed qualifications, and varies enforceability separately from pre-price disclosure when a lawful design permits it. Exact numerical examples are synthetic. The automotive $336 replay remains a matched accounting illustration; the funded-game archive retains its original selected-comparison scope.

| Architecture | Claim and role | Audit status |
| --- | --- | --- |
| §§2–3; proofs A0–A3 | P1.F and P1.1: attainable cash, distinct networks and implementable validation | Signed restricted core; retained unchanged |
| §§4–5; proofs A4–A5 | P1.2 and P1.X1: information-sensitive pricing and signed overlap | Signed restricted core; retained unchanged |
| §5A; proofs A8–A9 | P1.J1–P1.J2: optimal financing and continuous sealed procurement | Candidate extensions; independent scoped Gate B pending |
| §6; appendix A10 | Three institutional mappings, 41 explicit structural nulls and field protocol | Bounded Gate C integration; independent scoped review pending |

A competent alternative retains its old policy, can learn from routine production, and can use human or fixed-machine service when feasible. Waiting, ordinary credit, direct test procurement, separate-firm contracts and abstention enter wherever the institution permits them. A combined-surplus ranking is not an individual firm's equilibrium choice. The general proofs establish conditional claims; a rational verifier checks declared identities and witnesses. Neither replaces the independent audit or the missing field observations.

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

## 5A. P1.J — Endogenous contracts and sealed procurement

**Candidate extension; independent scoped Gate B pending.** P1.J1 endogenizes the financing contract. P1.J2 endogenizes rival bids under a fixed procurement rule. They extend the institutional analysis without replacing the signed core. The two models deliberately distinguish a lender-enforceable target record from a rival-visible eligibility record; linking their cash flows requires the joint timing and rights described below.

### 5A.1 P1.J1 — Optimal financing and the incidence of a saving

**Economy and admissible contracts.** An operator has date-0 free cash $W<I$ and a certain ordinary invoice $C\ge0$ collectible at date 2, including under competent fallback or no new project. The invoice is assignable once. A new target project needs an observable, nondivertible cash bill $I$ at date 0. After setup the operator privately chooses validation effort $e\in\{0,1\}$. Effort 1 has private cost $c$ and nonpledgeable return $v$, with net burden $\delta_J=c-v>0$; effort 0 has neither. **All actual cash prerequisites are in $I$; $c$ is monetary-equivalent effort/opportunity cost, not an omitted cash bill.** This is distinct from the signed P1.1 avoidable-expenditure model.

A target outcome $Z\in\{0,1\}$ has probabilities $1\ge p_1>p_0\ge0$ under the two efforts and produces a financial receipt $RZ$, $R>0$. This incremental receipt is distinct from $C$. Validation effort is unverifiable; an admissible target-test record makes $Z$ and the associated claim enforceable. No other record reveals effort. Write $\Delta p=p_1-p_0$ and assume $\Delta pR>\delta_J$, so an operator retaining the whole target receipt strictly prefers validation. Risk-neutral competitive financiers have liquid date-0 capital at zero opportunity interest. They can offer any contract on the binary record consistent with the modeled assets and limited liability. There are no private borrower types, additional guarantees, monitoring, renewed relationships or enforceable procurement of the hidden effort. Those are alternative institutions, not failures of this theorem. A customer can finance on the same terms only by acquiring the specified claims; its willingness to pay is not a second repayment source.

The operator owns $C$ and $RZ$ before contracting. Its no-project outside option is $W+C$. Let

$$D=I-W,\quad N=p_1R-I-\delta_J,\quad N_0=p_0R-I,\quad b_{\min}=\frac{\delta_J}{\Delta p},$$
$$P_H=p_1(R-b_{\min}),\qquad M_J=W+C+P_H-I.\tag{J1.PRIMITIVES}$$

$D$ is the liquidity advance needed; $N,N_0$ are the high- and low-effort private NPVs. $P_H$ is maximum expected pledgeable **project** income under weak effort implementation; $C$ is separate collateral. For the social comparison, assume the final output's social value equals its collectible sale proceeds and there are no external effects, so social NPV equals $N$. This is a specified benchmark, not a welfare estimate from a cash receipt.

**Proposition P1.J1.** For $N>0$, competitive financing with strict high effort in every draw exists iff $M_J>0$. With $M_J=0$, all-high-effort implementation can only be weak and requires selecting high effort at its incentive tie. With $M_J<0$, neither high effort nor an interior effort mixture under one fixed contract can finance. A revealed lottery over contracts is a different mechanism and is included in the complete project-financing test below.

A zero-profit menu uses an advance $A\ge D$, ordinary-invoice assignment $d(A)$, and retained verification-contingent bonus $b(A)$:

$$d(A)=\min\{A,C\},\qquad b(A)=R-\frac{A-d(A)}{p_1},\qquad A\le C+P_H.\tag{J1.MENU}$$

Choose the minimum advance $A^*=D$ for a canonical equilibrium. When $A>D$, unused funds remain in the accounts; borrowing extra creates no surplus or pledgeability. The financier acquires the target receipt and returns $b$ on $Z=1$, retaining $R-b$; the operator also retains $C-d$. The contract obeys

$$\Delta p\,b\ge\delta_J,\quad d+p_1(R-b)-A=0,\quad
-(I-A)-d+p_1b-\delta_J=N\ge0.\tag{J1.IC-IR}$$

Use strict IC for strict validation. At date 0, $W+A\ge I$. At date 2, $d\le C$ and $0\le b\le R$; the bonus is paid or netted **after** the target receipt settles. There is no unfunded bonus branch. Required prefunding or earlier bonus settlement would create an additional cash constraint and must be modeled separately. The invoice's assignment is charged once as an opportunity cost, so it does not enter project NPV as free new revenue.

| Region, with $N>0$ | Equilibrium financing | What binds |
| --- | --- | --- |
| $D\le C$ | $A=D$, $d=D$, $b=R$: ordinary factoring, full target return retained | An action-invariant invoice bridges liquidity without reducing the original effort incentive; the financing contract need not condition on the target test |
| $C<D<C+P_H$ | $A=D$, $d=C$, $b>b_{\min}$: audited target claim with a retained success bonus | The lender needs part of project income; a target settlement record and adequate incentive rent are jointly necessary within this record class |
| $D>C+P_H$, with $N_0<0$ and $P_H\ge p_0R$ | No project-financing contract, including revealed contract lotteries | High effort maximizes pledgeability; limited liability leaves too little expected repayment despite positive private and social NPV |

The table's classification, together with its weak boundary below, uses $N>0>N_0$ and $P_H\ge p_0R$, the condition that high effort also maximizes pledgeability. Both equal-saving witness arms below satisfy it. For the unrestricted likelihood domain, let a contract lottery be committed before acceptance and revealed **after the sure setup payment but before effort**, with ex ante participation and financier break-even. Committed assets cannot be reclaimed after the draw, and no interim participation constraint applies. Lotteries over whether to build, with asset forfeiture in a cancellation branch, are outside this fixed-project economy. A fraction $\theta$ of draws induces high effort. Define

$$\theta_{IR}=\frac{-N_0}{N-N_0},\quad
P(\theta)=p_0R+\theta(P_H-p_0R),\quad
P_{LL}=\max\{P_H,P(\theta_{IR})\},\qquad N>0>N_0.\tag{J1.LOTTERY}$$

The exact weak project-financing condition in this larger class is $D\le C+P_{LL}$. Thus **$D>C+P_{LL}$ is the full no-project region**. If $P_H\ge p_0R$, the original high-effort threshold remains exact even with lotteries. If $P_H<p_0R$ and $C+P_H<D\le C+P_{LL}$, an optimal contract lottery instead induces high effort in fraction

$$\theta^*=\frac{C+p_0R-D}{p_0R-P_H}\in[\theta_{IR},1).\tag{J1.MIX-MENU}$$

The high-effort draw retains $b_{\min}$ after a pass; the low-effort draw retains zero. The financier collects $C$ and the residual project receipts, breaking even across draws; borrower surplus is $N_0+\theta^*(N-N_0)$. High effort is weak at this optimum. When $\theta^*>\theta_{IR}$, strict effort and strict participation can be implemented with a slightly smaller high-effort fraction and a larger success bonus, but the strict class generally has only a supremum at $\theta^*$. A weak optimum is not reported as strict implementation. [A8](PROOFS.md#a8-p1j1-optimal-binary-record-financing) proves the envelope and gives the exact lottery counterexample that requires this qualification.

The equality $D=C+P_H$ is the weak **all-high-effort** boundary. When $P_H<p_0R$, a lottery with a slightly smaller high-effort fraction can instead provide strict incentives in its high-effort draws and strict ex ante participation. Without admissible access to $Z$, the financier can use only action-invariant claims, so finance beyond $C$ is unavailable in this institution. Ordinary collateral can still suffice. A run certificate that cannot support the specified target-income claim is a different record.

**Exact wedge.** Define the excess incentive rent $\omega_J=p_0\delta_J/\Delta p$. Then

$$M_J=N+W+C-\omega_J,\qquad
N+W+C>\omega_J\quad\text{for strict high effort in every draw}.\tag{J1.WEDGE}$$

The high-effort financing hurdle lies strictly above positive NPV when $\omega_J>W+C$; it is also the full project hurdle in the table's pledgeability-dominance domain. If $p_0=0$, this excess rent vanishes. Informativeness means a positive likelihood gap; it does not imply that the required bonus is affordable. The proof optimizes over all binary-record limited-liability transfers, including state-contingent assignment of the ordinary invoice, partial use of own wealth and excess advances. It therefore does not obtain the financing gap by fixing an inefficient transfer. [Proof A8](PROOFS.md#a8-p1j1-optimal-binary-record-financing).

**Endogenous equal-saving incidence.** Hold $R,p_1,p_0,W,C$ fixed. Compare a saving $s$ in the setup bill $I$ with an equal saving in hidden net effort burden $\delta_J$, where $0<s<\delta_J$ and both projects remain in the stated domain. Reoptimize the contract in both arms. Each saving raises private/social NPV by $s$, but

$$\Delta M_{setup}=s,\quad \Delta M_{effort}=\frac{p_1}{\Delta p}s,\quad
\Delta M_{effort}-\Delta M_{setup}=\frac{p_0s}{\Delta p}.\tag{J1.INCIDENCE}$$

With $p_0>0$, the effort saving additionally releases incentive rent. This is a saving in hidden effort, not a claim that every operator-side invoice saving has the same multiplier.

The exact synthetic witness starts at $R=4$, $(p_1,p_0)=(3/4,1/4)$, $W=C=v=0$, $I=13/6$, $c=1$, and saves $s=1/2$:

| Saving destination | New $I$ | New $\delta_J$ | Private/social NPV $N$ | Pledgeable project income $P_H$ | Financing margin $M_J$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Setup bill | $5/3$ | $1$ | $1/3$ | $3/2$ | $-1/6$: unfunded |
| Hidden effort | $13/6$ | $1/2$ | $1/3$ | $9/4$ | $1/12$: strictly funded |

The funded arm uses $A=13/6,b=10/9$: lender expected collection is $13/6$ and IC slack is $1/18$. The setup-saving arm would need bonus $16/9$ to break even, below the required 2, with IC slack $-1/9$. Low-effort NPVs are $-2/3$ and $-7/6$, so low effort cannot rescue the unfunded comparison. This is the J1 sign-flip witness under endogenous contracting. The pledgeability formula itself is established Holmström–Tirole logic already reconstructed in the [prior-art source note](../../research/theory/contracting_and_pledgeability.md); priority for the saving-incidence application remains open.

### 5A.2 P1.J2 — Continuous first-price procurement and disclosure

**Wave 6B status: MINOR REVISION READY FOR INDEPENDENT RE-REVIEW.** The [pinned independent audit](https://github.com/amarmurray/robotics-economics/blob/b1ea19ea3857bda4532d29288dc54cc65515a9f4/reviews/learning_and_capital_referee.md#wave-5-scoped-gate-bc-audit-e3611a3) upholds the payoff comparison and requests a dominance-wording correction. The [surgical response](../../reviews/learning_and_capital_p1_response.md) records the correction, exact checks and retained scope; final Track C sign-off remains independent.

**One fixed auction, two information clocks.** A buyer procures one indivisible lot and pays the lowest eligible bidder its own bid. Its inclusive reserve is $\bar P$; ties favor supplier $F$. Complete-lot costs are common knowledge, $0\le c_F<c_R<\bar P$. Rival $R$ is always eligible; $F$ is eligible iff $Q=1$, with probability $p\in(0,1)$. $F$ knows $Q$ before bidding. Verification is truthful and rejects an ineligible offer. Both regimes use simultaneous sealed financial bids, abstention, and **no-loss bids** $x_i\in[c_i,\bar P]$. The model excludes below-cost bids, which abstention weakly dominates. This action-set restriction does not eliminate every dominated strategy; allowing below-cost losing threats would admit additional weak public equilibria. This is an explicit model restriction, not a fact established for the West Bengal tender.

For the public-success example $(c_F,c_R,\bar P)=(1,2,4)$, focal bid 1 earns zero against every admissible rival action, while bid 2 always wins, including ties, and earns 1. Both satisfy the cost floor, so the floor admits a strictly dominated focal bid. Rival bid 2 is also weakly dominated: it always earns zero, whereas bid 3 never earns less and earns 1 against focal bid 4. Nevertheless, $(2,2)$ remains a Nash equilibrium because rival bid 2 is a best reply to focal bid 2. No dominance refinement is imposed.

In regime $S$, technical and financial submissions lock together. The rival cannot observe qualification-revealing participation, another signal of $Q$, or the buyer's subsequent finding before its own price locks; its posterior is $p$. In regime $D$, a mandatory truthful qualification report reveals $Q$ before either financial price locks. Only that information timing changes. Voluntary disclosure, silence beliefs, privately known costs, buyer reserve optimization and costly rival entry are outside this model.

Define

$$m_R=\bar P-c_R,\quad g=c_R-c_F,\quad u_R=(1-p)m_R,\quad
L=c_R+u_R,\quad u_F=g+u_R.\tag{J2.RENTS}$$

**Proposition P1.J2.** In $S$, the following distributions form a Bayesian Nash equilibrium. Conditional on eligibility, $F$ has continuous bid CDF

$$F_F(x)=\frac{1-u_R/(x-c_R)}p,\qquad L\le x\le\bar P.\tag{J2.F}$$

The rival has CDF

$$F_R(x)=1-\frac{u_F}{x-c_F},\qquad L\le x<\bar P,\qquad
\Pr(x_R=\bar P)=\frac{u_F}{\bar P-c_F}.\tag{J2.R}$$

Both CDFs are zero below $L$; the rival's CDF jumps to one at the reserve, while $F$ has no reserve atom. Qualified $F$ earns $u_F$, and $R$ earns $u_R$. In $D$, public failure makes $R$ a sole supplier at $\bar P$. Public success admits $(x_F,x_R)=(c_R,c_R)$, paying $F$ rent $g$ and $R$ zero. These continuation **payoffs** are unique in the stated no-loss game; public losing-rival strategies need not be unique. Consequently,

$$u_F^S-u_F^D=(1-p)(\bar P-c_R)>0.\tag{J2.DISCLOSURE}$$

The public continuation need not put the rival at cost. At $(c_F,c_R,\bar P)=(1,2,4)$, let $F$ bid 2 and let $R$ draw uniformly on $(2,3)$, as in the independent referee's construction. A focal bid $x\in[2,3]$ earns $(x-1)(3-x)=1-(x-2)^2\le1$; lower admissible bids earn $x-1<1$, and bids above 3 or abstention earn zero. Thus 2 is the unique focal best reply, including against mixed deviations. Against focal bid 2, every admissible rival bid and abstention earns zero; a rival bid of 2 loses the tie. The uniform strategy is therefore a best reply and yields the same public payoffs $(1,0)$. Other losing-rival strategies can mix or abstain subject to focal optimality; strategy uniqueness is not claimed. The result concerns rival pricing and supplier rent, not costly rival entry. [Complete public deviation check](PROOFS.md#referee-public-mixed-equilibrium).

For every interior support bid, the best-response equalities are

$$(x-c_F)[1-F_R(x)]=u_F,\qquad
(x-c_R)[1-pF_F(x)]=u_R.\tag{J2.BR}$$

At the reserve $F$ wins the rival's atom because it wins ties; $R$ wins only on focal ineligibility. Below $L$, winning for sure produces a smaller margin; above the reserve bids are rejected; abstention pays zero. Thus the argument covers the full continuum and all mixed deviations, rather than a finite grid. [Proof A9](PROOFS.md#a9-p1j2-sealed-procurement-equilibrium).

**Qualification choice and the exact sign flip.** Before the auction, $F$ may pay an observable, already fundable qualification cost $k\ge0$ for the fixed probability $p$, or decline and remain ineligible. The choice to attempt and the procedure probability are observable; only the realized result is concealed in $S$. Its net **attempt** values are

$$V_S=p[g+(1-p)m_R]-k,\qquad V_D=pg-k.\tag{J2.ATTEMPT}$$

Disclosure reverses the strict choice to attempt exactly when

$$pg<k<p[g+(1-p)m_R].\tag{J2.FLIP}$$

The interval is nonempty when $p(1-p)m_R>0$. At either endpoint the relevant attempt decision is weak and can mix. In the strict interval equilibrium chooses attempt in $S$ and abstention in $D$; public success is then a counterfactual continuation following an off-path attempt, whose payoff still makes abstention optimal.

For $c_F=1,c_R=2,\bar P=4,p=1/2,k=3/4$, we obtain $L=3,u_F=2,u_R=1$, rival reserve atom $2/3$, and **attempt values $+1/4$ versus $-1/4$**. The realized equilibrium values are $1/4$ and **0 from abstention**. At $x=7/2$, the CDFs are $2/3$ and $1/5$; best-response profits are exactly 2 and 1. Public qualification reduces conditional gross rent from 2 to 1; it does not make success's gross profit lower than the zero from ineligibility. This distinction preserves the signed P1.2 institution-specific result.

**When simultaneous submission eliminates the channel.** With no earlier qualification signal and no repricing, a subsequent committee finding cannot change the locked initial bid. At fixed rival posterior $\mu$ and strategy, an unannounced change in true qualification probability from $p$ to $p'>p$ raises gross value by

$$(p'-p)[g+(1-\mu)m_R]>0.\tag{J2.FIXED-INFO}$$

Any change in qualification cost still matters. By contrast, if the procedure probability itself is publicly announced, the rival can respond before lock even in $S$:

$$V_S(p')-V_S(p)=(p'-p)\{g+[1-p-p']m_R\}\quad\text{at equal }k.\tag{J2.ANNOUNCED}$$

This is negative iff $p+p'>1+g/m_R$. With $g=1,m_R=2$, an announced change $3/4\to7/8$ lowers gross value from $9/8$ to $35/32$, a loss of $1/32$. Simultaneous submission therefore excludes a specified late-result channel, not every strategic response to better procedures. At $p=1$ or $\bar P=c_R$ the disclosure rent vanishes; $p=0$ has no on-path qualified focal supplier. Other tie rules, cost orders, risk preferences, financial bid constraints or bidder populations require their own equilibrium.

### 5A.3 The economic interface and its measurement requirement

The two candidate results isolate different uses of a target record. J1 prices what a financier can enforce while preserving hidden effort; J2 prices what a rival can infer before committing a bid. Confidential audit access can improve the former without imposing the latter's disclosure rule. This is a testable distinction between audiences, not a claim that confidentiality is always optimal.

J2's expected operating rent is not automatically J1's receipt $R$ or its ordinary collateral $C$. The buyer pays the winning bid after service, the supplier funds delivery cost, and the hidden-result rent is an expectation across bids and awards. A joint application must specify the law linking $Z$ and $Q$, assignment and priority, delivery funding, and bonus settlement on every path before feeding procurement proceeds into a financing constraint. No expected margin is counted as guaranteed date-0 cash, and no buyer payment is counted again as a separate margin. A joint optimal auction/financing mechanism, endogenous disclosure and industry equilibrium are not claimed by composing these two formulas.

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

### 6.3 Bounded institutional grounding: who can enforce, who can pay, and who can see

Three registered packets discipline the institutions of the model. They do not estimate its return parameters. Symbotic–Walmart separates acceptance, remedies for unpaid invoices, and permission to use data. GreenBox/Exol separates the system supplier, equipment customer, capital providers, and subscribers while assigning liability and milestone processes. West Bengal's surgical-robot notice fixes the order of submission and technical evaluation. Each case has its own unit of observation; none fills another case's missing fields. The packets retain **16, 14, and 11 unidentified parameter entries**, respectively. Symbotic also has two source-byte-hash metadata nulls. Historical gate labels inside the unchanged packets describe their collection stage; the subsequent independent `de09eec` decision covers only P1.1, P1.2, P1.X1, and P1.F. This bounded mapping and P1.J1–P1.J2 await their own scoped review.

| Case and unit | State, decision, and information mapped into Paper 1 | What public records discipline | What remains structurally `null` |
| --- | --- | --- | --- |
| **Symbotic–Walmart:** a project governed by the October 29, 2026 Enterprise Master Automation Agreement; separate consolidated accounting snapshot | The contractual process specifies production testing and preliminary/final acceptance; each legal payer faces its own dated obligations. The mapping separates test enforceability, invoice remedies and permitted data use from rival pre-bid information, which the packet does not establish. These delimit P1.1/P1.J1's admissible records and P1.F's claimant accounts. | EMAA §2.16 requires SOW-specific testing and acceptance notices/disputes; §7.2 supplies invoicing and a suspension remedy for unpaid undisputed charges; §8.5 treats System/Aggregate Data separately from Walmart Data and requires express agreement for specified Walmart-data AI/ML uses. FY2026 Note 4 separates receivables, unbilled receivables, and contract liabilities. | Realized project tests, error rates, effort/fallback costs, bonus differences, advance receipts, project cash and credit, binding liquidity, actual supplemental rights, causal transfer, and rival pre-bid information. Neither a payment remedy nor an acceptance clause establishes a hidden-action wedge. |
| **GreenBox/Exol:** one JV-purchased site system and, separately, one subscriber's service contract | Symbotic supplies systems; GreenBox is the contractual equipment customer and remains liable even where a subscriber performs an obligation. Investors supply capital; subscribers purchase service. The decision is whether a particular legal payer can fund the chosen site's bills and incentives at their due dates. | The executed 2023 master permits subscriber performance while preserving GreenBox liability (§1.9), distinguishes in-kind contributions from remaining charges (§1.10), requires project milestones and acceptance procedures (§§1.4–1.5, 2.1–2.2), and limits site software/data uses (§§7.1–7.3). Exol's Atlanta opening is operator-reported operation. Symbotic's FY2026 remaining performance obligations exclude Exol's own customer contracts. | Site cash prefixes, assignability/priority of subscriber collections, incremental financing cost, executed milestone amounts and receipts, target-test laws and IC costs, binding site-order constraints, actual throughput/tariffs/margins, and cross-site transfer. Opening is not final contractual acceptance. Commitments and reported capacity are not collections or accepted shipments. |
| **WBMSCL NIT-475/2023:** one bidder's last editable initial offer in the original surgical-robot call | A technical submission determines eligibility under the announced evaluation rules; the initial financial price is already locked before that call's subsequent committee finding. The information clock constrains P1.2/P1.J2's rival response. | The posted notice requires concurrent technical packages A/B and financial package C, allows pre-deadline revisions, and subsequently evaluates technical conformity before opening qualifying financial offers for L1 selection. The later NIT-591/2023 amendment identifies a second call with revised specifications. | Actual lock and disclosure timestamps, pre-bid beliefs/private signals, observed rival procedure, bidder qualifications, initial bids, costs, award/payments, profits, and causal price/profit effects. The second call supplies another pricing opportunity; it does not reveal what was known in the first call. |

The Symbotic accounting date is **September 26, 2026**, before the **October 29, 2026** agreement. Note 4 reports consolidated receivables of 134,371, unbilled receivables of 487,716, and contract liabilities of 1,866,578, each in **USD thousands**. These are company accounting stocks, not cash available to a named site, financing limits, project cash-time occupancy, or outcomes caused by the later agreement. They cannot calibrate the synthetic $336 replay.

The GreenBox capital commitments, initial funding, system purchase minimum, in-kind equipment, and payment-linked warrant thresholds describe different claims and transactions. They cannot be added into a project funding balance. A subscriber's capacity purchase need not be its purchase of a robot system. Similarly, a category-level data license establishes neither permission for every named trace nor an identified technical transfer effect.

The West Bengal finding is a **timing exclusion for one official channel**, conditional on the posted sequence. It is not evidence that rivals lacked all prior information. Public test criteria, an earlier demonstration, a committed procedure, or another source might inform the bid; those channels remain unidentified. A later technical opening cannot change an already locked initial price without a separately documented repricing opportunity. P1.J2's equilibrium must be described as a model with its own award, payment, cost, and information assumptions; the notice does not establish those distributions or a measured rent reversal.

Sources: [Symbotic packet](../../research/portfolio/empirical_target_symbotic.json), [EMAA §§2.16, 7.2, 8.5](https://www.sec.gov/Archives/edgar/data/1837240/000119312526437874/d182210dex101.htm), [FY2026 10-K, Note 4](https://www.sec.gov/Archives/edgar/data/1837240/000183724026000049/sym-20260926.htm); [GreenBox/Exol packet](../../research/evidence/greenbox_exol_jv.json), [executed master](https://www.sec.gov/Archives/edgar/data/1837240/000119312523191837/d518855dex103.htm), [formation 8-K](https://www.sec.gov/Archives/edgar/data/1837240/000119312523191837/d518855d8k.htm), [operator opening announcement](https://exol.com/resources/exol-launches-u-s-physical-ai-facilities-and-groundbreaking-fulfillment-as-a-service-model-to-expand-access-to-enterprise-grade-automation/); [tender packet](../../research/evidence/tender_west_bengal_surgical_robot.json), [original notice pp. 1–2, 14, 21](https://www.wbmsc.gov.in/tender/wbmsc-tender-4888.pdf), [second-call Amendment I](https://www.wbmsc.gov.in/tender/wbmsc-tender-7476.pdf).

### 6.4 Field-identification protocol

**Case selection and record unit.** Start with one named GreenBox site to study payer finance and validation, or one WBMSCL call to study disclosure. Establish a project/call identifier, configuration, legal parties, initial feasible alternatives, original eligible offers, event-time convention, units, and collection cutoff. Preserve failures, refusals, delayed sites, losing bids, withdrawals, and abstention. Add records only under lawful access; this protocol itself requests no private data and authorizes no outreach.

1. **Reconstruct the contract and cash clock.** Join the signed SOW and amendments to each bill, acceptance notice, due date, dispute, credit draw, restricted account, and bank collection. Identify invoice ownership, assignment consent, senior claims, guarantees, and whether a receipt survives fallback. For each payer, compute the balance immediately after every obligation and before any later receipt. Calculate cash-time occupancy only from matched commitment/recovery dates; report peak cash separately. A negative prefix under one proposed loan is not proof that no other available finance existed.
2. **Separate funding from validation incentives.** Record the complete run, the test's pass result, and accepted service as separate events. Independently audit the law of the admissible signal under validation and competent fallback, including false positives, false negatives, selective reporting, and refused offers. Price effort, test costs, delay, and displaced alternatives. Observe contract menus, accepted and rejected offers, actual advances, contingent bonuses, and settlement funds. Estimate IC and pledgeability only from these joint records; a balance sheet or a single successful run supplies neither.
3. **Price competent alternatives.** Collect available ordinary factoring, direct complete-run procurement, third-party escrow, guarantees, hybrid operation, and continuation arrangements on common quality, timing, rights, and risk. The P1.J1 no-finance statement applies to its specified admissible menu. A lawful funded alternative falsifies an application that omitted it; it does not falsify the signed narrow P1.1 lemma.
4. **Reconstruct the information clock.** For each tender call separately, join the final notices, portal revisions and lock, committee finding, distribution log, recipient, certificate content, and every allowed later price. Distinguish a published procedure from its realized result and a buyer-only record from rival access. Observe all competing and losing offers and qualification outcomes. A purported official disclosure response is rejected if that official signal arrived only after the relevant price lock.
5. **Identify a causal contrast or retain bounds.** The candidate P1.J1 contrast varies access to an enforceable target signal while holding the test and dated liquidity fixed; a separate liquidity variation holds the signal regime fixed. The P1.J2 contrast changes pre-price visibility of the same signal while holding award/payment rules, feasible supply, demand, and procedures fixed. Record realized entry, prices, accepted scope, cost, and payments for all assigned units. Matching alone does not establish exogenous disclosure or funding. Without assignment or a justified natural experiment, retain descriptive inequalities and unidentified causal effects. P1.X1 still requires whole interference-catchment assignment and its extra restrictions for separate channel attribution.
6. **Close nulls one field at a time.** For every new value retain source version, exact locator, legal claimant, units, denominator, date, observation/inference label, and the join keys. Report remaining intervals rather than plug-in values when evidence is partial. The [41-field inventory in appendix A10](PROOFS.md#a10-registered-null-inventory-and-identification-records) preserves every null and its required record. Fields concerning successor procedures, shared release burdens, or integration/delegation remain routed to their owning P2/P3 claims; they do not become Paper 1 estimates through reuse of the packet.

The 41 entries count the registered packet fields, not an identified or complete parameter vector for the new models. All unmeasured new-model primitives also remain unidentified. No public record here identifies P1.J1's full incentive-compatible pledgeable-income threshold or P1.J2's bid distribution and rent contrast. Thus this is bounded empirical integration, not a causal calibration or author-certified Gate C pass.

## 7. Contribution, priority and the next independent test

| Claim | Established foundation | Warranted grade and discriminating observation |
| --- | --- | --- |
| P1.1 | Standard min-cut reduction; Holmström–Tirole (1997, 1998) on incentives, pledgeable returns and liquidity; Hart–Moore (1990) on ownership/control; Levin (2003) on relational enforcement | Signed restricted finance/agency application. Test target-certificate access at fixed test/funding together with payer destination. Document ordinary factoring, complete-run procurement and renewal. The pass does not establish a new theory of ownership or financing. |
| P1.2 | Differentiated pricing; Cabral–Riordan (1994) on learning and competition; Colucci–Doni–Valori (2015) and Haruvy–Katok (2013) on procurement information | Signed synthetic existence result and proposed conditional disclosure design. Observe allocation/payment/tie rules, reports and both initial bids. No priority or universal adverse-qualification claim. |
| P1.X1 | Cross-differences/complementarity and classical partial identification, including Manski (1990) and binary joint-table bounds | Signed restricted overlap estimand. Four arms identify net interaction only; paired lawful gate evidence or a justified extra intervention separates mechanisms. No new identification method. |
| P1.F-CASH / P1.F-NET | Little's occupancy relation, ordinary working-capital pricing and linear path accounting | Signed conservation bound plus explicit attainability and a measurement architecture. Observe actual peak balances, schedules and separate production/learning/funding records. No general network-identification or equilibrium-growth theorem. |
| P1.J1 | [Holmström–Tirole (1997)](https://web.stanford.edu/~piazzesi/Reading/Holmstrom%26Tirole%20QJE%201997.pdf), incentive rents and limited-liability pledgeability; convexification across contracts | Candidate optimal financing application and equal-saving incidence comparison. Establish the target likelihood gap, private effort burden, legal collateral and dated advances; test the full lottery envelope before claiming exclusion. The generic agency wedge is established prior art. |
| P1.J2 | [McAfee–McMillan (1987), *Auctions with a Stochastic Number of Bidders*](https://doi.org/10.1016/0022-0531(87)90113-X); the quality-disclosure and procurement-transparency sources in A7 | Candidate continuous sealed-procurement equilibrium and costly qualification comparison. Identify pre-lock beliefs, eligibility, costs, reserve, tie and admissible-bid rules. Uncertain competition and bid shading are established themes; neither a first auction-disclosure result nor an endogenous-entry theorem is claimed. |

The contribution of the proposed extension is a pair of explicit institutional margins: retained incentive rent controls the financeable value of a saving, while pre-price access to the qualification record controls the supplier's procurement rent. The finance contract and bidding strategies are chosen endogenously within their stated games. Their interface remains conditional on a common cash-and-record map; no joint optimal auction-and-financing mechanism is established. This scope matters for a journal assessment: closed-form solutions alone do not establish originality, empirical importance or a unified industry theory.

The inspected-source boundaries for the signed core remain in [A7](PROOFS.md#a7-prior-art-and-reading-boundaries). For J1, the primary Holmström–Tirole text and the repository's [contracting/pledgeability reconstruction](../../research/theory/contracting_and_pledgeability.md) anchor the agency mechanism. For J2, the primary publisher abstract for McAfee–McMillan was inspected to locate stochastic competition as prior art; no full theorem-by-theorem priority comparison is claimed. The separate quality-disclosure sources in A7 delimit the information question. A specialist comparison against asymmetric uncertain-participation auctions and financing mechanisms remains part of the independent assessment. The shared positioning matrix belongs to Lane 4; the exact proposed additions are in the handoff.

Reproduction uses two separate commands, with assertions enabled:

```bash
python -I -B papers/learning_and_capital/verify_paper1_core.py
python -I -B papers/learning_and_capital/verify_p1_journal.py
```

The original 140-line core verifier is unchanged. The new verifier is below 150 physical lines, imports only `fractions.Fraction`, contains no floating-point literals and checks declared IC/IR, pledgeability, lottery and bidding certificates plus the two sign-flip witnesses. Analytical arguments in A8–A9 carry the continuum and optimality claims; finite witnesses do not replace those proofs. Measured outputs and runtimes are recorded in [LANE1_HANDOFF](LANE1_HANDOFF.md). Historical PDF and NumPy replication remain preserved source artifacts and were not executed for this extension. No solver, oracle or NumPy run accompanies this revision.

**Audit disposition.** The independent `de09eec` decision remains closed for P1.1, P1.2, P1.X1 and P1.F. P1.J1 and P1.J2 require a new scoped Gate B decision on contract completeness, effort ties, the lottery boundary, auction support/payoff arguments and information timing. The three evidence mappings and field protocol require scoped Gate C review, with all 41 registered structural nulls retained. The current author handoff status is **TRACK C + BOUNDED GATE C READY FOR SCOPED ASTRA 6.2 AUDIT**. It is neither an extension pass nor empirical identification.
