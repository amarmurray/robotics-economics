# Recursive Firm Theory

**Canonical Paper 3. Restricted core P3.1–P3.5 + A.COST: GATE B CLOSED (cdbc497). Newly promoted P3.6 + A.TAKEOFF: READY FOR SCOPED GATE B EXTENSION AUDIT. Gate C remains pending.** [Independent core sign-off](../../reviews/recursive_firm_referee.md#p3-final-gate-b) · [Scoped extension record](EXTENSION_GATE_RECORD.json) · [Proof appendix](PROOFS.md) · [Lane 3 promotion and Lane 4 handoff](LANE3_HANDOFF.md) · [Historical core claim record](GATE_A_RECORD.json) · [Historical source disposition](SOURCE_DISPOSITION.md).

Promotion branch base: `cdbc497075b50867a93e7911fb27cded87b6275d`; extension source: `2553560e4b947e77c34b848a27fb265f9bd8583f`. The independent sign-off at the base accepts the restricted core authored at `3f7b435`; this promotion preserves every settled statement, proof and parameter boundary. The new scope requires a separate independent Astra 6.2 audit and receives no inherited Gate B pass. Earlier author-checkpoint status strings in preserved records and the unchanged core verifier are historical. Zero solver runs, oracle invocations and NumPy sweeps.

## 1. Scope and common controlled state

The economic object is a firm, or a coordinated value-chain coalition, using its current means of production to change the procedure by which it selects, produces and deploys future means of production. Write the state as $(x_t,m_t)$: $x_t$ contains embodied fleets, digital execution policies, human and compute capacity, beliefs, lawful data rights, dated working capital, receivables and obligations; $m_t$ is the retained inquiry/production procedure. A recursive action changes the feasible technology of subsequent inquiry, not merely the name of the optimizing controller.

An agent-level model is sufficient whenever delegation faithfully represents the economic objective, observations, rights, feasible contingent actions and dated resources. **Constraints may bind:** an agent can optimize with scarce instrument time, finite cash and settlement delay when its authorized interface includes them. A software sandbox and a physical laboratory with supplied reset/verification interfaces are sufficient special cases. An enforceable turnkey contract implementing the same adaptive program at the same total dated cost is another, by A.0. Physical embodiment alone does not establish an organizational premium. The firm boundary matters when access, authorization, verification, appropriation or the relevant contracts must themselves be chosen. STOP, AIDE² and ENPIRE remain technical antecedents within their declared interfaces; their existence is not evidence that all deployments have equivalent institutions. [Positioning and reading boundaries](LANE3_HANDOFF.md#b-gate-b-referee-brief-for-an-independent-author).

### State, actions, observation and payoff

Let

$$x_t=(K_t,q_t,\mu_t,D_t,R_t,H_t,B_t,\mathbf{AR}_t,\mathcal O_t,g_t,\chi_t).$$

Here $K$ is usable physical capital; $q$ the execution policy; $\mu$ the joint belief over unresolved causes; $D$ retained evidence; $R$ lawful use/control rights; $H$ dated resource capacities; $B$ spendable cash by payer; $\mathbf{AR}$ collectible receipts indexed by due date; $\mathcal O$ customer/deployment obligations; $g$ the organizational arrangement; and $\chi$ the operating/research phase. The procedure $m$ specifies which experiments can be designed, interpreted and transmitted, and their resource, timing and observation laws. It is not a scalar intelligence score.

A history-adapted action $a_t\in\mathcal A(x_t,m_t)$ can operate, inspect, investigate, design, qualify, commission, finance, change rights, change organization or wait. The feasible set includes competent human/fixed-machine alternatives, retained old procedures and equivalent external tests whenever the stated institution supplies them. Resource use and every dated cash prefix must be feasible. In particular,

$$B_{t+1}=B_t+\operatorname{collections}_t-\operatorname{cash\ outlays}_t+\operatorname{net\ financing}_t,$$

with receivables entering collections only on actual collection. Borrowing is not operating revenue; financing claims enter the claimant's payoff and terminal net assets consistently. A controlled kernel determines observations and transitions:

$$\Pr(dx',dm',do\mid x,m,a)=\mathcal K(dx',dm',do\mid x,m,a).$$

A proposed successor uses an explicit operator $\mathcal U(m,a,o)$, so that $m'=\mathcal U(m,a,o)$ on qualification and the old $m$ remains available otherwise. Ordinary operation can change $q$, $D$ and beliefs. A stronger recursion claim requires evidence that experience changes $m$, or the technology for producing its successor, after matching those ordinary changes.

For fixed market primitives and rival policies, the risk-neutral claimant solves

$$V_i(x,m)=\sup_{\pi\in\Pi_i(x,m)}E^\pi\!\left[\sum_{t\ge0}\beta^t r_{i,t}\right],\qquad0<\beta<1,$$

with bounded rewards, or the corresponding finite-horizon objective and declared terminal value. The reward is the specified claimant's economic flow, with internal transfers cancelling on consolidation and each service/cost counted once. Capital, physical output, information and finance have different units. P3.1–P3.5 are transparent restrictions of this model; they are not a jointly closed economy.

### Three common lemmas and one notation

A free, ignorable menu expansion weakly raises optimized value **holding rival behavior and market primitives fixed**. Two organizations have equal values if two-way mappings preserve every relevant contingent program's timing, resources, rights, observation/outcome laws and claimant payoff. Two latent states remain observationally equivalent under adaptive policies when every admissible ordinary action has the same observable conditional kernel. The short proofs appear in [A.0](PROOFS.md#a0-common-lemmas).

Use $m$ only for the retained procedure in Paper 3; validated evidence is $z$. Physical robot marginal product is $MPK_r$; a forecast of it is $\widehat{MPK}_{r,t}$. $B$ is cash, never an hours budget or benefit. $e_{\rm rec}$ is successor qualification yield, $\varepsilon_i$ reducible execution error, $\lambda_{\rm ev}$ evidence arrival probability, and $\lambda^{\rm meas}_e$ measurement reliability. The exact shared-notation deltas and collisions with Papers 1–2 are in [the Lane 4 handoff](LANE3_HANDOFF.md#a-notation-delta-for-lane-4).

## 2. P3.1 — Successor-procedure production and Economic RL

### P3.1a: current success and production of a successor are distinct

A mutually exclusive research program $j$ costs $k_j$ and solves the current defect with probability $p_j$, yielding current contribution $G_0$. Conditional on success, it can pay $c_j$ to qualify a successor with probability $e_j=e_{{rec},j}$ (the program-specific successor yield), whose incrementally captured next-period stake is $S$. Failure has zero incremental payoff in this normalization. The stake and qualification choice have no omitted program-specific information, and financing, rights and validation capacity permit the chosen branch. Then

$$W_j=p_jG_0-k_j+p_j[\beta e_jS-c_j]_+.$$

If the two programs have common $k,c$, $G_0>c$, $p_1>p_0$, $p_1e_1<p_0e_0$, and $\beta e_jS>c$ for both, program 0 is strictly preferred exactly when

$$S>\frac{(p_1-p_0)(G_0-c)}{\beta(p_0e_0-p_1e_1)}.$$

At equality the programs tie; outside the active regions retain the positive parts. This ranks stipulated successor-production technologies. It does not prove that the firm invented them, that an RL implementation beats an information-matched planner, or that improvement accelerates indefinitely. [Proof A.1](PROOFS.md#a1-successor-production-and-economic-rl).

### P3.1b: three layers and the identified artifact-passage effect

| Layer | Changed object | Matched comparison |
| --- | --- | --- |
| Execution | $q\to q'$ | Same task, resources, evaluator and inquiry procedure; accepted service and costs |
| Inquiry procedure | $m\to m'$ | Fresh site; matched executor, information, rights, test opportunities and resources; next-test choices |
| Successor production | Production of an incremental $m''$ under different inherited $m'$ | Fresh third cohort with a **common receiving procedure/interface**; separate availability from productivity |

Randomize source history/procedure $Z\in\{0,1\}$ across cohort-2 producers. Keep the announced passage probability identical while they work. Seal each incremental procedure artifact and its version, including a null carrier when no artifact is produced. Only then independently randomize passage $T\in\{0,1\}$ to a fresh cohort-3 recipient. $T$ here is passage, not the evidence-delay variable in §6. The carrier excludes executor weights, target answers and extra raw data; rights, evaluator, receiving budget and initial-state distribution are matched. Every recipient uses the same baseline receiving procedure $\bar m$ and interface, irrespective of $Z$. Alternatively, independently cross-randomize receiving procedure $R$ and report the contrasts within each $R=r$, standardized to prespecified common weights.

For the prespecified third-cohort economic or next-inquiry outcome $Y_3$,

$$\mathcal D_3=\{E[Y_3\mid Z=1,T=1]-E[Y_3\mid Z=1,T=0]\}
-\{E[Y_3\mid Z=0,T=1]-E[Y_3\mid Z=0,T=0]\}.$$

Random assignment with positive cell probabilities, controlled interference, consistency and complete follow-up identifies this **intention-to-treat interaction per assigned producer–recipient pair**. All unsuccessful producers, failed transfers and absent artifacts remain in the denominator; assignment to passage of a null artifact delivers the same null carrier as nonpassage. Missing follow-up is not a zero and requires its own identification/bounding treatment.

Let $A_z$ indicate availability before the passage draw, $p_z=\Pr(A_z=1)$, and $\nu_z=E[Y_3(z,1)-Y_3(z,0)\mid A_z=1]$. For $p_0,p_1>0$, under the null-carrier exclusion,

$$\mathcal D_3=p_1\nu_1-p_0\nu_0
=(p_1-p_0)\nu_0+p_1(\nu_1-\nu_0). \tag{P31.ID}$$

The first term is an availability component using arm 0 as the reference; the second is a descriptive conditional-productivity component. This is an exact decomposition, not a unique causal mediation analysis. The primary ITT never drops unavailable artifacts. Random passage identifies productivity among each arm's realized available artifacts, but the difference $\nu_1-\nu_0$ compares potentially different selected producers. Identifying a causal conditional-quality effect requires an independently assigned common production opportunity **and** either guaranteed/common availability, or a justified principal-stratum/bounding argument. A common opportunity alone does not remove selection if production can still fail. With $p_z=0$, use only the product-form ITT, treating that absent-arm contribution as zero and leaving $\nu_z$ unidentified; the expanded decomposition is then not defined.

Both B6 constructions are explicit boundaries. A $Z$-dependent recipient compatibility law $Y_3(z,t)=zt$ gives $\mathcal D_3=1$ with identical artifacts; common receiving state or standardized crossed assignment removes that path. With a common recipient, $p_1=3/4,p_0=1/4$ and $\nu_1=\nu_0=1$ gives $\mathcal D_3=1/2$ entirely through availability. It establishes more useful artifacts per assigned site, not better conditional quality. Costs incurred before the passage draw cancel within its contrast; report production costs and the total $Z$-assignment payoff separately before claiming profitable artifact production. Preannounced transfer rights estimate production incentives, a different estimand. [Proof A.1.2](PROOFS.md#a12-three-layer-estimand).

### P3.1c: $MPK_r$ is a valid forecast, not a universal reward

For accepted service $Y^{acc}(K,H_{sub})=\min(D_{job},K+H_{sub})$, at $K+H_{sub}=D_{job}-1$ a cheap substitute raises accepted service by one and reduces the physical marginal product of the next robot from one to zero. Maximizing $MPK_r$ as a reward would penalize that beneficial substitution. A dated forecast remains useful when it changes the ranking of economic actions. For binary action-value difference $\Delta_a$, current information $\mathcal I$ and timely signal $Z$, its gross decision value is

$$E[(E[\Delta_a\mid\mathcal I,Z])_+\mid\mathcal I]-(E[\Delta_a\mid\mathcal I])_+\ge0.$$

Charge forecast acquisition, transmission, validation and delayed service separately. Technical success cannot be added as a second bonus to cash already reflecting that success. The historical information-matched ordinary-planner tie remains a counter-boundary, not an omitted unfavorable result. [Source disposition](SOURCE_DISPOSITION.md).

## 3. P3.2 — Two distinct evidence brakes

### P3.2a: passive failure starvation

Assume a conditional example-time law $\varepsilon_i(n)=a_i(n+b_i)^{-\alpha_i}$, with $a_i,b_i,\alpha_i>0$, $n(0)=0$, stable operating exposure $v_i>0$ and useful-record intensity $\kappa_i\varepsilon_i(n)^{\gamma_i}$, $\kappa_i>0$, $\gamma_i\ge0$. Records must be informative, admissible and effectively distinct; processing is slack. If interpreted as a probability rather than an intensity, restrict the parameters to its valid probability domain. Integrating the fluid law yields

$$(n+b_i)^{1+\alpha_i\gamma_i}
=b_i^{1+\alpha_i\gamma_i}+(1+\alpha_i\gamma_i)v_i\kappa_i a_i^{\gamma_i}t,$$

$$\varepsilon_i(t)\asymp t^{-\alpha_i/(1+\alpha_i\gamma_i)}.$$

The assumed record-time exponent and the derived deployment-time exponent are different objects. A persistent positive rate of **informative, independent** audits restores asymptotically linear record growth under the same stability/processing conditions. A target receiving a positive fixed multiple of this donor's records inherits its record-growth slowdown. Finite sums of substitutable streams and minima of complementary record requirements obey different exponent rules. None is a generic law for arbitrary skills. [Proof and exact boundaries A.2](PROOFS.md#a2-evidence-time-and-allocation).

### P3.2b: active allocation and source expansion

Let source reliability be $p\in(0,1)$ and chosen workload $u\ge0$. A job uses $h(p)=h_0+h_1(1-p)$ shared hours, $h_0>0,h_1\ge0$. Remaining hours are $H^{free}=H-h(p)u\ge0$; eligible incident-review hours are $I^{elig}=r(1-p)u$, $r\ge0$. Choose incident review $i\le I^{elig}$, independent reference work $a$ and other service $y$, with $i+a+y\le H^{free}$. Validated recipient evidence is $z=g_I i+g_R a$, with $g_I>g_R>0$. Other-service value $U(y)$ and optimized recipient continuation $W(z)$ are increasing and twice continuously differentiable, with strictly negative second derivatives in the interior.

If incident review is exhaustive and both reference work and other service are positive,

$$y+z/g_R=\mathcal H=H^{free}+(g_I/g_R-1)I^{elig},$$

$$\frac{dz^*}{d\mathcal H}=\frac{g_RU''}{U''+g_R^2W''}>0,
\qquad \mathcal H'=(H^{free})'+(g_I/g_R-1)(I^{elig})'.$$

This is the former $E'=B'+(g/e-1)I'$ in typed notation: its old $B$ meant **hours**, not dated cash. At fixed workload the sign is that of $h_1-(g_I/g_R-1)r$.

Let $k(p)=h_0+[h_1-(g_I/g_R-1)r](1-p)$ and $\mathcal H=H-k(p)u$. With source contribution $(v_sp-c_s)u-\kappa_u u^2/2$, $\kappa_u>0$, and optimized $V(\mathcal H)$, a feasible interior satisfies

$$v_sp-c_s-\kappa_u u=kV',\qquad
\frac{du^*}{dp}=\frac{v_s-k'V'+kk'uV''}{\kappa_u-k^2V''},\qquad
\frac{d\mathcal H^*}{dp}=-k'u-k\frac{du^*}{dp}.$$

For $k>0$, expansion of profitable source work can absorb more resources than improved reliability releases. This is **active hour crowding**, distinct from passive suppression of informative failures. The complete feasible frontier and corner cases are in A.2. Prices, yields and recipient stakes changing with $p$ add derivative terms; this restriction does not sign them.

## 4. P3.3 — Four identification failures and their discriminators

### P3.3a: structural reliability and measurement noise

For a binary relation on edge $e=(i,j)$, let latent vertex signs be $Z_i$, stable structural noise $U_e$, and measurement noise $\eta_e$. Write

$$M_e=Z_iZ_jU_e,\quad Y_e=M_e\eta_e,
\quad E[U_e]=\tau_e^{str},\quad E[\eta_e]=\lambda_e^{meas}.$$

With independent sign-valued structural and measurement error families, both independent of the latent signs, one reading per pair depends on the product $\tau_e^{str}\lambda_e^{meas}$. Distinct decompositions with identical products have the same observation law, including adaptive selection of new pairs. More such readings need not identify the decomposition.

Two independently refreshed measurements of the **same stable** $M_e$ satisfy $E[Y_{e1}Y_{e2}]=(\lambda_e^{meas})^2$. With a sign normalization this identifies measurement reliability, **not automatically structural reliability**. Recovering $\tau_e^{str}$ still needs anchors or identifiable graph/parameter restrictions. With latent uniform vertex signs on a forest, structural reliability can remain unidentified even after noise is learned. [Proof A.3](PROOFS.md#a3-identification-and-audit-location).

### P3.3b: audit location and an unknown joint law

Let $U$ denote a new correction, $T$ a favorable recipient-transfer regime, $p_U=\Pr(U)$, $p_T=\Pr(T)$ and $j=\Pr(U\cap T)$. A release earns $G_A$ on $U\cap T$, loses $G_A$ on $U\cap T^c$, and has zero benefit when redundant; commissioning costs $c_A\ge0$, with $G_A>0$. Perfect source and recipient audits reveal $U$ and $T$, respectively, including $T$ for a redundant candidate. Before audit fees their optimized release values are

$$V_0=[G_A(2j-p_U)-c_A]_+,\quad
V_S=[G_A(2j-p_U)-p_Uc_A]_+,\quad
V_R=[G_Aj-p_Tc_A]_+.$$

Under independence, $0<p_U<1$, $c_A>0$, and $(1+p_U)/2<p_T<1$, the source and recipient options activate at $c_A/(2p_T-1)$ and $c_A/p_U$. Once both are active, the recipient option overtakes at

$$G_A^*=\frac{c_A(p_T-p_U)}{p_U(1-p_T)}.$$

Audit purchase must also cover its own price and displaced service. Without independence, $j$ lies in $[\max(0,p_U+p_T-1),\min(p_U,p_T)]$. Sharp bounds on $V_R-V_S$ follow by checking the endpoints and the feasible kinks $j=p_Tc_A/G_A$ and $j=p_U(1+c_A/G_A)/2$. Marginal dashboards alone can leave the audit ranking unidentified.

### P3.3c–d: selection and aggregate settlement

Unknown admission and retention propensities can make two different source populations produce identical retained signs, admitted-but-unlabeled counts and rejection totals after every ordinary action. The common observation-equivalence lemma then defeats adaptive archive growth until a new observation breaks the equivalence. Known propensities, independent roster sampling or additional settlement fields can do so.

Likewise, equal-margin aggregate settlement for two conditionally independent Bernoulli lanes has generating function $(1-p_1+p_1z)(1-p_2+p_2z)$, unchanged by permuting lane success probabilities. Under symmetric actions, priors and transitions, arbitrarily many totals need not locate the fault. Tagged outcomes, unequal known margins or asymmetric releases can break that symmetry. These are distinct failures; each has its own maintained filtration and discriminator in A.3.

Repetitive partition-discovery, transfer-validation, adapter-repair and network-world sweeps are historical witnesses only. No 48–72-shift or 96-world result carries a main-text proposition. Their negative results and original scripts remain preserved at immutable sources. P2 owns deployment-portfolio/design theory; its Gaussian nuisance result is not duplicated here.

## 5. P3.4 — Dynamic boundaries and portability

### P3.4a: integrate to produce a portable interface, then delegate

An unresolved interface is one stationary state: failed attempts bring no new informative drift, calendar change or financing change. Under arrangement $g\in\{I,P\}$ and effort $a$, net flow is $\pi_g(a)$ and the chance of producing a persistent portable specification is $r_g(a)$. Mature flows satisfy $v_P>v_I\ge0$, so costless idling cannot improve on the displayed mature values. Integration costs $C_{in}\ge0$ and delegation $C_{out}\ge0$; financing permits the selected switch. With $0<\beta<1$,

$$W_P=\frac{v_P}{1-\beta},\qquad
W_I=\max\left\{\frac{v_I}{1-\beta},W_P-C_{out}\right\},$$

$$Q_g=\max_a\frac{\pi_g(a)+\beta r_g(a)W_g}{1-\beta[1-r_g(a)]}.$$

Assume the maximum is attained, for example by a finite effort menu. The stationary switching equations have values

$$U_P=\max\{Q_P,Q_I-C_{in}\},\qquad
U_I=\max\{Q_I,Q_P-C_{out}\}.$$

Thus $Q_I-C_{in}>Q_P$ selects integration while unresolved, and $(v_P-v_I)/(1-\beta)>C_{out}$ selects delegation after portability. Both inequalities can hold. A.4 proves the switching lemma, including why postponing a switch while continuing in the stationary unresolved arrangement cannot improve these values. Costless pure idling, if feasible, is included as a zero-flow, zero-transition effort option. A reserved external slot, joint lab, informative failure, debt constraint or changing opportunity adds a genuine alternative/state; the two-arrangement boundary is then insufficient. The [pinned boundary source](https://github.com/amarmurray/robotics-economics/blob/af1cabb95772524db1b34dda3b2667a54c203b43/research/recursive_firm/boundaries/README.md) supplies a constructed joint-lab alternative that overturns the restricted ownership ranking.

### P3.4b: the fixed-pair speed premium can peak in the interior

For one captured payoff $G_S>0$, internal and partner qualification lags $0<d_I<d_P$, survival probability $\rho$ per period and $\zeta=\beta\rho$, the gross internal-speed premium is

$$G_S(\zeta^{d_I}-\zeta^{d_P}),\qquad
\zeta^*=(d_I/d_P)^{1/(d_P-d_I)}.$$

The peak matters only if $\zeta^*\in(0,\beta)$. Middle-region integration additionally needs fixed overhead below the peak and above both attainable endpoint premiums. Discounting can leave a positive speed premium even at $\rho=1$. Immediate internal action, faster specialists, repeated payoffs or an optimized menu of partners change the shape. This proves neither universal integration under rapid change nor a single hump for the optimized firm boundary. [Proof A.4](PROOFS.md#a4-portable-interfaces-and-boundaries).

<a id="6-p35--dormancy-versus-activation-in-a-funded-regenerative-firm"></a>

## 6. P3.5 — Fixed-technology activation and two-generation recursion

### Cross-Pillar Interface Table

The pillars specify related mechanisms; they do not identify one shared coefficient or close a unified competitive economy.

| Interface | What carries into P3.5 | Additional restriction; what does not carry automatically |
| --- | --- | --- |
| P3.2a → P3.5 | Better execution can reduce informative evidence | A continuous fluid record clock does not identify a discrete first-arrival law. Even constant Poisson intensity $\mu$ over exposure $\ell$ gives $1-\exp(-\mu\ell)$. Exposure, permitted records, processing and the qualification filter must be specified |
| P3.2b → P3.5 | Shared-hour opportunity cost and evidence crowding | Endogenous workload $u$, reference-work corners and demand/capacity limits change the comparison. The mixed-interior derivative is not global. Charge actual forgone service once; derive arrival changes from actual allocated review time |
| P3.3 → P3.5 | Observation restrictions and joint-law sign bounds | Measurement reliability, structural reliability, useful-record arrival and subsequent successor yield have different denominators. The filtered IID bridge below is an assumption, not an empirical estimate. A downstream gate gives $\lambda_{\rm ev}=\Pr(U\cap T\cap G_{\rm acc})\le j$; investment signs require post-gate bounds ([note below](#b7-additional-gate-monotonicity)) |
| P3.4 → P3.5 | A priced partner or joint lab can change costs, dates, rights and capture | P3.4 resets failures to a stationary unresolved state. P3.5 failures can consume cash and slots while other receivables remain outstanding. Preserve these states and price the best feasible partner; a two-arrangement result or fixed-pair hump does not optimize that larger menu |

### Operating opportunities, exposure and receipt timing

A live inquiry has a prespecified sequence of prospectively registered operating opportunities. The denominator for $\lambda_{\rm ev}$ is **all live at-risk opportunities through and including the first useful arrival**, including no incident, redundant evidence, denied rights and rejected/nontransferable records. It is not the selected training set, the realized-failure count or the set of successes. Subsequent qualification probability $e_{\rm rec}$ is conditional on obtaining a useful record and must not repeat the same screening event. With known IID opportunities, $T\sim Geom_0(\lambda)$, so the first record can arrive at date zero. The reduced form $\lambda=f^\gamma$ is a stated model for this denominator; raw error rates alone do not establish it.

Useful-record generation can concern a **donor fleet**, while $G$ values incremental accepted service on a separately exposed fresh **recipient fleet**. Holding that recipient opportunity fixed isolates donor-evidence delay. In a single fixed pool of $N$ jobs, with avoidable loss at most $b$ per remaining defective job, instead $G_n\le Nb f_n$. Depletion can then stop investment by reducing the stake even with immediate evidence. A reference test repairs delay, not missing recipient exposure.

Let $0<\beta<1$, independent preacceptance expiry probability $0\le\delta_{\rm obs}<1$, capture $0<\theta\le1$, technical yield $0<e_{\rm rec}\le1$, stake $G>0$, and collection lag $d\ge0$. Set $a=\beta(1-\delta_{\rm obs})$ and $H_G=\theta e_{\rm rec}G\beta^d$. Expiry after a miss kills this cohort's commercial opportunity, not the operating core; accepted receivables remain enforceable through collection. $G$ is incremental to a competent ordinary-learning alternative and excludes later successor opportunities. Fixed stakes require that comparator not catch up while the inquiry waits, except through explicitly modeled expiry. Otherwise integrate the changing stake in the dated receipt law.

<a id="restricted-technology-and-all-five-brakes"></a>

### Fixed-technology and cash preliminaries

Here every generation has the same direct cash cost $c>0$, shared-slot opportunity cost $h v_{\rm op}$, conditional yield, evidence law and fresh incremental cohort stake. Retaining a qualified procedure makes the next **identical** inquiry available, including retry after failure. Relabeling successes as repeated process R&D preserves every payoff and choice: this result establishes fixed-technology repeated inquiry, not an improving improver.

For prepayment only, set $C=c+h v_{\rm op}$ and

$$R_{\rm rec}=H_G\frac{\lambda}{1-a+a\lambda},\qquad
\Delta_{\rm rec}=R_{\rm rec}-C. \tag{P35.1}$$

For the actual post-diversion operating plan, define $L_t(d)$ as its maximum cumulative mandatory cash outlay minus enforceable collections, excluding uncertain inquiry receipts. In the non-pledgeable regime and with $c$ the sole extra upfront cash outlay,

$$B_t\ge c+L_t(d). \tag{P35.2}$$

This is exact for the zero-inquiry-receipt deterministic cash plan and a robust sufficient rule more generally. The event/flow cases of P35.T use their own dated prefixes; economic opportunity cost is not inserted as an invented second cash bill. Any actual forgone collections must appear once in the operating cash plan.

### Timing & Commitment Lemma P35.T

At each live date, pay any per-draw cost **before** the draw. On first live arrival, pay the event cost **before** qualification; a failed qualification still incurs it. After a miss, survive to the next date with probability $1-\delta_{\rm obs}$. Upfront setup is committed before the first draw and is nonrefundable. Write economic commitments $(C_0,C_E,C_F)$ and their actual cash portions $(c_0,c_E,c_F)$, with $0\le c_i\le C_i$. The differences are separately valued resource/opportunity costs, not extra cash bills.

For commitment to this protocol, define $D_a=1-a(1-\lambda)$ and $K_a=\lambda/D_a$. Then

$$V_{\rm proto}=(H_G-C_E)K_a-C_0-\frac{C_F}{D_a}. \tag{P35.T}$$

Live-arrival weights sum to $K_a$; live-draw weights sum to $1/D_a$. The firm can decline the protocol for zero. An expanded abandonment/refund menu requires its own continuation comparison. Pure prepaid work has no avoidable later cost, so abandonment cannot improve its receipt bound.

| Pure institution | Dated obligation and cash requirement | Commitment value and strict sign |
| --- | --- | --- |
| Prepaid upfront: $C_0=C$ | Pay cash $c_0=c$ and irreversibly reserve the resource before draw 0; no further sampling bill | $H_GK_a-C$; threshold P35.3 below |
| Live-event call-out: $C_E=C$ | Maintain a standing logger; pay $c_E=c$ at first **live** arrival before qualification. Cash must be available before that draw's qualification receipt | $(H_G-C)K_a$; positive iff $H_G>C$ for every $\lambda>0$ |
| Per-live-draw flow: $C_F=C$ | Pay $c_F=c$ before every live draw, including the successful draw | $(\lambda H_G-C)/D_a$; positive iff $\lambda>C/H_G$ |

In these three rows, unpaid event/flow invoices cancel on commercial expiry. If a physical-record invoice survives expiry, $T$ continues for billing and the event-only value becomes $H_GK_a-C K_\beta$, where $K_\beta=\lambda/[1-\beta(1-\lambda)]$. **Expiry cancellation** is what permits the live-event receipt and cost to share $K_a$ and removes $\lambda$ from that regime's sign. For $\beta=1/2,\delta_{\rm obs}=1/2,H_G=5/4,C=1$, post-expiry billing loses $1/45$ at $\lambda=1/8$ but earns $1/4$ at $\lambda=1$.

<a id="b1-contract-specific-cash-prefix"></a>

**Contract-specific cash prefix.** Let $I_E(u)$ indicate that the event invoice has been billed by subdate $u$. For the **cancel-on-expiry** contract, $I_E(u)=1_{\{\text{first live arrival billed by }u\}}$. For the **survives-expiry** contract, $I_E(u)=1_{\{T_{\rm phys}\le u\}}$, with $T_{\rm phys}$ the first physical-arrival billing subdate, whether live or post-expiry. The cumulative cash test is
$$B_0+A(u)+F(u)-O(u)-c_0-c_FN_{\rm draw}(u)-c_EI_E(u)+Y(u)\ge0.$$
Here $A,F,O,Y$ are actual ordinary collections, net financing, operating outlays and inquiry collections; $N_{\rm draw}$ counts billed live draws. Evaluate the prefix immediately after each invoice and before any same-draw receipt. An expired commercial opportunity earns no receipt at its later physical arrival. **The live-only cash test is invalid when invoices survive expiry.**

The referee's exact boundary has $B_0=c_E=C_E=1$, $\lambda=\delta_{\rm obs}=1/2$ and no other inquiry fee. A miss, expiry, then a physical arrival at the next draw has probability $(1-\lambda)\delta_{\rm obs}\lambda=1/8$. Spending the reserved unit on an ordinary outlay after expiry, with no intervening collection or credit, leaves the live-only prefix at $1-1=0$ but the surviving-invoice prefix at $1-1-1=-1$. The corrected test rejects this one-unit shortfall; retaining the unit until billing instead leaves zero. The expected-value formula $H_GK_a-C_EK_\beta$ does not replace this pathwise requirement.

P35.3 assumes a **prepaid institution**: nonrefundable site instrumentation and an exclusive validation-slot reservation made at initiation. Prospective tagging explains admissibility, but does not itself require prepayment. A supplier taking over the same prepaid commitment and delay risk needs event fee $C/K_a$ to recover the same present cost; this conversion preserves $H_GK_a-C$. A quoted event fee $C$ is an alternative technology/contract, not free financing of the original commitment.

B1's exact counterexamples remain: with $\beta=1/2,\delta_{\rm obs}=d=0,H_G=3,C=1$, $\lambda=1/8$ gives prepaid $-1/3$ versus live-event $4/9$; $\lambda=1/4$ gives prepaid $1/5$ versus flow $-2/5$. Funding an unbounded run of flow invoices requires a corresponding pathwise reserve/refill plan. [Proof A.5.1](PROOFS.md#a51-timing-and-commitment-lemma-p35t).

<a id="theorem-p35-a-dynamic-regime-separator"></a>

### P3.5a — Fixed-Technology Activation & Funding Invariance

**Prepaid activation threshold.** With slack cash, the stationary project's strict economic gain is positive exactly when

$$H_G>C,\qquad
\lambda>\lambda_*=\frac{C(1-a)}{H_G-aC}. \tag{P35.3}$$

If $H_G<C$ no arrival rate rescues it; if equal, only $\lambda=1$ ties. Equality is not strict activation. This is a current-project threshold and is an optimal stationary activation rule only under this fixed-technology menu or a proved all-action certificate. P3.5b supplies the missing continuation when the technology changes.

**Funding invariance.** A fresh ordinary pipeline with outlay rate $w$, collection lag $d$ and guaranteed mature net surplus $s>0$ needs $wd$ to start; an immediate inquiry needs $c+wd$. If $wd\le B_0<c+wd$, ordinary operation funds the inquiry no later than $d+(c+wd-B_0)/s$. Mature operation has no repeated fresh bridge charge. With cash $X\ge c$ beyond its current bridge, reserve $M=\lceil c/s\rceil$ refill periods after each completed protocol and settlement. Actual settled inquiry cash $Y_n\ge0$ satisfies

$$X_{n+1}\ge X_n-c+sM+Y_n\ge X_n. \tag{P35.F}$$

The invariant survives arbitrarily many failed inquiries. For the conservative policy that maintains the diagnostic observation clock through $T$ even after commercial expiry, idle time after expiry has no extra charge and qualification counts commercially only when live. A cycle has $L=T+d+M$, finite mean $(1-\lambda)/\lambda+d+M$, and $q_\beta=E[\beta^L]<1$. IID regeneration of opportunities, stakes and evidence gives positive commercial qualification probability, positive long-run attempt/qualification rates, and policy value $\Delta_{\rm rec}/(1-q_\beta)>0$ when (P35.3) holds. An earlier expiry reset changes the cycle law and must be priced separately.

The core surplus is guaranteed after all diverted-resource and working-capital requirements. Expiry is opportunity-specific; permanent enterprise failure or loss of future opportunities invalidates renewal. Positive expected NPV alone does not ensure solvency without refill, insurance or finance. This construction proves existence and rules out optimal permanent abandonment where a profitable funded opportunity remains reachable; it does not optimize cadence. [Proofs A.5.4–5](PROOFS.md#a54-dated-finance-and-ordinary-receipt-borrowing).

### Primitive Dormant Region P35.D: all admitted routes are priced

A constructive nonempty region can retain real, bounded cost improvement. Its ordinary core is already viable: a mature pipeline with $L=0$, spendable $B\ge0$, and a feasible ordinary cash plan. Normalize $\beta=1/2$, no expiry or collection lag, and one distinct recipient cohort per inquiry with a single collectible receipt at most $3$. The available procedure archive has pairs $(c_m,\lambda_m)$ with $1/2\le c_m\le\bar c<\infty$ and $0<\lambda_m\le1/8$. Each fresh project requires setup completed before any admissible natural, perturbed or purchased test is generated: nonrefundable instrumentation $c_m$ and an exclusive slot with economic opportunity cost $1/2$, hence $C_m=c_m+1/2\ge1$. Ordinary and retained ordinary procedures earn the same declared core-plus-slot flow $r_{\rm op}$; known-error rollback earns $r_{\rm op}-\ell$, $\ell\ge0$, so its residual is $-\ell$. Ordinary core operation supplies fixed guaranteed cash $s>0$; the baseline includes the ordinary best use of the slot. The exclusive interface permits at most one instrumented or pending cohort at a time; complete or abandon it before a new start. Only one evidence-producing action can use the slot each date. There is no free same-date draw followed by a test reservation after observing its outcome.

| Admitted action | Actual date of cost / receipt | State transition |
| --- | --- | --- |
| Operate, wait or retain a saved procedure | Ordinary collections follow their fixed schedule; no inquiry cost until a new start | Cash grows; archive and useful-record cap unchanged. No prospectively admissible record is banked for a future tag |
| Start with current or retained procedure; sample naturally | Pay $c_m$ cash and sacrifice slot value $1/2$ before initiation draw; later natural draws have no extra cost | Live draw succeeds with $\lambda_m$; a miss leaves the paid protocol active. A qualifying record pays at most $3$ once |
| Roll back or deliberately perturb | Rollback chooses any saved pair. A genuinely fresh perturbation costs $q_{\rm pert}\ge3/4$ cash/resources now, after setup if not already paid | Reserve today's slot; obtain a guaranteed useful record next date, with receipt at most $3$. Repeating a known error creates no new receipt |
| Buy reference / outside test | Pay $q_{\rm ref}\ge3/4$ now, at initiation or a later active decision date | Guaranteed fresh tagged record next date; no simultaneous natural draw; one-use cohort tag prevents resale or reuse |
| External turnkey provider / competent joint lab | May implement any of the same contingent schedules at zero-rent dated resource prices, including a possibly stronger preparation technology already at the cost floor. Immediate guaranteed-next-date package has prepaid total price $c_P+1/2+q_P\ge7/4$ | Same rights, single cohort stake, slot ordering and receipt bound; contingent payment can redistribute funding, not create extra resource surplus |

All available providers, including the joint lab, face these stated instrumentation/slot and fresh-test resource requirements; this is a primitive technology restriction, not a conclusion about external providers in general. The provider can implement the entire adaptive internal program, including reference purchase after misses. Fees are resource costs plus zero rent; fees within the claimant system cancel on consolidation. There is no extra resale market, subsidy, claimant stake or faster unpriced laboratory.

Success can append $m^+$ with $c_{m^+}=(c_m+1/2)/2$ and $\lambda_{m^+}=\lambda_m/2$; failure retains the archive. Thus cost improvement is genuinely caused by the procedure but cannot cross the primitive floor; all retained/rollback choices remain in the displayed bounds. Fresh tags and stakes reset between cohorts without cross-cohort informational spillovers. Cash and resource constraints only remove actions from this generous menu.

**Conclusion.** At any already-paid active protocol, additional attainable receipt net of later test costs is at most $U=3/4$: sampling is bounded by $3/8+(7/16)(3/4)=45/64<U$, either fresh test by $-3/4+(1/2)3=U$, waiting by $U/2$, and abandonment by zero. A new internal or outsourced program satisfying these resource bounds therefore has increment at most $-1+U=-1/4$. The concrete state $B=2,c=1/2,\lambda=1/8,s>0$ funds the reference and turnkey routes yet strictly prefers no new inquiry. The dated supersolution also covers pending tests and receipts; already-sunk protocols can have positive continuation, so they are not mislabeled zero-value idle states. A.5.3 proves that all archive transitions preserve the primitive bounds, ordinary residuals are nonpositive, and no adapted combination of these actions creates positive total value. With voluntary participation and no provider claim to an additional stake, this is **total system dormancy for the declared claimant/stake system**, not just zero internal starts.

For the broader parameter region $q_{\rm ref},q_{\rm pert}\ge1/2$, the bound $U\le1$ gives weak dormancy; strict inequalities give strict dormancy with the other bounds unchanged. At the exact outside-test boundary $q_{\rm ref}=1/2$, a fresh-reference program can tie. With a cheaper feasible record market at $q_{\rm ref}=1/4$, B2's deviation is

$$-1-\frac14+\frac12\,3=\frac14>0,$$

requiring only $c+q_{\rm ref}=3/4$ cash when $c=1/2$. It leaves this dormant region. Likewise a feasible turnkey price below $3/2$ for guaranteed next-date receipt $3$ can support profitable external inquiry while internal attempts remain zero: **internal dormancy is compatible with an active system**. These prices must be supported by the supplier's actual technology and participation.

<a id="why-this-is-a-dynamic-result"></a>

### All-histories dormancy certificate for richer state spaces

Separately, under additive noninterfering cohort accounting, bounded stakes/costs, at most one start per date and no unpriced later effect on already-started receipts, the tower property gives

$$J(\pi)\le E\sum_k\beta^{\sigma_k}\Delta_{\rm rec}(\mathsf s_k), \tag{P35.4}$$

when ordinary-action residuals are nonpositive. A forward-invariant set on which **every admitted deviation-reachable full margin** is nonpositive is a sufficient Bellman supersolution certificate; strict margins exclude every policy with a start of positive probability. This certificate does not establish membership from today's margin. P35.D proves one region from explicit primitives; for richer menus every reference, contracting, renewal and technology-improvement escape must be checked. In particular, a negative myopic margin is not a stopping rule for P3.5b.

### P3.5b — Two-Generation Recursive Activation & Profitable First Loss

Two fresh cohort opportunities occur at dates zero and one, with matched executor, evaluator, evidence access, rights, stakes and ordinary alternatives. Only qualification of the first procedure changes the **next inquiry technology**, holding all other next-inquiry primitives fixed: $c_1(m^+)<c_1(m_0)$ or $e_1(m^+)>e_1(m_0)$. The first cohort's incremental standalone value is $\Delta_0$ and qualification probability is $e_0$; failure retains $m_0$. With immediate date-1 evidence, zero next-cohort collection lag and no further cohorts, put

$$W_1(m)=\left[\theta_1 e_1(m)G_1-c_1(m)-h_1v_1\right]_+.$$

The same second opportunity is available at date one whether the firm starts or skips cohort zero; cash is slack on both branches. The **frozen-procedure control** runs the same first inquiry with matched cash, outcome and timing, but withholds the improved procedure's effect on the next inquiry. Backward induction gives the start advantage over skipping:

$$\mathcal A_0=\Delta_0+\beta e_0[W_1(m^+)-W_1(m_0)]. \tag{P35.R}$$

Start strictly iff $\mathcal A_0>0$; at equality it ties. The pure cost reduction or yield increase weakly dominates the retained procedure; with other tradeoffs instead use $W_1(m^+)=\max\{W_1(m_0),[\text{new procedure margin}]_+\}$. The causal technology change distinguishes this model from merely labeling identical repeated projects as successors. The Bellman decomposition itself is standard.

**Profitable first loss.** If $\Delta_0<0$, myopic dormancy fails exactly when the continuation premium exceeds $-\Delta_0$. If $\beta e_0\Delta W_1\le-\Delta_0$, recursion cannot produce a strict gain in this two-generation menu; with a known upper bound $\overline{\Delta W}_1$, the same inequality using that bound certifies no rescue. A zero yield or zero technology premium gives no rescue. This is a first-start threshold for the full priced continuation, not a claim about unmodeled later generations. Total two-generation dormancy also requires $W_1(m_0)=0$; otherwise the firm can skip now and inquire at date one.

B3 has $\beta=1/2$, $G_0=G_1=4$, $\theta=e_0=e_1=\lambda=1$, $h v_{\rm op}=3/2$, $c_0=c_1(m_0)=3$, and $c_1(m^+)=1$. Then $\Delta_0=-1/2$, $W_1(m^+)=3/2$, $W_1(m_0)=0$, and $\mathcal A_0=1/4>0$. Initial cash $4$ covers both outlays without counting either receipt. The frozen procedure optimally abstains at both dates. Exact rescue requires $\Delta W_1>1$; equality ties.

**Dated completion and cash extension.** For a common, publicly determined next-opportunity date $\tau\ge1$, let $Q$ denote first-procedure qualification by that date, $X_\tau^{start},X_\tau^{skip}$ the full cash/receivables/evidence states, and $\Delta_0^{dated}$ all first-cohort incremental receipts/costs at their actual dates. Under matched interim opportunities, the exact common-clock comparison is

$$\mathcal A_0=\Delta_0^{dated}
+E\!\left[\beta^\tau\{W_1(X_\tau^{start},m_Q)-W_1(X_\tau^{skip},m_0)\}\right],
\quad m_Q=m^+\ \text{on }Q,\ m_0\ \text{otherwise}. \tag{P35.RD}$$

Every continuation obeys pathwise cash prefixes before each outlay; an uncollected or merely expected receipt does not fund it. $W_1$ prices only later opportunities, so first-cohort receipts already in $\Delta_0^{dated}$ enter the continuation **budget**, not a second reward. With matched non-procedure states and slack cash the extra term reduces to $E[\beta^\tau 1_Q\Delta W_1]$. Deterministic date-1 completion is sufficient, not necessary, for this to equal $\beta e_0\Delta W_1$. With binding cash it includes an additional state/funding effect, potentially negative. If starting changes the next-opportunity clock or prevents intervening alternatives, compare the complete semi-Markov Bellman action values; do not force a common clock or substitute a mean wait. [Proof A.5.8](PROOFS.md#a58-two-generation-recursion-dated-completion-and-cash).

<a id="b3-qualified-history-timing"></a>

**Qualification, not universal completion, fixes the date-1 premium.** Under a common clock, the date-1 formula also holds when every qualifying history completes at date one and non-qualifying histories have the same continuation value as waiting, with no change to the opportunity or cash clock relative to the $m_0$ control. For constant $\Delta W_1>0$, $e_0>0$, $\tau\ge1$ and $0<\beta<1$, the precise equality condition is $\Pr(Q,\tau>1)=0$ (A.5.8). For example, probabilities $1/2,1/4,1/4$ on $(\tau,1_Q)=(1,1),(2,0),(3,0)$ make failure timing random while giving premium $1/4=\beta e_0\Delta W_1$ at $\beta=1/2,\Delta W_1=1$. The first-cohort term is still its actually dated $\Delta_0^{dated}$; it equals the original $\Delta_0$ only when that accounting is unchanged. Random qualifying completion dates or a starting-induced opportunity/cash-clock shift retain the full state-contingent Bellman comparison above.

**Scoped extension pointer — A.TAKEOFF.** The separate [A.TAKEOFF appendix](PROOFS.md#a-takeoff), **READY FOR SCOPED GATE B EXTENSION AUDIT**, extends the qualified-procedure mechanism to an optional sequence with a fully priced stopping test. In its exact prepaid witness, procedure cost falls fourfold per qualified generation yet the firm optimally stops at $n=3$. A fresh-cohort floor of $2/7$ per residual draw sustains every finite generation; a live-record supplier fee raises the floor to $2/5$. The result distinguishes finite economic depth, unlimited depth at vanishing calendar speed, and funded positive-speed recursion. Its cancellation, retry, fresh-recipient and cash assumptions are explicit, and B1's surviving-invoice boundary is retained. Its sequential menu does not replace P3.5b's common date-one opportunity or the closed-core statements.

<a id="cash-rich-dormancy-and-a-non-monotone-profitability-response"></a>

<a id="failure-only-learning-can-end-its-own-recursive-sequence"></a>

### Portable Cash-Rich Dormancy and exposure-sensitive stopping

For a general first useful-record time $T\in\{0,1,\ldots,\infty\}$ and a common independent preacceptance survival function $S(k)$,

$$\Phi=E[\beta^T S(T)]
=\sum_{k\ge0}\beta^kS(k)q_k\prod_{u<k}(1-q_u),\qquad
\Delta=H_G\Phi-C. \tag{P35.O}$$

Nonarrival contributes zero. If $T'$ is first-order stochastically later than $T$ and $\beta^kS(k)$ is nonincreasing, then $\Phi'\le\Phi$. Holding $H_G$ fixed and increasing $C$ reinforces the decline. This portable ordinal comparison does not require geometric arrivals or a power law. Cross-firm stochastic dominance is stronger than increasing hazards with age or a comparison of means. At $\beta=1/2$ without expiry, geometric $\lambda=1/2$ and deterministic $T=1$ both have mean one but $\Phi=2/3$ and $1/2$. With $C/H_G=3/5$, their signs differ.

In the geometric prepaid case, at fixed $H_G,a,c,h$,

$$\Delta'_{\rm rec}(z_{\rm op})
=\frac{H_G(1-a)}{(1-a+a\lambda)^2}\lambda'(z_{\rm op})
-hv'_{\rm op}(z_{\rm op}). \tag{P35.5}$$

More ordinary cash can coexist with a lower margin; a change in $G,\theta$ or other terms must also be included. A sign flip establishes stationary project dormancy; permanent all-action dormancy additionally needs P35.D or the certificate.

**Decomposed exact witness.** All units are constructed. Let $\beta=9/10,\delta_{\rm obs}=1/10,d=2,\theta=3/4,e_{\rm rec}=1/2,G=40,c=2,h=w=1$. Then $a=81/100$, $H_G=243/20$, and at $\lambda=1/2$, $R_{\rm rec}=1215/119$.

| Comparison | Held fixed / changed | Exact margins |
| --- | --- | --- |
| Pure opportunity cost | Fix $\lambda=1/2$; $v_{\rm op}:5\to10$, hence $C:7\to12$ | $382/119\to-213/119$ |
| Pure evidence starvation | Fix $C=12$; $\lambda:1\to1/2$ | $3/20\to-213/119$ |
| Combined operating change | $z_{\rm op}:5\to10$, $B=s=v_{\rm op}=z_{\rm op}$ and $f(z_{\rm op})=5/z_{\rm op}$, $\gamma=1$ | $103/20\to-213/119$; cash rises and evidence becomes scarcer |

The original two funded states changed opportunity cost only. The second row shows starvation is pivotal at the high-cost endpoint, whose threshold is $76/81$. In the combined row the donor's evidence rate changes directly; the separately exposed recipient stake remains fixed. These comparisons do not identify a real firm's parameters or price all external deviations.

For general generation-dependent primitives the candidate first weak standalone stop is

$$n_*=\inf\{n:H_{G,n}\Phi_n\le C_n\},\qquad\inf\varnothing=\infty. \tag{P35.S}$$

It is a permanent one-way tail only if later margins remain nonpositive along that technology path; it is an all-action stopping result only after defeating every other route and continuation premium. Generations count qualified successors, not attempts or calendar dates. Funding waits, failures and indifference alter those other counts.

For bounded $H_{G,n}$, positive cost floor and $T_n\to\infty$ in probability, $\Phi_n\to0$; eventual prepaid standalone failure follows. A common single-pool bound $G_n\le Nb f_n\to0$ gives a separate depletion route even with $\Phi_n=1$. For $\lambda_n=f_0^\gamma\eta^{\gamma n}$, $0<\eta<1,\gamma>0$, fixed $H_G>C$ and $\lambda_0>\lambda_*$, the one-way geometric first weak stop is

$$n_{\rm stop}=\left\lceil\frac{\log(\lambda_*/\lambda_0)}
{\gamma\log\eta}\right\rceil. \tag{P35.6}$$

Informative rollback, purchased references, lower successor costs or rising recipient stakes can defeat a tail. At a fixed live-event charge and $H_G>C$, every positive $\lambda_n$ still gives a positive margin, so prepaid finite-depth stopping does not carry over. [Proofs A.5.6–7](PROOFS.md#a56-ordinal-delays-and-decomposed-cash-rich-witness).

### Financing regimes and the ordinary-receipt exit

**Pledgeable ordinary collections.** In the original low-cash witness $B_0=s=v_{\rm op}=1$, $w=1,d=2,c=2$. Borrow $1$ at date zero against enforceable ordinary collections, thereby funding the $wd=2$ bridge. At date four repay a zero-profit lender $R=(10/9)^4=10000/6561<2$. Cash is $2-t$ on $[0,2]$, $t-2$ on $[2,4)$, and $t-2-R$ after repayment until date six. Thus $B_4^+=2-R>0$ and $B_6^-=4-R>2$; paying $c=2$ at date six leaves $2-R>0$. No successor receivable was pledged. This is a formal exit from the liquidity trap. Fair financing has NPV $1-\beta^4R=0$ and leaves the high-state $z_{\rm op}=10$ economic margin $-213/119$ unchanged under the same priced menu.

**Non-pledgeable ordinary collections.** One explicit institution is a senior covenant prohibiting new unsecured/junior debt and assignment of customer receivables, while allowing research paid from retained cash; no fresh equity or other funding action is offered. Then borrowing in the preceding paragraph is unavailable and the autarkic prefix (P35.2) binds. An unassignable receivable alone would not exclude unsecured borrowing; the full menu restriction matters. Paper 1's hidden validation action does not by itself rule out a loan secured on ordinary service. P1 retains the general contracting analysis.

<a id="sandbox-and-strategic-boundaries"></a>

### Joint-law uncertainty, sandbox and market boundaries

Under the declared IID perfect pre-release filter “useful iff $U\cap T$,” with all rights, admissibility and review gates satisfied on that intersection, the full-opportunity rate is $\lambda=j$. Sharp Fréchet bounds $j\in[j_L,j_U]$ yield signed-NPV bounds $[F(j_L),F(j_U)]$ for $F(j)=H_Gj/(1-a+aj)-C$. With identical marginals $1/2,1/2$, $H_G=3,C=1,a=1/2$, $j=1/8$ gives $-1/3$ and $j=3/8$ gives $7/11$; the full interval is $[-1,1]$. P3.3's unfiltered harmful-release payoff is a different experiment. [Proof A.3.5](PROOFS.md#a35-qualified-record-filter-and-sharp-p35-sign-bounds).

<a id="b7-additional-gate-monotonicity"></a>

**Additional-Gate Monotonicity & Sign-Reversal Note (P3.3 → P3.5).** If a downstream acceptance, safety or permission gate $G_{\rm acc}$ can reject a novel transferable record, set inclusion gives
$$\lambda_{\rm ev}=\Pr(U\cap T\cap G_{\rm acc})\le \Pr(U\cap T)=j.$$
Thus $j$ is only an upper bound unless the measured useful event already includes that gate on the **same full at-risk opportunity denominator**. Conditioning the denominator on accepted records does not supply the post-gate rate. In the nontrivial threshold domain $H_G>C$, at fixed $H_G,C,a$ and with cash feasibility checked separately, a sign-robust strict-investment certificate requires every admissible post-gate probability to exceed $\lambda_*$; absence of strict standalone gain requires all of them to be at or below it. The two-event Fréchet interval above remains sharp for its stated filter, where every $U\cap T$ record passes the other gates.

In the paper's benchmark $H_G=3,C=1,\beta=1/2,\delta_{\rm obs}=0$, an independent gate admitting one third of records takes $j=3/8$ to $\lambda_{\rm ev}=1/8$. Since $\lambda_*=1/5$, the prepaid margin reverses from $F(3/8)=7/11$ to $F(1/8)=-1/3$. Pre-gate evidence of a positive margin is therefore insufficient. [Proof A.3.5](PROOFS.md#b7-additional-gate-proof) · [Threshold A.5.2](PROOFS.md#a52-threshold-algebra-and-domains).

At $\theta=1,\lambda=1,v_{\rm op}=0,d=\delta_{\rm obs}=0$ with slack cash, P3.5a reduces to $e_{\rm rec}G>c$. Agent sufficiency also holds with binding constraints when its authorized interface represents them faithfully. All P3.5 derivatives and priced-menu comparisons hold rivals, demand and market/rights terms fixed. A.COST's withdrawal example has firm-1 profit $17/4$ at charge $3/4$ and $35/4$ at charge $5/4$, with its own entry unchanged. Responding rivals can change stakes, capture and feasible contracts. No industry response, globally reoptimized equilibrium correspondence or optimal perpetual-recursion cadence is established.

<a id="p36-recursive-duopoly"></a>

## P3.6 — Recursive duopoly: cheaper inquiry can eliminate procedure production

**READY FOR SCOPED GATE B EXTENSION AUDIT.** This extension of [P3.5b](#p35b--two-generation-recursive-activation--profitable-first-loss) solves a specified two-firm continuation game. The restricted P3.1–P3.5 + A.COST core remains **GATE B CLOSED (cdbc497)**. All numerical quantities below are synthetic normalized witnesses; no capture share, qualification cost or entry response is empirically estimated.

The economic distinction is between buying a study that qualifies current service and buying a pilot that improves the procedure for the **next** study. A cheaper common inquiry input can make conventional rival entry credible, remove the latter study's monopoly return, and induce every equilibrium to abandon the recursive pilot. [Appendix A.COST](#appendix-acost--common-charges-and-complete-contingent-policies) continues to apply against a fixed rival policy; P3.6 prices the rival's response.

### Primitives and complete continuation

Within P3.6, $x,y$ are signed monetary pilot gains, $t$ is a monetary certification disadvantage, and $H_0,H_1$ are opportunity costs. These local names do not replace the common economic state, time index or resource-capacity notation; their cross-paper aliases are recorded in the handoff.

At date zero two identical firms simultaneously pilot $P$ or skip $S$. A pilot pays cash $c$, sacrifices operating value $H_0$, and collects contracted service cash $s$ before date one, on qualification success and failure alike. Its standalone increment is $d_0=s-H_0-c$. The contract prepays all commercial margin on its installed obligation through date one; continued coverage is mandatory with zero subsequent margin. The pilot receives no later conventional-entry payoff. With independent probability $q=\lambda_{\rm ev}e_{\rm rec,0}$ it acquires a publicly certified, usable successor that reduces its next inquiry fee from $c$ to $c-\Delta c$, $0<\Delta c<c$. Here local $q$ is a qualification probability, not the execution policy $q_t$. The useful-record probability includes novelty, transfer and legal/customer acceptance on the full pilot-opportunity denominator. Failure retains the old procedure.

At date one, after public certification, a skipper may pay $c$ for a conventional study and enter ordinary service. Its gross payoff is $b$, reduced by $t\ge0$ against a certified pilot; this study grants current access but produces no successor. Installed pilots are already active suppliers. Each active supplier then chooses whether to buy a separate inquiry, paying its current procedure fee and opportunity cost $H_1$. Its incremental expected gross stake is $J_k=\theta_k e_{\rm rec,1}G$, for one ($k=M$) or two ($k=D$) active suppliers, with $0<\theta_D\le\theta_M\le1$. Commercially active suppliers remain competitors even when they decline this optional inquiry. Assume $J_M-H_1<c$, so the old inquiry is unprofitable in every terminal market structure. The conventional-service payoff and optional inquiry stake are distinct components of the declared game.

**Capture-share boundary.** Monopoly and duopoly capture shares are exogenous reduced-form primitives. Standard business-stealing stage games can satisfy the required ordering $\theta_D<\theta_M$; P3.6 neither derives a full demand/price microfoundation nor claims that such a model generates the exact witness shares. Their values and the separation of conventional service from the optional inquiry are maintained assumptions.

All inquiry charges are prepaid, with no later event/flow invoices. Initial cash is $B\ge c$; no borrowing is available. A pilot must satisfy $B-c\ge0$ and $B-c+s\ge c-\Delta c$ before a successful successor's optional inquiry. Skippers fund entry before collecting its receipts. Opportunity costs are not second cash bills. Define

$$L_0=[b-c]_+,\quad L_1=[b-c-t]_+,\quad
I_B=\mathbf1\{B-c+s\ge c-\Delta c\},\quad
W_k=I_B[J_k-H_1-(c-\Delta c)]_+.$$

Against a sole qualified pilot, entry has probability $u=1$ if $b-c-t>0$, $u=0$ if it is negative, and any sequentially rational $u\in[0,1]$ on equality. Write $W_{\rm sole}=(1-u)W_M+uW_D$. With a common one-period spacing and discount factor $\beta$, the pilot gains against a skipper and a pilot are respectively

$$x=d_0+\beta(qW_{\rm sole}-L_0),\qquad
y=d_0+\beta\{qW_D-[(1-q)L_0+qL_1]\}. \tag{P36.G}$$

For strict entry continuations and nonzero gains, backward induction gives the complete root SPE correspondence:

| Gain against $S$: $x$ | Gain against $P$: $y$ | Root equilibrium pilot choices |
| --- | --- | --- |
| $x<0$ | $y<0$ | $(S,S)$ uniquely |
| $x>0$ | $y<0$ | $(P,S)$, $(S,P)$, and symmetric mixing $p=x/(x-y)$ |
| $x>0$ | $y>0$ | $(P,P)$ uniquely |
| $x<0$ | $y>0$ | $(S,S)$, $(P,P)$, and symmetric mixing $p=x/(x-y)$ |

Here $p$ is the probability of piloting. [A.6.DUOPOLY](PROOFS.md#a6-duopoly) proves the terminal and off-path incentives and supplies the full identity-specific correspondence at ties. In particular, with $b-c>0>b-c-t$, $d_0<0$ and funded continuation, a sole pilot is strictly attractive exactly when $qW_M>L_0-d_0/\beta$. If also $y<0$, qualification supports monopoly capture in the two asymmetric pure equilibria, while the mixed equilibrium retains both zero- and two-pilot realizations.

### Exact common-cost reversal and study-count invariance

Fix $\beta=3/4$, $B=10$, $s=6$, $H_0=9/4$, $b=41/8$, $t=1/2$, $H_1=0$, $\Delta c=3$, $q=e_{\rm rec,1}=1$, $G=10$, $\theta_M=31/80$, and $\theta_D=3/40$. Thus $J_M=31/8$, $J_D=3/4$. Cut only the common inquiry charge from $c=5$ to $c=4$, including the conventional study; keep the procedure saving $\Delta c$ fixed. Initial cash alone covers every relevant two-invoice combination.

| Quantity | $c=5$ | $c=4$ |
| --- | ---: | ---: |
| Pilot's standalone margin $d_0$ | $-5/4$ | $-1/4$ |
| Conventional entry margin against certified rival | $-3/8$ | $5/8$ |
| Qualified continuation $(W_M,W_D)$ | $(15/8,0)$ | $(23/8,0)$ |
| Root gain pair $(x,y)$ | $(1/16,-5/4)$ | $(-35/32,-23/32)$ |
| Root SPE | Two asymmetric pure; symmetric $p=1/21$ | $(S,S)$ uniquely |
| Expected recursive pilot starts | $1$ in either pure; $2/21$ in the mixed SPE | $0$ in every SPE |
| Expected improved follow-on studies | $1$ in either pure; $40/441$ in the mixed SPE | $0$ in every SPE |

At the high cost, a pure-equilibrium pilot takes a first-period loss, qualifies the cost-reducing procedure and conducts the sole profitable follow-on inquiry. At the low cost, the rival would enter after a unilateral pilot, so that pilot never starts in equilibrium; both firms instead qualify conventionally. **Each high-cost pure recursive outcome and the low-cost dormant outcome contains exactly two paid studies:** one pilot plus one improved follow-on versus two conventional qualifications. The common cost cut changes study composition, specifically whether a study improves how the next study is conducted. This is an undiscounted count; A.COST's objective-weighted counts and total expenditure are different objects. The decline in expected recursive starts holds for every high-cost equilibrium, including mixing.

**Two isolation controls.** First, at $c=5$ freeze the procedure improvement while holding service, certification, payments, data access and timing fixed. Both terminal procedure margins are negative, and $(x,y)=(-43/32,-5/4)$: no pilot survives. Second, at $c=4$ hold a rival skipper to its old complete withdrawal policy: enter after no certified pilot, withdraw after a sole certified pilot, and skip the unprofitable old inquiry. Retain the deviator's new conventional outside option $L_0=9/8$. Its low-cost pilot gain is then **$+17/16$**. This second comparison fixes a rival policy; it is not a low-cost equilibrium. The next-study technology creates the original premium, and the changed entry response removes it.

The reversal is a result for this common-input, limited-portability, prepaid game. A subsidy confined to recursive studies need not change conventional entry. Equal capture values $W_M=W_D$, independently priced registration, costless exit/re-entry, portable licensing or negotiated contracts require a different continuation calculation. The proposition does not sign total R&D spending, welfare, execution productivity, or a general AI subsidy. Priority and empirical validity remain open in the scoped extension audit. [Proof](PROOFS.md#a6-duopoly) · [Exact verifier](verify_p36_duopoly.py).

## Appendix A.COST — Common charges and complete contingent policies

Against fixed rivals, take a finite common game tree with perfect recall, identical feasible policies/chance laws over a cost interval, and risk-neutral additive monetary payoff. Let $n_{it}\ge0$ be the designated attempt count. The surcharge enters payoff only as $-c\,d_t^{obj}n_{it}$, with objective-consistent nonnegative weights $d_t^{obj}$; every other payoff component is independent of $c$. Then

$$V_i^\sigma(c)=A_\sigma-cN_\sigma,\qquad
N_\sigma=E_\sigma\sum_t d_t^{obj} n_{it}.$$

Use $d_t^{obj}=\beta^t$ for discounted cash flows and $1$ for undiscounted terminal wealth without cash carry. The complete-policy best response is the finite maximum of these affine values: continuous, nonincreasing, convex and piecewise affine. At costs $c_1<c_2$, adding the two optimality inequalities proves $N^*(c_1)\ge N^*(c_2)$, with counts for any chosen optimizers. Research at an individual date need not decline.

A fixed complete policy's optimality region is the intersection of all inequalities $A_\sigma-A_\tau-c(N_\sigma-N_\tau)\ge0$. For a fixed behavioral profile in a finite perfect-monitoring game, the equilibrium region intersects the analogous one-shot inequalities at **every history**, including off-path histories. Backward induction proves subgame perfection. Fixed-probability supported actions can remain indifferent on an open interval only if their continuation intercepts and weighted counts coincide. Changing probabilities are not fixed mixing. Private information requires beliefs and a specified equilibrium concept.

P3.5 extends the reasoning with a stopped-sum dormancy certificate and cash-feasible continuation, not by applying convexity through changing finance menus. Regular fixed supports of two-player matrix continuation games remain rational functions when their payoff entries are rational and the indifference systems nonsingular, regardless of support size. More players, degeneracy or different primitives require additional branch analysis. [Full proof and strategic counterexample A.6](PROOFS.md#a6-common-cost-and-strategic-boundaries).

<a id="relation-to-the-funded-embodied-null"></a>

<a id="7-what-is-ready-for-independent-review"></a>

## 7. Contribution grades, ownership and empirical limits

These are restricted analytical results and an identification design. Neither their algebra nor the revision establishes priority as general microeconomics. The [independent report](../../reviews/recursive_firm_referee.md) supplies the objections; the [response memo](../../reviews/recursive_firm_response.md) maps each to an argument or retained boundary.

| Result | Closest named comparators / what is already established | Retained contribution grade |
| --- | --- | --- |
| P3.1b | Cohen–Levinthal; Stiglitz and Sah–Stiglitz; Zollo–Winter; STOP, AIDE² and Luo et al. already treat learning capacity, routines that change routines, or controlled improver comparisons | **Candidate design contribution:** post-production passage under common receiving state, all-assigned artifact value, and explicit availability/productivity decomposition. Priority unverified; no observed causal lift |
| P3.2b | Gittins, Keller–Rady–Cripps and Cohn–Ghahramani–Jordan already study allocating scarce experiments or informative observations | **Candidate model-specific comparison:** profitable source-work expansion crowds recipient evidence when $ku'>-k'u$ in the declared mixed interior. No global corner or endogenous-price claim |
| P3.3b | Standard partial identification and selective-observation logic, including Hui–Walter and Manski, already warn against inferring latent structure from insufficient observations | **Candidate model-specific result:** source-versus-recipient audit crossing and sharp dependence bounds under the declared payoff/filter. No general identification priority |
| P3.1a,c; P3.2a; P3.3a,c,d | Standard option value, value of information, change of clock and observational equivalence | Restricted formalizations and measurement boundaries |
| P3.4 | Grossman–Hart, Langlois and Jacobides–Winter already explain control, capability and changing market costs | Two-arrangement switching application and fixed-pair timing result; supplied arrangement payoffs, not an ownership theorem against every feasible partner |
| P3.5a, P35.T/D and P3.5b | McDonald–Siegel, Pindyck, Jovanovic–Nyarko, absorptive-capacity and learning-to-learn models already price irreversible investment and continuation | Restricted timing, funding and stopping formalizations; P3.5b now makes next-inquiry technology endogenous to a qualified procedure, without claiming a new Bellman identity |
| A.COST and all P3.5 market comparisons | Cabral–Riordan already models strategic learning competition; Farboodi–Koh–Xia and Imas–Koh–Legg supply production-data/capability/organization mechanisms | Fixed-rival boundaries and applications; no solved industry response or globally reoptimized recursive economy |
| P3.6, separate extension scope | Strategic learning competition, entry–R&D interaction and business stealing are antecedents; the pinned Ext-2 comparison preserves their priority boundaries | Candidate finite-game equilibrium result: common-cost reversal in procedure production, two isolation controls and undiscounted study-count invariance. **READY FOR SCOPED GATE B EXTENSION AUDIT**; exogenous capture shares and no full demand microfoundation |
| A.TAKEOFF, separate extension scope | Discounted stopping, renewal and learning-to-learn are antecedents; the pinned Ext-1 comparison preserves their priority boundaries | Candidate priced stopping/renewal extension: finite economic depth versus calendar speed and attained fresh-cohort thresholds under the stated billing, opportunity and affordability menu. **READY FOR SCOPED GATE B EXTENSION AUDIT** |

Source links, versions and the limits of the prior-art comparison remain in [the referee report, B8](../../reviews/recursive_firm_referee.md#b8--fixed-rivals-and-economic-novelty--strategic-boundary-upheld-priority-claim-unearned) and [Lane 3 positioning](LANE3_HANDOFF.md#b-gate-b-referee-brief-for-an-independent-author). These grades accept its priority objection; they do not turn a short literature comparison into proof of originality. P1 retains contracting, pledgeability and procurement foundations. P2 retains portfolio/design and fixed-deadline learning results. P3.4 varies persistence at fixed organizational lags, whereas P2.2 varies the deadline. CANON wording changes are proposed to Lane 4, not made here.

The unchanged [Robin packet](operational_anchor_robin.json) supports **Layer 1 execution only**. All **22 parameter entries remain null**; its two null layer outcomes and missing source-byte hash are additional unknowns. Selected training failures do not estimate the live useful-record denominator. The source does not distinguish prepaid versus event billing or identify even the sign of a project margin. P3.1 lacks versioned successor artifacts, source assignment, common-recipient post-production passage and complete third-cohort outcomes. P3.5 lacks joined dates for commitment, admissible evidence, expiry, qualification, collections, ordinary opportunities, pledgeability and refill. The revised canonical P3.1b design governs any future interpretation of the packet's older proposed experiment; its source observations remain unchanged. New data collection and causal estimation belong to Gate C.

The historical FUNDED_EMBODIED null remains a separate frozen finite-game result; its attribution to these new parameters stays null. Papers 1–2, the referee's text and the Lane 4 Symbotic–Walmart packet are unchanged. The analytical proofs establish the stated restrictions; the Fraction checker verifies exact witnesses and identities, not general proofs or empirical validity. **Restricted core: GATE B CLOSED (cdbc497). P3.6 + A.TAKEOFF: READY FOR SCOPED GATE B EXTENSION AUDIT. Gate C remains pending.**
