# P2.J1 · Equilibrium secondary access and the first paid site

**Named appendix to [Canonical Paper 2](The_Production_of_Capability.md), Track C candidate. Pending independent scoped Gate B+C audit.** Input is remote `main` at `8b951d979a64deffdf945b28a1d6cad57c2c1059`. The signed P2.4 result and [A.6](PROOFS.md#a6-access) remain unchanged. The market below endogenizes its later-access price within a specified competitive institution; it does not endogenize every hardware price or prove a general durability theorem. All amounts and examples are synthetic, in the core's common present-value numeraire.

## J1.1 · A two-vintage secondary market

At the later access date, a replacement cohort has received new-vintage machines and can release old-vintage machines. There is mass $M>0$ of potential old-machine suppliers. Supplier $x$ has reservation value $s+x$ from its best retained use or immediate disposal, where $s>0$ and $x$ is uniform on $[0,\kappa M]$, with $\kappa>0$. Thus the density of reservation premia is $1/\kappa$. This is a competitive continuum, not a monopolist assigning an access price.

A fraction $h\in[0,1]$ of machines can physically transfer to the required installation on time. Conditional on that compatibility, fraction $b\in[0,1]$ carries the required transferable operating and data-use licence. Both eligibility indicators are independent of $x$. Define $e=hb$. Hardware can be saleable without its licence being transferable. Data-use authority must have been granted by the relevant rights owner; physical ownership does not create it.

An eligible machine supplies one access shift and then has residual disposal value

$$S=(1-d)s,\qquad 0\le d\le1.$$

The terminal outside sector has a competitive, perfectly elastic demand at this residual processing value. The parameter $d$ is loss of salvage value over the shift; it does not change the diagnosis or training yields during that shift. A retaining supplier's $s+x$ is its **total** value, including terminal $S$: equivalently, it receives current use value $ds+x$ plus $S$. Terminal salvage is not added a second time to its reservation value. Reconditioning and qualification are already feasible for eligible machines. Any additional common per-transfer real cost can be added to the reservation cost below, but it is zero in the stated economy.

Let $P$ be the gross purchase price before the shift and $p=P-S$ the net cost after terminal resale. A supplier sells precisely when

$$P\ge s+x\quad\Longleftrightarrow\quad p\ge ds+x.$$

Set $c=ds$. A competitive intermediary earns $p+S-P=0$ on a sale-and-return transaction. The same amount can therefore be quoted as a one-shift access rental. Neither $P$ nor $p$ is an assumed quote. They must clear the market.

Incoming users have mass one and values $v$ uniform on $[0,1]$ for this additional access, net of their best current-vintage alternative. Each purchases at most one unit. Values and eligible supplier premia are public, or each agent simply optimizes at the anonymous price. Quality and lawful permission are verifiable. No adverse-selection discount, financing shortage or strategic withholding is imposed. For $0\le p\le1$,

$$D(p)=1-p,\qquad Q_s(p)=e\min\{[p-c]_+/\kappa,M\}.$$

The old fleet and the newer cohort's baseline contracts are fixed before this market opens. There is no additional new unit, licence grant or rival experiment that yields equivalent access before the window closes. The target does not admit service by a substitute subcontractor, and no separately traded qualification, report licence or customer-admission credential reproduces the focal decision before the deadline. If any such route exists, its optimized price must join the outside-option comparison and can further lower the first-build premium. These are explicit dated capacity and nonassignability assumptions of this extension, not an assertion that used machines are the only possible competitor in an industry.

**Connection to the focal P2.4 firm.** The focal firm is a negligible price taker alongside these users. Its special target's reuse permission gives direct access value $A_0=0$ when denied and $A_1=1$ when allowed, exactly as in P2.4. This permission applies to its target records through either access route; it is distinct from the portable equipment licence indexed by $b$. Conditional on eligibility, the acquired route delivers the same timing, service slot, local diagnosis, training permission and acceptance as direct access. The focal firm can pay gross $P$ before recovering $S$; there is no cash constraint.

The focal firm's early qualification is a personal, nonassignable relationship, not a saleable claim on this secondary pool. Its own first-generation machine is committed to the core's dated service arrangements and cannot be released or sublet to this market during the access window. Its eventual disposal proceeds are common components already netted out of the core's first-factory payoffs. Only rival machines retired at the vintage transition supply $Q_s$. A standard focal build may acquire the eligible substitute for the same single service slot; it cannot add a second paying order or rent its idled unit elsewhere. These restrictions prevent both an extra resale windfall and an unpriced opportunity cost of deploying one's own machine. If the focal machine or relationship is fully tradable, re-solve the first-stage payoff menu; the formula below cannot simply be reused.

## J1.2 · Price, trade and exact cutoffs

**P2.J1(a), competitive access price.** Suppose $e>0$ and $c<1$. There is a unique market-clearing net access price and quantity:

$$p_{\mathrm{used}}^*
=\max\left\{\frac{\kappa+ec}{\kappa+e},\ 1-Me\right\},
\qquad Q^*=1-p_{\mathrm{used}}^*,
\qquad P^*=S+p_{\mathrm{used}}^*.$$

They satisfy $c<p_{\mathrm{used}}^*<1$ and $0<Q^*\le Me$. The first term is the price when only some eligible owners sell. The second is the price required when all eligible supply is used. Capacity binds exactly when $1-c\ge M(\kappa+e)$, allowing equality at the boundary.

**Proof.** In the interior supply segment, $1-p=e(p-c)/\kappa$ gives the first term. This solution is below the capacity limit exactly when $(1-c)/(\kappa+e)\le M$. Otherwise all $Me$ eligible machines sell and clearing requires $1-p=Me$, giving the second term. In that case the price covers the highest eligible reservation cost: $1-Me\ge c+\kappa M$. Taking the maximum selects the applicable segment. Demand is strictly decreasing and supply weakly increasing, so there is only one crossing. Both candidate terms are below one; the interior term exceeds $c$ and is positive. Sellers below the reservation cutoff strictly prefer sale, those above it strictly prefer retention, and buyers act according to $v\ge p$. A null set of indifferent agents does not affect trade. Gross-price equality $P^*=S+p^*$ rules out profitable intermediary arbitrage. This proves competitive optimality and clearing, including the capacity corner. $\square$

When $e=0$, no machine carries the full equivalent bundle. When $c\ge1$, no positive measure of eligible machines has a reservation cost below buyers' maximum value. Both cases have zero equivalent-access trade. A unique transaction price is then **undefined**; a nonexistent market is not assigned a measured infinite price. Physical machines may still trade without the relevant rights. If the focal firm has no other timely equivalent route, its first build retains the full $A$ in these cases. At $c=1$ the measure-zero zero-surplus trade possibility has the same continuation value.

**P2.J1(b), first-site choice.** With an active market, standard obtains $[A-p_{\mathrm{used}}^*]_+$ and the directly qualified first build retains

$$a=A-[A-p_{\mathrm{used}}^*]_+=\min\{A,p_{\mathrm{used}}^*\}.$$

The signed core's induction gives $I_1(a)=\min\{1+a/2,2\}$ and hence

$$\Delta_{\mathrm{site}}=-\frac18+\frac14\min\{A,p_{\mathrm{used}}^*,2\}.$$

With target reuse denied, $A=0$ and $\Delta_{\mathrm{site}}=-1/8$. With reuse allowed, $A=1$ and the active-market difference is $-1/8+p_{\mathrm{used}}^*/4$. An unusual first site is strictly preferred if and only if $p_{\mathrm{used}}^*>1/2$. In terms of primitives, a weak preference for the routine site is equivalent to the two simultaneous inequalities

$$\kappa\le hb(1-2ds),\qquad Mhb\ge\frac12.$$

Both strict inequalities give a strict routine choice. Equality in at least one, with the other weak inequality satisfied, gives indifference. Violation of either gives a strict unusual choice. In the active market, the first inequality already requires $ds<1/2$. Thus plentiful machines alone do not suffice if retaining them is too valuable, and cheap individual machines do not suffice if transferable eligible supply is scarce. With no equivalent route and permission allowed, $a=1$ and the original $+1/8$ is recovered.

**Proof.** The market does not depend on a negligible focal firm's earlier site choice. It therefore replaces the scalar $f$ in the signed A.6 comparison without changing either stage's information clock. The two displayed primitive inequalities are respectively the conditions that the interior and capacity terms of $p^*$ are at most $1/2$. Taking a maximum preserves precisely this conjunction. The zero-trade cases retain $a=A$ because a zero-surplus or unavailable alternative adds no continuation. $\square$

The word *distortion* here means the departure from the first-site ranking when future reuse is denied. It does not identify an inefficient allocation. The firm can be correctly pricing a real future benefit. A welfare claim needs the market participants' surplus and the costs of any rights policy.

### Exact witnesses

Fix $s=h=M=1$ and $\kappa=1/6$ unless a row says otherwise. Keep target reuse allowed, $A=1$.

| Secondary institution | $d$ | $b$ | Net price $p^*$ | Terminal salvage $S$ | Gross price $P^*$ | Quantity $Q^*$ | First-site difference |
|---|---:|---:|---:|---:|---:|---:|---:|
| Portable rights; ample compatible fleet | $1/8$ | $1$ | $1/4$ | $7/8$ | $9/8$ | $3/4$ | $-1/16$ |
| Interior cutoff | $5/12$ | $1$ | $1/2$ | $7/12$ | $13/12$ | $1/2$ | $0$ |
| Restricted portable rights; supply exhausted | $1/8$ | $1/4$ | $3/4$ | $7/8$ | $13/8$ | $1/4$ | $1/16$ |
| No transferable equivalent licence | $1/8$ | $0$ | Undefined; no equivalent trade | $7/8$ | Undefined | $0$ | $1/8$ |
| Full one-shift depreciation | $1$ | $1$ | Undefined; no positive-volume trade | $0$ | Undefined | $0$ | $1/8$ |

The first row derives the former reduced-form net access cost $1/4$ from equilibrium. Its gross price is $9/8$, not the core's illustrative 1, and its residual receipt is $7/8$, not $3/4$. Reproducing the *net* $1/4$ and the $-1/16$ ranking is the claim. Gross purchase and salvage receipts must not both be counted as resource costs. In every row with target reuse denied, the focal first-site difference remains $-1/8$.

## J1.3 · Rights unbundling as a commitment instrument

This corollary adds an upstream rights controller, which may be the OEM only if its contracts actually give it the relevant authority. It chooses before initial deployment between transferable bundling $b_B$ and a restriction $b_R<b_B$. A restriction can leave hardware resale intact while preventing some buyers from acquiring the complete access bundle. Hardware compatibility $h$, physical depreciation $d$ and the target's original owner's training grant $A=1$ remain fixed. Unbundling is relevant here only when a replacement licence cannot be bought before the deadline. Offering an equally timely licence at a competitive price would restore an outside route.

There are two economically separate assumptions. First, the chosen licence classes are binding through the access deadline: the controller secures affected parties' consent before deployment and cannot unilaterally grant replacement rights or reclassify a unit during the window. This may be implemented by vested rights and an independently controlled release protocol. A reversible announcement is not commitment. Second, the controller's net payoffs must justify choosing the restriction.

**Conditional build-margin comparison.** The OEM receives fixed incremental net contribution $0<w\le4$ on each early qualified specialized build. Its sale terms are already included in P2.4's extra build cost of 4; $w$ is not charged to the focal firm again. If two rights policies strictly cross the $p=1/2$ cutoff, the early specialized-build probability changes from $1/8$ to $3/8$, so the build-margin gain **per early operator** is $w/4$. Subtracting an additional own cost $K$ in those same per-operator units gives $w/4-K$ only when other controller receipts are held fixed. This is a conditional comparison for a small price-taking program. It is not a joint equilibrium of initial deployments, and aggregate receipts from a mass-one outside market cannot be subtracted from one negligible operator's gain. The following construction supplies consistent aggregate accounts and a genuine temptation to reverse the promise later.

### A dated relicensing temptation with aggregate accounts

For this additional synthetic corollary, set $s=h=M=1$, $d=1/8$, $\kappa=1/6$, and keep the mass-one outside demand with $v$ uniform on $[0,1]$. **Add a mass-one continuum of focal operators**, each with P2.4's first-site technology and independently drawn bottleneck and report outcomes. Each individual is nonatomic and takes the later competitive price as given; their aggregate demand is included in clearing. The two sets of buyers are disjoint. The continuum law of large numbers gives the displayed deterministic population shares. Target reuse is allowed, $A=1$.

The controller may open secondary licensing at a publicly fixed administrative tariff $\tau=1/8$ per traded unit or keep it closed. The tariff is binding through the access window and cannot be changed or negotiated; this corollary does not optimize monopoly royalties. Opening all eligible licences is feasible only without the binding restriction. Issuing a licence has zero additional controller cost. In the restricted regime the primary direct grants remain available but secondary licences cannot be issued. Hardware salvage and physical compatibility remain the same.

Let $q\in[1/4,3/4]$ be the population-average probability of a timely first report, determined by the mixture of initial routine and unusual sites. A mechanical state occurs with probability $1/2$. It has a standard first build precisely when the report was not timely. Hence the mass of uncovered focal buyers is

$$m_F(q)=\frac{1-q}{2}.$$

These buyers value equivalent access at 1 and buy whenever its all-in price is below 1. As in the core's access comparison, control-state operators cannot use this mechanical-state access and do not buy; already qualified operators use their personal direct grants. Their own machines remain committed and cannot enter rival supply. The reports, bottlenecks, outside buyers' values and old suppliers' reservation premia are independent. The source law and given sale terms are unchanged by the licence decision.

Write $u$ for the all-in user cost, $p_h=u-\tau$ for the seller's net hardware price, and $P_h=p_h+S$ for its gross sale price. Seller supply depends on $p_h\ge c+x$, so an opened market clears where

$$1-u+m_F(q)=\frac{u-c-\tau}{\kappa}.$$

For the stated parameters the solution is interior for every $q\in[1/4,3/4]$:

$$u(q)=\frac{\kappa[1+m_F(q)]+c+\tau}{\kappa+1}
=\frac{6-q}{14},\qquad
Q(q)=\frac{15-6q}{14}\in\left[\frac34,\frac{27}{28}\right]\subset(0,1).$$

In particular $u(q)\in[3/8,23/56]$, strictly below both the first-site cutoff $1/2$ and focal buyers' value 1. These inequalities verify the presumed focal purchases and the nonbinding supply cap. The seller and buyer optimality arguments of J1.2 still apply, now with the extra focal demand and the licence fee explicitly counted.

| First-site population already chosen | $q$ | All-in access $u$ | Quantity $Q$ | Seller net $p_h$ | Seller gross $P_h$ | Controller fee receipts $\tau Q$ |
|---|---:|---:|---:|---:|---:|---:|
| All routine | $1/4$ | $23/56$ | $27/28$ | $2/7$ | $65/56$ | $27/224$ |
| All unusual | $3/4$ | $3/8$ | $3/4$ | $1/4$ | $9/8$ | $3/32$ |

**No binding commitment.** After initial choices and builds are sunk, the controller strictly prefers to open licences: it receives $\tau Q(q)>0$ rather than zero, with no other continuation receipt or cost changing. Partial opening cannot improve fee revenue at this fixed positive tariff: enlarging the eligible pool weakly lowers $u$ and raises trade, so opening all is optimal. In particular, if a promise of closure induced all unusual first sites, subsequent opening earns $3/32$. The promise is time inconsistent. Anticipating opening, each nonatomic focal operator compares first sites at $u(q)<1/2$ and strictly chooses routine. Because the inequality holds for every mixture $q$, the unique no-commitment first-site population is all routine. The individual site difference there is $-1/8+(23/56)/4=-5/224$.

**Binding restriction.** A commitment that prevents secondary relicensing through the deadline leaves no equivalent outside access and gives each focal firm $\Delta_{\mathrm{site}}=1/8$. All choose unusual. Let $K_0\ge0$ be the controller's total own cost of making this restriction binding for the mass-one focal program; exclude licence revenues, which are now counted separately. All other own receipts and costs are equal between regimes. The controller's aggregate payoff difference between binding restriction and no commitment is

$$\Delta\Pi_{OEM}=\frac w4-\frac{27}{224}-K_0.$$

For $w=1$, commitment is strictly preferred exactly when $K_0<29/224$, and the two regimes tie at equality. At $K_0=1/16$ the gain is $15/224>0$. At $K_0=1/3$ it is $-137/672<0$, so the controller declines the commitment. The build margin, licence receipts and commitment cost all refer to the same mass-one program and its specified outside market. The late $3/32$ temptation and ex ante $27/224$ opportunity cost differ because licensing demand depends on the initial deployment choices.

This corollary establishes that enforceable licensing commitments can change the first paid site when a revocable promise cannot. It holds primary sale terms, the administrative tariff, the old fleet and the specified demand laws fixed. Allowing endogenous primary prices, monopoly royalty choice, renegotiation, new supply, separately traded admission credentials or controller ownership of the used fleet requires a different equilibrium. No claim about efficient restrictions, general optimal durability or an observed OEM's incentives follows. The result remains a candidate for independent scoped audit.

## J1.4 · Prior art, novelty boundary and empirical objects

Coase's *Durability and Monopoly* studies anticipated future supply and identifies contractual commitments, buybacks and leasing as ways to change durable-goods incentives. Bulow's *Durable-Goods Monopolists* directly makes secondhand markets, rental contracts, durability and investment consequential. Waldman's *A New Perspective on Planned Obsolescence* belongs to the established theory of incompatible vintages and obsolescence; the original referee already requires this comparison. This appendix claims no priority for the general ideas that secondary markets constrain sellers or that restricting later substitution can protect an earlier return. [Coase (1972), especially pp. 145–149](https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/e/7826/files/2017/11/durability-and-monopoly-coase-1qvw7hz.pdf) · [Bulow (1982)](https://www.journals.uchicago.edu/doi/10.1086/261058) · [Waldman (1993)](https://academic.oup.com/qje/article-abstract/108/1/273/1898538) · [Waldman (2003), author's durable-goods survey](https://pubs.aeaweb.org/doi/10.1257/089533003321164985) · [Signed P2 referee scope](../../reviews/autonomous_firm_referee.md#limits-for-lane-4-in-canonmd-and-gate-c)

The candidate additional implication is narrower: at fixed local diagnosis and first-build technology, a market-clearing price for hardware **plus timely lawful access** determines whether a future training permission changes the first paid site. The separating objects are salvage loss $d$, transferable compatible supply $Mh$, licensed portable supply $Mhb$, the owners' retention-value slope $\kappa$, and the nonmarketable direct relationship. The exact sign region distinguishes a scarcity problem from a high-retention-cost problem. The rights-policy corollary shows a possible causal path from a dated portability commitment to an earlier diagnostic deployment. It does not solve the Coase conjecture or a general joint equilibrium of primary prices, durability, entry and initial deployments. The aggregate relicensing corollary solves its specified initial site choices at fixed primary sale terms and a fixed administrative tariff.

The Intuitive Surgical packet supplies institutional facts about retained vintages, operating and usage-based leases, compatibility, and trade-in/reconditioned systems. It does not identify $d,s,h,b,\kappa,M$, equivalent access prices, first-site counterfactuals or the OEM objective in this model. All such mappings remain unidentified; no empirical packet null is filled by these witnesses. A usable test needs dated quotes and realized resale receipts for the same configuration, qualification and rights, the eligible pool and competing demand, and an observed choice between initial sites. A bare hardware resale price cannot be substituted for $p_{\mathrm{used}}^*$.

## J1.5 · Verification scope

The compact combined [journal verifier](verify_p2_journal.py) checks the displayed rational witnesses, demand–supply equality in the interior and capacity segments, net-to-gross resale accounting, the primitive sign cutoffs, denied/permitted target rights, and the aggregate relicensing/commitment comparisons. The proof above establishes the parameter region; finite witnesses do not replace it. No solver, oracle, NumPy run or historical omnibus replication is needed. Author derivation and arithmetic QA do not close Gate B or Gate C.
