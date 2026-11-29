# Paper 1 — scoped proofs and counterexamples

**GATE A CLOSED / GATE B REVISION READY FOR INDEPENDENT RE-REVIEW.** Gate B remains open; Gate C pending. This appendix is subordinate to the sole [canonical manuscript](README.md), uses its assumptions, and supersedes inconsistent legacy admissions/observability wording for the current restricted core. Source pins and dispositions are in [SOURCE_DISPOSITION.md](SOURCE_DISPOSITION.md). All displayed numerical witnesses are synthetic. No solver/oracle or NumPy sweep is used.

The <200-line [Fraction verifier](verify_paper1_core.py) checks the named rational identities, declared best-response inequalities and counterexamples below. It does not estimate parameters, search for equilibria or prove the infinite-domain statements by finite testing. Those statements follow from the arguments here. Assertion labels are stable anchors for the response memo.

## A0. Primitives and scope

**F.MPK.** $\mathcal J_{mr}$ compares two feasible service programs with the same original offers and other resources, using a specified dispatch rule. It is a definition, not an assertion that each service coordinate is nondecreasing in capital. The illustrative Leontief restriction $Y=\min(D,aK,bH^{free})$ shows why robot capacity, support and demand require separate observations.

**F.COL.** Write $M=q_1\sum_j\beta^{\ell_j}\lambda_{fj}\tau^{learn}_{ji}$, with all marginal values and attempt opportunities held fixed. The incremental value per attempt is $(M-\omega)z-\kappa z^2/2$ on $[0,1]$, $\kappa>0$. Strict concavity gives the interior FOC $M-\omega-\kappa z=0$; one-sided derivatives give the clipped solution, including boundaries. If attempts are zero the intensity is irrelevant; if attempts or values respond to intensity, this objective is not the correct one. `F.COL` checks a declared interior and both corners.

The stationary valuation in README §2.3 is the geometric sum of per-period margin $\pi$ received first at commissioning date $d$ and surviving each subsequent period with probability $1-\delta$: $\sum_{t\ge0}\beta^{d+t}(1-\delta)^t\pi-P$. Its convergence requires $\beta(1-\delta)<1$. Actual financing charges must be included in margin or other dated outlays once; fixed working principal is not a free source of those charges. `F.VALUE` checks the closed form and a zero-margin boundary.

## A1. Cash-time conservation and attainability

**Proposition P1.F-CASH (F.CONS/F.BND).** Assume each start occupies the same nonnegative deterministic, integrable balance profile $b(s)$, zero at negative ages. Let $O(t)=\sum_n b(t-\tau_n)$, with start times $\tau_n$, and $m=\int b(s)ds<\infty$. Over horizon $T$, exchange the nonnegative sum and integral:

$$\int_0^T O(t)dt=\sum_n\int_0^T b(t-\tau_n)dt.\tag{A1.AREA}$$

Each project wholly accounted for contributes $m$. If starts per unit time converge to $i$ and carry-in/carry-out balance-area corrections are $o(T)$, divide by $T$ to obtain $\overline O=im$. Alternatively a stationary finite-intensity start process gives $E[O(t)]=im$ by integrating its intensity against $b$; no independent-spacing assumption is needed for that mean identity. Hard cash feasibility $O(t)\le W$ implies $im\le W$. Eligibility and crew ceilings give the other necessary bounds in (F.BND).

**Why equality needs another premise.** Integration loses peak and integer constraints. To attain a proposed rate, exhibit a sequence satisfying (F.PEAK), eligible arrivals, crew commitments and all dated payments. With continuous divisible mass at constant rate $i$, unlimited prehistory or a permitted startup, occupancy is $i\int b=im$. If eligible demand and crew service are correspondingly divisible and uniform and no other constraint binds, the minimum rate is attained. Financing fees must be funded by the separately modeled operating account. Contractual credit changes dated available balances and has its own repayment obligation; it is not implied by a cash-time budget.

For $m=0$ the mean inequality does not constrain starts. A bounded nonnegative balance profile has zero area only when zero almost everywhere, but a zero-duration or simultaneous-settlement payment can still require cash at its commitment date. Keep all dated cash tests in that case.

**Discrete theorem F.DISC.** Let $w>0$, integer $d\ge1$, integer starts $n_t\ge0$, and return the full principal before new starts on date $t+d$. Each sliding $d$-date window obeys

$$\sum_{\ell=0}^{d-1}n_{t-\ell}\le Q:=\lfloor W/w\rfloor.\tag{A1.WINDOW}$$

Summing these inequalities over many dates gives $di\le Q$ after bounded boundary terms vanish. Attainment: choose nonnegative integers $r_0,\ldots,r_{d-1}$ summing to $Q$ and set $n_t=r_{t\bmod d}$. Every sliding window sums to $Q$, so peak occupancy is $wQ\le W$ and mean rate is $Q/d$. A uniform random phase over the $d$ residues is stationary under integer date shifts. From an empty system, omitting prehistory only reduces early occupancy; the same limiting rate is attainable. Consequently $i^{max}=Q/d$. Under the theorem's abundant-demand/ample-crew assumptions, $i^{max}=W/(wd)$ iff $W/w$ is an integer.

**B8 exact witness.** Type A has $(W,w,d)=(3,1,2)$. Set periodic residues $(1,2)$: occupancy is $1(1+2)=3$ at every date, rate $3/2$. Type B has $(3,2,1)$: every date obeys $2n_t\le3$, hence $n_t\le1$; the constant schedule 1 attains rate 1 and occupies 2. Both have $m=2$ and simple charge $(1/4)2=1/2$. Every installation is individually affordable. Balanced stationarity thus does not repair the rejected equality. `B8.CASH` verifies periodic occupancy, conservation, rates and pricing, including the infeasible two-job B peak of 4.

**Derivative boundary.** Only where actual admissions equal a differentiable, uniquely binding branch of the fluid minimum can one differentiate it. Cash binding gives $\partial_hi=-Wm'/m^2=-i\partial_h\log m$. Profitable demand binding gives $\nu F'(v)v'$; crew binding gives $\partial_h S^{inst}$. Lumpy $\lfloor W/w\rfloor/d$ can be locally flat or jump, so substituting $1/m$ for the actual derivative is invalid. No sensitivity formula is claimed at a regime change.

## A2. First-generation path accounting

**Proposition P1.F-NET.** Work in a fixed locally differentiable regime of actual feasible admissions, including all relevant prices, rights and policy responses in the coefficients. Let $x_t,h_t,w_t$ denote perturbations of active capital, validated methods and available revolving funds. Survival matrices are diagonal $S_K,S_h,S_w$ with entries in $[0,1)$; $D_X=I-S_X$. The linear accounting is

$$x_{t+1}=S_Kx_t+\mathsf Ux_t+\mathsf Ch_t+\mathsf Fw_t,\quad
h_{t+1}=S_hh_t+\Lambda x_t,\quad
w_{t+1}=S_ww_t+\mathsf Px_t+\mathsf Rh_t.\tag{A2.STATE}$$

Recovered working principal is excluded from the new retained-cash maps $\mathsf P,\mathsf R$. Define $A=(\mathsf C\ \mathsf F)$, $E=(\Lambda^\top\ \mathsf P^\top)^\top$ and the block matrix

$$M=\begin{pmatrix}S_h&0\\\mathsf R&S_w\end{pmatrix}.\tag{A2.BLOCK}$$

Suppress induced descendants during first-generation attribution. A source surviving $s$ periods emits $ES_K^s$ into auxiliary states; after $u$ further periods these states are $M^uES_K^s$. The first-generation starts at lag $\ell$ are

$$\mathsf G_\ell=\mathsf U S_K^{\ell-1}+\sum_{s+u+2=\ell}A M^u E S_K^s.\tag{A2.LAG}$$

Because the survival blocks have spectral radii below one, the geometric sums converge and

$$\sum_{\ell\ge1}\mathsf G_\ell=[\mathsf U+A(I-M)^{-1}E]D_K^{-1}.$$

The inverse's diagonal blocks are $D_h^{-1},D_w^{-1}$ and its lower-left block is $D_w^{-1}\mathsf R D_h^{-1}$. Substitution gives (F.NET). The same accounting can contain signed local responses; no Perron, stability or growth implication is inferred here. We do not differentiate a relaxed finance bound in an unattainable lumpy regime.

**B8 network nonidentification.** With one-period lives, one type and $\mathsf U=\mathsf R=0$, the only auxiliary paths arrive at lag 2 and total $\mathsf C\Lambda+\mathsf F\mathsf P$. Taking those two products as $(1,0)$ or $(0,1)$ gives the same dated one-start impulse. This is observational equivalence of these records, not a claim that the underlying productions or contracts are identical. Identify paths using separate production requirements, permitted qualification changes and dated payer balances. `B8.NET` checks the two distinct decompositions and a nontrivial scalar four-path sum with geometric lives.

The historical source's lag acceleration, spectral amplification, Poisson-cohort limit, physical-capital adjustment and upstream elasticities remain historical restricted support. They are not newly promoted claims or implicitly checked by this revision. Source disposition is explicit; endogenous organizational redesign routes to Paper 3.

## A3. Funding cuts, directed learning and contracts

### A3.1 Fixed-bundle funding and learning thresholds

Construct a flow network with source-to-payer capacities $B_{a,0}$, payer-to-payer capacities $\tau_{ab}^{pay}$ and payer-to-sink capacities $k_a$. A cut with payer subset $U$ on the sink side has capacity $B_0(U)+\tau^{pay}(\operatorname{in}U)+k(U^c)$. Every cut is at least total required bills iff (P11.FC) holds. The standard max-flow/min-cut theorem then supplies a flow saturating all bills. Conversely summing payer feasibility over $U$ cancels internal transfers and yields that inequality. The proof is for the given single commitment date, with no borrowing or transfer cost not already modeled. A new ordinary factored invoice enlarges dated cash; a restricted lab payment changes the admissible contract and resource destination.

For two payers and only supplier-to-operator transfer $\tau$, the three cuts are $B_S\ge k_S$, $B_O+\tau\ge k_O$ and $B_S+B_O\ge k_S+k_O$. If they hold, transfer $\max(0,k_O-B_O)$; the supplier can still pay its bill. This proves sufficiency without a flow search. `B1.CUT` checks deficient and repaired cases.

Substitute $k_a(e,j)=k_a(0)-\ell_a(j)e$ with $\ell_a\ge0$ and nonnegative bills throughout the admitted interval. Each cut becomes $D_U\le eL_U$. A positive $D_U$ with $L_U=0$ makes the intersection empty. Otherwise each positive loading gives a lower bound and their maximum, clipped at zero, is necessary and sufficient, provided it is within $\bar e$. This is (P11.LEARN). `B1.LEARN` checks zero-loading impossibility, operator threshold 1, broad threshold 2, a domain failure and pooled equal-saving cash 13. The historical extra demand-intercept partition is retained as scoped source support, not a newly promoted theorem.

The combined-return reversal is algebra: subtract $\pi_H^0$ from $\pi_L^0+g_L$ when only $L$ supports a positive implemented continuation. Pooling or another feasible contract may restore $H$. Aggregate value cannot select a mutually preferred initial agreement when recipients disagree.

### A3.2 The ordinary-invoice witness

Under $H$, factor advance 1 gives commitment cash $(5,2)$. Paying $(2,2)$ leaves $(3,0)$ and service receipts $(5,5)$ give $(8,5)$. The invoice's face 1 is paid to the factor at maturity, not added again to the operator. Under $L$, no factor is needed; $(2,2)-(2,2)+(5,5)+(0,1)=(5,6)$. Totals 13 and 11 differ by the same 2 as their net-of-common-invoice values 12 and 10. Against no-project $(5,2)$ under $H$, both participants gain. Across implemented sources the operator prefers 6 under $L$ to 5 under $H$. `B1.INVOICE` checks all these accounts, the factor's zero profit, and the distributional disagreement.

### A3.3 Implementation lemma and the distinct records

Let $0\le\ell\le k_O$ be payment for a complete enforceable run delivered directly to the lab, not transferable to the operator. Let $a\ge0$ be unrestricted advance, $f_O$ be an advance against ordinary invoice face $A_O$, and $z(Z)\ge0$ be the admissible bonus. Each ordinary receipt is pledged at most once. Relative to keeping that invoice and no project, the operator's honest expected gain is

$$a+v_O+\bar z_{run}-(k_O-\ell)-(A_O-f_O).\tag{A3.O}$$

After commitment, diversion instead yields $a+\bar z_{fallback}-(A_O-f_O)$; subtracting gives $v_O+\Delta_z-(k_O-\ell)$. Thus (P11.IC) is necessary and sufficient for a strict choice between these two funded actions. Expected supplier gain is $v_S-k_S-a-\ell-\bar z_{run}$; its nonnegativity and (A3.O) give (P11.IR). Commitment needs (P11.CASH) and settlement needs all pathwise cash prefixes. These tests characterize this two-action menu, not arbitrary contracts or equilibrium bargaining.

Equality of the full joint distribution of enforceable $Z$ under both actions gives equality of $E[z(Z)]$ for every integrable admissible function, hence zero differential incentives. Matching only one component, such as shipment, is insufficient. Unrestricted advances and action-invariant factoring cancel in the action comparison. Direct complete-run procurement reduces the privately avoidable outlay and restricts diversion. A later conditional release cannot supply missing earlier money unless another source bridges it.

For $(B_S,B_O)=(5,1)$, $(k_S,k_O)=(1,2)$, $(v_S,v_O)=(4,3/2)$:

- Advance 1 yields validation advantage $-1/2$ despite sufficient cash.
- Retaining the missing 1 in escrow until a later pass leaves only 1 when 2 must be paid.
- Direct run payment $\ell=1$, $a=0$ leaves private outlay 1; operator gain $1/2$, supplier gain 2.
- Advance 1 and perfect run bonus $3/4$ yield IC margin $1/4$, operator IR gain $5/4$, supplier IR gain $5/4$. Supplier commitment 2 leaves 3, covering the bonus in every path. The original perfect pass certificate is equivalent only because run implies pass surely and fallback never passes in that special witness.

`B2.MENU` checks cash, strict incentives, IR, retained supplier liquidity and late-escrow failure.

**Weak certificate impossibility in the stated menu.** Let $\Pr(+\mid run)=3/4$ and $\Pr(+\mid fallback)=5/8$. Then $\Delta_z=(z_+-z_-)/8$. Strict IC requires spread $>4$. Under nonnegative bonuses,

$$E[z\mid run]=z_-+(3/4)(z_+-z_-)>3.$$

Supplier IR permits only $v_S-k_S-a=2$. Therefore no such nonnegative bonus menu implements strictly. The bound 3 is the unattained infimum under strict IC; at spread 4 incentives only tie. Fines, bonds, different records or direct run procurement are outside this impossibility. `B2.SIGNAL` checks the likelihood gap, minimum spread/cost and failed participation.

### A3.4 Renewal boundary

Let $\delta\in[0,1)$. In each period the supplier may advance 1 or abstain. Reliable execution is observed by both parties but unverifiable to a court. With validation, gains are $(2,1/2)$; diversion gives the operator 1 immediately and the relationship terminates. At cooperative histories, operator honesty is optimal iff

$$\frac{1/2}{1-\delta}\ge1,\quad\text{strictly iff }\delta>1/2.\tag{A3.RENEW}$$

Equivalently, $\delta(1/2)/(1-\delta)\ge1/2$ compares future rent to temptation. The supplier obtains positive continuing gains; in punishment, the operator diverts any one-off restart, so no advance and fallback are mutual best replies within this menu. This constructs a relational equilibrium, not a renegotiation-proof outcome. With identical distributions of every signal usable for continuation, the exhibited differential continuation term is zero and this construction cannot induce effort. At $\delta=2/3$ the lost continuation is 1. `B3.RENEW` checks the strict witness and the equality threshold. Relational incentive provision is established prior art.

## A4. Pricing, procurement and information

### A4.1 The complete two-price game

Demand is $q_i=7-2p_i+p_j$; profits are $(p_i-c_i)q_i$, with $(c_1,c_2)=(0,1)$ and $p_i\in\{2,4\}$. Capacity requires ability to serve all demand attracted by the quote against either rival quote. At capacity 4, firm 1 cannot quote 2 (demand 5 or 7); at capacity 8 it can. Rival capacity 8 always suffices. Both sell their own quantities, so there is no award tie-break.

Substitution gives the four payoff pairs in README §4.1. On failure firm 1 quotes 4 and rival payoff 9 from 4 exceeds 7 from 2. On success firm 1 prefers 2: $14>12$ and $10>4$; rival then chooses 2 because $5>3$. This establishes the stated unique outcome in each public state, with no equilibrium search. Their firm-1 difference is $10-12=-2$, versus fixed rival $14-12=2$. `B4.PRICE` checks the demand/capacity and all listed comparisons.

The report must arrive before quotes become irrevocable. A buyer's technical assessment after simultaneous technical/financial submission cannot enter the earlier price information set. Qualification could still affect eligibility or subsequent contractual settlement; neither is the P1.2 price mechanism without prior disclosure or a specified repricing stage.

### A4.2 Private information and noisy reports

Firm 1's success/failure actions remain 2/4 under private information because its success action is dominant. At posterior $\mu$, the rival's expected returns are $9-6\mu$ for 4 and $7-2\mu$ for 2. Their difference is $2-4\mu$, giving (P12.SWITCH). At a fixed rival quote or mixture, increasing success improves expected return because success adds either 2 or 6. For hidden procedures, this is a unilateral deviation at fixed rival information, not a comparison across arbitrarily changed equilibrium beliefs.

A binding announced $p$ gives $12+2p$ below $1/2$ and $4+6p$ above. At $1/2$, if the rival quotes high with probability $\alpha\in[0,1]$, firm-1 value is $7+6\alpha$. At $p=1/4$ and $3/4$ values are $25/2$ and $17/2$. `B5.PRIVATE` checks these quantities and fixed-information improvements.

With symmetric signal accuracy $q\in(1/2,1]$, Bayes' rule gives (P12.BAYES). For $0<p<1$ positive denominators make $\mu_+>1/2$ equivalent to $p>1-q$ and $\mu_->1/2$ equivalent to $p>q$. In the middle interval, success obtains rival-low payoff 10 with probability $q$ and rival-high payoff 14 with probability $1-q$, hence $14-4q$. Failure obtains rival-high payoff 12 with probability $q$ and rival-low payoff 4 with probability $1-q$, hence $4+8q$. The slope in $p$ is their difference $10-12q$. The two priors $2/5,3/5$ lie in that interval for both specified $q$ values. Their payoff changes are $1/5$ and $-1/5$, with slope zero at $q=5/6$. Below/above the interval the fixed high/low rival slopes are 2/6. At thresholds the rival can mix. `B5.NOISE` verifies the posterior thresholds, interval membership, conditional values and all three signs.

### A4.3 Competent alternative institutions

**Continuous quantities.** Inverse demand is $p_i=7-(2q_i+q_j)/3$. Each firm's profit is strictly concave in its own nonnegative quantity on its capacity interval. Positive best responses are $q_1=\min(K_1,(21-q_2)/4)$ and $q_2=\min(8,(18-q_1)/4)$. Their clipped slopes have absolute value at most $1/4$, so composing them is a contraction and any fixed point is unique. At $K_1=4$ the fixed point is $(4,7/2)$; at $K_1=8$ it is $(22/5,17/5)$. Direct substitution gives $38/3$ and $968/75$, differing by $6/25$. `B4.QUANTITY` checks both best-response systems, capacities and profits.

**First-price six-kit lot.** The buyer pays the winning bid, reserve 4; costs are 1 and 3 per complete lot, bid grid $\{0,1,2,3,4\}$, ties favor rival. Firm 1 is excluded at capacity 4. After success, at bids $(3,4)$ it earns 2. Lower own bids reduce margin; bid 4 loses the tie. The rival gets zero by bidding 3 or 4 and loses money winning below 3. These exhaust unilateral alternatives on the declared five-bid menu and prove the stated Nash equilibrium. `B4.AUCTION` checks those declared deviations; it is not a solver or a search over equilibria.

**Second-price lot.** A winner receives the competing bid, capped by reserve 4 (the reserve applies when no other eligible bid exists). For fixed other bid, bidding below own cost can only add loss-making wins and bidding above cost can only remove nonnegative wins, giving weak dominance of truthful cost under this procurement rule and tie convention. Bids $(1,3)$ pay firm 1 3 and profit 2. We do not claim this theorem for capacity-constrained multi-parameter bid mechanisms.

**Eight-unit Vickrey procurement.** Firm 1's unit cost is 1, the rival's is 3 with capacity eight, and the standing outside source costs 4. Efficient allocation gives firm 1 its capacity $k\in\{4,8\}$. Others' cost without it is 24, versus $3(8-k)$ when it supplies $k$. The externality payment is $3k$, and profit $2k$ rises $8\to16$. `B4.VICKREY` checks both cases. These are changes in procurement institutions, not isolated changes in visibility.

## A5. Signed interaction, identification and sharp bounds

### A5.1 Identity and threshold

In (X.PROGRAM), accepting the one order whenever authorized, qualified and capacity-feasible is optimal because $v\ge0$ and declining yields zero. With binary OR qualification, adding $G$ contributes only if $H=1,L=0,T=1$ and routine coordination has not already qualified the order. Hence

$$J(0,1)-J(0,0)=vE[RW_0]-k_G,$$
$$J(1,1)-J(1,0)=vE[RW_1(1-S)]-k_G.$$

Subtract and expand $W_1(1-S)-W_0=(W_1-W_0)(1-S)-W_0S$. This proves (X.ID/X.CHANNELS) without independence. Nonnegative nested capacity gives nonnegative $D_+,D_-$. `B6.IDENTITY` checks the pointwise identity on every binary gate state with $W_0\le W_1$; this is a fixed truth-table verification, not a parameter sweep.

For $\rho>0$, condition on $R=1$ to obtain $\mathcal I=v\rho(b-a-j)$. The sign statement requires $v\rho>0$; if $v=0$ or $\rho=0$, all channel values vanish. The conditional law is not defined when $\rho=0$. `B6.THRESH` checks positive, negative, equal and zero-weight boundaries.

### A5.2 Sharp bounds and the actual missing overlap

Given $(b,s)$, the $(W_1,S)$ cell masses are $j,b-j,s-j,1-b-s+j$. Their nonnegativity is exactly $\max(0,b+s-1)\le j\le\min(b,s)$. For any such table, select $W_0\subseteq W_1$ of probability $a$, splitting atoms as permitted by the unconstrained probability law. Thus nesting imposes no extra restriction on $j$ beyond $a\le b$. Applying the decreasing affine map $v\rho(b-a-j)$ yields (X.BOUNDS).

For mechanism decomposition introduce $h_0=\Pr(W_0S=1\mid R)$. The complete six-cell conditional table is

| $(W_0,W_1,S)$ | Probability |
| --- | --- |
| $(1,1,1)$ | $h_0$ |
| $(1,1,0)$ | $a-h_0$ |
| $(0,1,1)$ | $j-h_0$ |
| $(0,1,0)$ | $b-j-a+h_0$ |
| $(0,0,1)$ | $s-j$ |
| $(0,0,0)$ | $1-b-s+j$ |

All cells sum to one. Nonnegativity imposes exactly $\max(0,a+j-b)\le h_0\le\min(a,j)$ in addition to the previous conditions. Conversely these inequalities make the table a valid law and attain every allowed $h_0$, including both endpoints. Then $D_-=v\rho h_0$ and $D_+=v\rho(b-a-j+h_0)$. If $s$ is not observed, one can choose any compatible $s\in[j,1-b+j]$; the $h_0$ bounds remain sharp given $(a,b,j)$. These are structural partial-identification bounds conditional on independently justified gate evidence. `B6.BOUNDS` verifies named endpoint tables and their marginals, including the nonidentification witness's full channel interval.

### A5.3 Both referee counterexamples

For eight equiprobable orders, $R=v=1$, let $W_0$ contain orders 1–4 and $W_1$ contain 1–6. With $S=\{1,7,8\}$, $j=1/8$ and $D_+=2/8,D_-=1/8$, hence $\mathcal I=1/8$. With $S=\{1,2,3\}$, $j=3/8$ and $D_+=2/8,D_-=3/8$, hence $-1/8$. Both have $(a,b,s)=(1/2,3/4,3/8)$. Independence would impose $j=bs=9/32$ and give $-1/32$; it is not licensed. `B6.MARGINALS` checks both laws. The original source's scaled version $v=8,k_G=4$ yields values $(0,0,1,2)$ and $(0,0,3,2)$, preserving its menu reversal.

For four equiprobable orders take $H=T=1,L=0$, $v=1$, zero early costs, $W_0=\{1,2\}$ and $W_1=\{1,2,3\}$. Since $G$ always qualifies, $J_P=0,J_G=1/2,J_{CG}=3/4$. Both $S=\{1\}$ and $S=\{3\}$ qualify one capacity-feasible order under $C$, so $J_C=1/4$. The former has newly feasible order 3 still needing grounding and order 1 redundant: $D_+=D_-=1/4$. In the latter, routine learning qualifies newly feasible order 3, and no previously feasible order has $S$: both terms are zero. In both, $a=1/2,b=3/4,s=j=1/4$; (X.MECH) gives the full sharp common interval $[0,1/4]$. `B6.CANCEL` computes every mean and mechanism separately before comparing them.

### A5.4 What added data identify

Independent randomized assignment with consistency, no cross-catchment interference and complete original-offer follow-up identifies $E[J_g]$ for each fixed program $g$. Subtracting these means identifies $\mathcal I$. It does not supply the joint law of $(W_0,W_1,S,R)$; the four-order construction proves nonidentification even without sampling error.

Under the reset-panel restriction in README §5.3, the audited paired vector is the same order's stable potential vector. Its empirical gate products therefore have expectations in (X.CHANNELS); no cross-world coupling is invented from marginal means. Stability, exact reset/common shocks, audit validity and no interference/carryover are substantive additional assumptions.

Alternatively, a separable routine-only program retains $W_0$ but replicates the relevant joint routine event, with the same incremental grounding cost $k_G$ in $C_RG-C_R$ and $G-P$. Then adding $G$ after $C_R$ gives $vE[RW_0(1-S)]-k_G$. Subtracting $G-P=vE[RW_0]-k_G$ gives $-vE[RW_0S]=-D_-$. This proves (X.EXTRA); $D_+=\mathcal I+D_-$ follows. `B6.EXTRA` verifies that the added pair distinguishes the two otherwise observationally equivalent four-order worlds. This is a sufficient restriction, not an assertion that an implementable physical experiment already exists.

### A5.5 Why the pure-channel signs do not aggregate

**B7 shared slot.** A single dated slot can serve A worth 1 only after G, or B worth 2 only after C. P yields 0, G chooses A, C chooses B, and CG chooses B with value $\max(1,2)=2$. All old options remain, costs are zero, but $\mathcal I=2-2-1+0=-1$. Standalone order-level interactions are zero; adding them ignores displacement.

**B7 pooled learner.** Four equally likely $(u,v)$ pairs produce parity $u\oplus v$. Given either bit alone, both parity values remain possible, so a certainty-required certificate is unavailable. With both bits, parity is known in all four states: isolated programs yield $(0,0,0,1)$ and interaction 1. This violates OR qualification. Pooling both informative checkpoints into every trial arm yields $(1,1,1,1)$ and observed interaction zero. `B7.SLOT` and `B7.XOR` check those finite counterexamples. Randomization units must contain shared crews and learners; fixed-program contrasts do not establish optimal returns of untried programs.

## A6. Evidence and frozen-game arithmetic

**B9.** The saved matched-service ledger gives $572=500+72$ and $908=500+272+136$; gap 336. Work is 360 versus $60+360=420$ person-seconds. Holding all other bills and service fixed, staff-invoice parity is $572-272-136=164$. The accounting identity is not proof of an executable roster or provider profit. Adding omitted cost pairs $(100,100)$ or $(500,100)$ gives gaps 336 or $-64$. Eight matched successes and six failures total fourteen; failed bounds remain null in the immutable record. `B9.ACCOUNTS` reproduces the arithmetic, not the workcell engine or a field experiment.

**B10 funded cash reduction.** At $h$ remaining dates, assume $B_i\ge h\bar C$. Current outlay is at most $\bar C$, receipts nonnegative; next cash is at least $(h-1)\bar C$. Induction funds every legal history and unilateral deviation. With additive terminal wealth and a fixed cash-independent continuation selector, inherited cash adds a constant to each player's choices and cannot change that selected noncash continuation. This does not characterize every history-dependent equilibrium. The archive has $120>4\cdot23$ and preserves two explicitly ranked pure selectors. Adjacent retained-probability comparisons are 413,584 gains, 239,456 ties, no losses **per selector**, totaling 653,040. No new enumeration or root replay is performed. A compact checker can validate the reported sum and conditional arithmetic; it cannot independently certify all archived comparisons.

For fixed actions, cost and continuation convention, $V(p)=(1-p)V_F+pV_S-c$, so subtraction gives (ARCH.PROB). With $V_F=45,V_S=42$ a probability increase $1/4$ loses $3/4$; setting the fixed-rival success continuation to 50 instead gives $5/4$. These are conditional off-path comparisons with selected continuation behavior. The selected root no-attempt null and the budget-stopped binding-cash task retain their different meanings. `B10.ARCHIVE` checks funded headroom, reported count arithmetic and the two signs. It does not rerun the frozen oracle or claim empirical frequency.

## A7. Prior art and reading boundaries

The references below grade the claims; they do not establish priority through citation count. The binary bounds are elementary joint-table bounds; Manski is cited for the partial-identification framework, not as the origin of this exact signed-overlap formula.

| Reference and inspected record | What has already been established / reading boundary | Paper 1 consequence |
| --- | --- | --- |
| Holmström and Tirole (1997), *Financial Intermediation, Loanable Funds, and the Real Sector*, QJE 112(3), 663–691, [published article](https://web.stanford.edu/~piazzesi/Reading/Holmstrom%26Tirole%20QJE%201997.pdf), [DOI](https://doi.org/10.1162/003355397555316) | Printed pp. 667–671 give borrower IC and pledgeable expected income; no reconstruction of the full intermediary equilibrium is claimed | P1.1 is an application of financing/agency constraints, not a new financing theorem |
| Holmström and Tirole (1998), *Private and Public Supply of Liquidity*, JPE 106(1), 1–40, [publisher abstract](https://www.journals.uchicago.edu/doi/abs/10.1086/250001), [author institution](https://www.tse-fr.eu/articles/private-and-public-supply-liquidity) | Abstract describes liquidity from claims/credit lines and liquidity constraints; the [NBER 5817 abstract](https://www.nber.org/papers/w5817) is the 1996 working-paper version, not a silently substituted publication | Ordinary invoice assignment and dated credit are competent alternatives; no replication of the source's aggregate liquidity equilibrium |
| Hart and Moore (1990), *Property Rights and the Nature of the Firm*, JPE 98(6), 1119–1158, [Harvard record](https://dash.harvard.edu/entities/publication/73120378-84b8-6bd4-e053-0100007fdf3b), [DOI](https://doi.org/10.1086/261729) | Publication abstract concerns ownership/control and incentives; full source proof not reconstructed here | Assigned validation authority and separate-firm escrow cannot establish optimal ownership |
| Levin (2003), *Relational Incentive Contracts*, AER 93(3), 835–857, [author article](https://web.stanford.edu/~jdlevin/Papers/RIC.pdf) | Self-enforced relational incentives and subjective performance are existing mechanisms; cited introduction/abstract, not a reproduction of optimal-contract theorem | Renewal is a valid boundary to the one-round claim, not a new theory |
| Colucci, Doni and Valori (2015), *Information Policies in Procurement Auctions with Heterogeneous Suppliers*, Journal of Economics 114(3), 211–238, [author institution abstract](https://flore.unifi.it/handle/2158/858100), [DOI](https://doi.org/10.1007/s00712-014-0405-5) | Buyer-observed quality and alternative pre-auction disclosure policies already studied; checked abstract, full equilibrium not reconstructed | P1.2 cannot claim first procurement-disclosure mechanism; supplier-payoff focus alone does not establish novelty |
| Haruvy and Katok (2013), *Increasing Revenue by Decreasing Information in Procurement Auctions*, POM 22(1), 19–35, [publisher abstract](https://journals.sagepub.com/doi/10.1111/j.1937-5956.2012.01356.x) | Laboratory design separately varies bidder-quality transparency and price visibility | Separating technical disclosure from bid visibility is not itself a new experimental idea |
| Manski (1990), *Nonparametric Bounds on Treatment Effects*, AER 80(2), 319–323, [published scan](https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf) | Observed treatment outcomes differ from latent counterfactuals; restrictions determine identification | P1.X1's signed overlap is application-specific; four means do not identify cross-arm mechanisms |
| Little (1961), *A Proof for the Queuing Formula: L = λW*, Operations Research 9(3), 383–387, [publisher](https://doi.org/10.1287/opre.9.3.383) | Finite stationary means yield an occupancy relation; checked original statement | Cash-time is conservation, not proof of an attainable indivisible schedule |
| Cabral and Riordan (1994), *The Learning Curve, Market Dominance, and Predatory Pricing*, Econometrica 62(5), 1115–1140, [bibliographic record](https://ideas.repec.org/a/ecm/emetrp/v62y1994i5p1115-40.html) | Historical cited scope: learning and strategic competition; full source mechanism/proof comparison remains uncompleted | No priority claim for linking learning and pricing; current-offer admissibility is the restricted question here |
| Milgrom and Roberts (1990), *The Economics of Modern Manufacturing: Technology, Strategy, and Organization*, AER 80(3), 511–528, [author institution](https://www.gsb.stanford.edu/faculty-research/publications/economics-modern-manufacturing-technology-strategy-organization) | Established technology/organization complementarity, abstract-level positioning | Cross-differences themselves have no methodological novelty |

Spence signaling, Milgrom/Verrecchia voluntary disclosure and Tirole entry/exit are **not solved here**: P1.2 takes disclosure rules as given. The referee's broader literature challenges remain legitimate limits on priority claims. Candidate empirical contrasts still require actual lawful case data; all absent field parameters stay null. None of these references converts Gate B or Gate C to a pass.
