# Paper 1 — scoped proofs and counterexamples

**Restricted core Gate B CLOSED at `de09eec`; candidate P1.J1–P1.J2 and bounded Gate C integration pending independent scoped review.** This appendix is subordinate to the sole [canonical manuscript](README.md). A0–A7 retain the signed core text byte-for-byte. A8–A9 contain new candidate proofs; A10 maps the unchanged evidence packets. Source pins and dispositions are in [SOURCE_DISPOSITION.md](SOURCE_DISPOSITION.md). All numerical witnesses are synthetic. No solver/oracle or NumPy sweep is used.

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

## A8. P1.J1 optimal binary-record financing

### A8.1 Contract class, outside option and cash dates

Use the primitives in README §5A.1. In particular $0\le W<I$, $C\ge0$, $p_1>p_0\ge0$, $\delta_J=c-v>0$ and $\Delta pR>\delta_J$. $I$ contains every cash bill; private effort cost $c$ is monetary-equivalent opportunity cost. The ordinary invoice is collectible even without a new project. An accepted contract pays the observable, nondivertible setup bill **surely** before the effort choice. The operator's alternative before acceptance is to keep $W+C$. The financier has elastic liquid capital at zero opportunity interest. All returns and transfers are in the same money numeraire.

Effort itself is unverifiable. The only informative admissible settlement record is binary $Z$, governing the separate project receipt $RZ$. Contractible ownership and priority allow each dollar of $C$ and $RZ$ to be assigned once. Limited liability means nonnegative operator residual financial wealth. This proof allows repayments of ordinary collateral to depend on $Z$; it does not assume the displayed menu in advance. Random payment noise revealed only after effort can be replaced by its conditional expectation under risk neutrality. A contract lottery revealed before effort is analyzed separately in A8.4.

For that lottery the lottery rule is committed **before acceptance**, but its draw is revealed only after the sure setup and asset commitment. The operator cannot reclaim its committed assets or impose interim participation after seeing an unfavorable draw. Randomization over whether to build at all, forfeiture of wealth in a cancellation/no-build branch, and post-draw withdrawal are outside this fixed-project financing economy. Additional informative records, monitoring, guarantees, direct procurement of effort and continuation rewards also change the institution; the signed P1.1 alternatives remain valid.

### A8.2 Necessity and optimal high-effort contracts

Let $D=I-W$ and let an arbitrary advance be $A=D+s$ with unspent funds $s\ge0$. Define $u_0,u_1\ge0$ as the operator's total residual financial wealth after settlement in each target state, including unused funds, ordinary collections and project compensation. Its effort difference is

$$\Delta p(u_1-u_0)-\delta_J.$$

Thus weak high-effort IC requires $u_1-u_0\ge b_{\min}=\delta_J/\Delta p$, and strict IC requires a strict inequality. Expected retained wealth is

$$E_1u=u_0+p_1(u_1-u_0)\ge p_1b_{\min}.$$

Expected financier collection is consequently at most

$$C+p_1R+s-E_1u\le C+p_1(R-b_{\min})+s=C+P_H+s.$$

Break-even needs at least $A=D+s$. Cancel $s$ to obtain $D\le C+P_H$, strictly for strict IC. An unnecessary advance, retained initial wealth and state-contingent collateral repayment cannot evade this inequality. Any guaranteed residual $u_0>0$ costs a dollar of pledgeability per expected dollar retained. The same bound applies draw by draw to a revealed lottery that implements high effort in every draw. Borrower participation under zero financier profit is $N=p_1R-I-\delta_J\ge0$.

For sufficiency choose $A=D$, $d=\min\{C,D\}$ and $b=R-(D-d)/p_1$. If $D\le C$, then $d=D,b=R$ and $\Delta pR>\delta_J$ supplies strict effort. If $C<D\le C+P_H$, then $d=C$ and $b\ge b_{\min}$, strictly when the funding inequality is strict. The financier collects $d$ plus $R-b$ on a pass, so

$$d+p_1(R-b)-D=0.$$

The operator's gain relative to its outside option is

$$-W-d+p_1b-\delta_J=p_1R-I-\delta_J=N.$$

Its unassigned ordinary invoice cancels against the ordinary invoice in the outside option; the loan advance is not counted twice. This is a competitive equilibrium: the operator receives the full incremental high-effort surplus, and another financier cannot give it more while breaking even. Since high effort produces more surplus than low effort by $\Delta pR-\delta_J>0$, a low-effort offer cannot profitably attract it where high effort is fundable. Contracts need not be unique.

At setup $W+D=I$. At settlement $d\le C$ and $0\le b\le R$, so the project receipt pays its own bonus after collection and ordinary claims never exceed their invoice. Failure requires no success bonus. The lender bears loss in low-receipt states but has no further payment obligation in this construction. A bonus payable earlier than the receipt is a different cash-prefix problem. No amount of expected repayment supplies missing earlier liquidity by itself.

### A8.3 Wedge, fixed-contract mixing and saving incidence

Subtract high-effort private NPV from the funding margin:

$$M_J=W+C+p_1R-p_1\delta_J/\Delta p-I
=N+W+C-\frac{p_0\delta_J}{\Delta p}.$$

This proves (J1.WEDGE). The excess rent $\omega_J=p_0\delta_J/\Delta p$ is positive when success can occur under fallback. If $p_0=0$, it is zero; if the whole target receipt does not induce effort, $\Delta pR\le\delta_J$, the present strict-incentive domain no longer holds.

An interior mixture of efforts under a **single fixed contract** needs $u_1-u_0=b_{\min}$. With high-effort frequency $\theta$, pass probability is $p_\theta=p_0+\theta\Delta p$ and maximum collection net of the excess advance is

$$C+p_\theta(R-b_{\min})\le C+P_H.$$

Since $R>b_{\min}$, equality at the funding boundary forces $\theta=1$ and $u_0=0$. This excludes mixing under one contract as a way around a high-effort funding shortfall. It does not exclude the different contracts in A8.4.

For the incidence comparison, reducing $I$ by $s$ raises $N$ and $M_J$ by $s$. Reducing $\delta_J$ by $s$ raises $N$ by $s$ and $P_H$ by $p_1s/\Delta p$, hence raises $M_J$ by that amount. Their difference is $p_0s/\Delta p$. This establishes the exact equal-NPV comparison with both contracts reoptimized.

In the declared synthetic witness, $p_1R=3$, $\Delta p=1/2$, $W=C=0$. Setup saving gives $(I,\delta_J)=(5/3,1)$, $N=1/3$, $P_H=3/2$ and $M_J=-1/6$. Its break-even candidate $b=4-(5/3)/(3/4)=16/9$ yields IC slack $-1/9$. Effort saving gives $(13/6,1/2)$, $N=1/3$, $P_H=9/4$ and $M_J=1/12$. Its $b=10/9$ returns $13/6$ to the financier in expectation and has IC slack $1/18$. Low-effort NPVs are $-2/3$ and $-7/6$. Crucially $P_H\ge p_0R=1$ in **both** arms, so A8.4 confirms that arbitrary revealed contract lotteries do not overturn this sign flip. Social NPV equals private NPV under the stated output-value/no-externality benchmark, not merely because $R$ is a receipt.

A smaller collateral comparison, holding $I=7/4$, $\delta_J=1$, $R=4$ and the same probabilities, gives $N=1/4,N_0=-3/4,P_H=3/2$. At $C=7/4$ ordinary factoring keeps $b=4$. At $C=1/2$ the target-sharing contract has $b=7/3$ and IC slack $1/6$. At $C=0$ the required $b=5/3$ violates IC by $1/6$ and funding fails. At $C=1/4$ the exact equality contract has $b=2$ and weak IC only. These cases keep invoice collateral separate from project value.

### A8.4 Complete envelope for revealed contract lotteries

Assume $N>0>N_0$ and retain the sure-setup and ex ante commitment conditions in A8.1. Set $P_0=p_0R$. A contract lottery inducing high effort with probability $\theta$ has total expected new surplus

$$N(\theta)=N_0+\theta(N-N_0).$$

Nonnegative financier profit and operator participation imply $N(\theta)\ge0$, so $\theta\ge\theta_{IR}=-N_0/(N-N_0)\in(0,1)$. In each high-effort draw maximum project repayment is $P_H$; in a low-effort draw it is $P_0$, attained by zero retained wealth. Therefore

$$D\le C+P(\theta),\qquad P(\theta)=P_0+\theta(P_H-P_0).$$

A draw inducing interior mixing under one contract cannot improve this bound. Its maximum project repayment is $p_\theta(R-b_{\min})$, whereas a lottery between minimum-retention high and zero-retention low contracts gives

$$P(\theta)-p_\theta(R-b_{\min})=(1-\theta)p_0b_{\min}\ge0.$$

Thus it suffices to consider lotteries between the two pure induced actions, including arbitrary original transfer menus. Averaging any excess advance cancels as in A8.2. Maximizing the affine $P(\theta)$ over $[\theta_{IR},1]$ yields

$$P_{LL}=\max\{P_H,P(\theta_{IR})\}.$$

This proves necessity of $D\le C+P_{LL}$ and the full no-project result when the inequality fails. If $P_H\ge P_0$, the maximum is $P_H$ and the ordinary high-effort contract attains it; the three regions in the main table survive revealed lotteries. Low-effort negative surplus alone would not have justified that assertion without this repayment comparison.

If $P_H<P_0$, two subcases remain. Whenever $D\le C+P_H$, all-high effort is fundable and maximizes surplus. Otherwise the largest financially feasible high-effort share is

$$\theta^*=\frac{C+P_0-D}{P_0-P_H}<1.$$

It is feasible iff $\theta^*\ge\theta_{IR}$, equivalently $D\le C+P_{LL}$. Construct it by advancing $D$, pledging all $C$, retaining $(u_0,u_1)=(0,b_{\min})$ in the high-effort draw and $(0,0)$ in the low-effort draw, and choosing high effort at its tie. Collection is $C+P(\theta^*)=D$; operator gain is $N(\theta^*)\ge0$. The pass bonus satisfies $b_{\min}<R$, and no payments are promised in failure. Because surplus increases strictly with $\theta$, this largest feasible fraction is the competitive optimum. At $\theta^*=\theta_{IR}$ participation is weak. If the inequality is strict, an interior $\theta\in(\theta_{IR},\theta^*)$ leaves financing slack that can fund a small increase in the high-draw success bonus, yielding strict effort and participation. Those strict allocations approach, but generally do not attain, the weak optimum. No unique strict contract-market equilibrium is asserted there.

**Why the lottery qualification is necessary.** Take $p_1=3/4,p_0=1/2,R=5,\delta_J=1,I=8/3,W=3/2,C=0$. Then $N=1/12,N_0=-1/6$, $P_H=3/4$, $D=7/6$, and $M_J=-5/12$. Yet $\theta_{IR}=2/3$, $P_{LL}=4/3$ and the optimal weak lottery has $\theta^*=16/21$ and borrower gain $1/42>0$. A strict, nonoptimal lottery takes $\theta=3/4$ and high-draw bonus $109/27$, low-draw bonus zero. High IC slack is $1/108$; lender gains in the two draws are $-4/9$ and $4/3$, averaging zero; borrower gain is $1/48>0$. Thus negative high-only financing margin plus negative low-only NPV does **not** establish global exclusion. The corrected theorem and verifier explicitly retain this counterexample.

The envelope does not claim to solve investment lotteries with asset forfeiture in no-build branches, private-type screening, endogenous bank capital or optimal monitoring. Its novelty grade remains an application of standard pledgeability and a two-action convexification. The equal-saving implication, exact contract class and new field restrictions are the candidate contribution to be audited.

## A9. P1.J2 sealed procurement equilibrium

### A9.1 Information, actions and valid distributions

Use README §5A.2. All costs and the inclusive reserve are common knowledge. Costs are complete-lot delivery costs; the prior qualification fee is sunk before bidding. Eligibility and participation are sealed until every simultaneous offer locks in $S$. The buyer's post-lock check is accurate and mandatory. In $D$, the same qualification is mandatorily disclosed before financial lock. Both auctions admit only bids in $[c_i,\bar P]$ or abstention and award ties to $F$. With unrestricted static bids, below-cost bidding is weakly dominated by abstention; retaining such losing threats would invalidate the payoff-uniqueness statement. The cost floor restricts the action set; it does not eliminate all dominated strategies. No tie-break or cost floor is inferred from the evidence packet.

Let $m_R=\bar P-c_R>0$, $g=c_R-c_F>0$, $u_R=(1-p)m_R>0$, $L=c_R+u_R$ and $u_F=L-c_F>0$. Since $0<p<1$, $c_R<L<\bar P$. The focal CDF has $F_F(L)=0,F_F(\bar P)=1$ and derivative $u_R/[p(x-c_R)^2]>0$. The rival's continuous part has $F_R(L)=0$, derivative $u_F/(x-c_F)^2>0$ and left limit $1-u_F/(\bar P-c_F)\in(0,1)$ at the reserve. Its remaining mass $a_R=u_F/(\bar P-c_F)\in(0,1)$ sits at the reserve. Both are valid distributions with no interior or lower-endpoint atoms. The focal distribution has no atom at the reserve.

### A9.2 Every deviation in the continuum

For $x\in[L,\bar P)$, qualified $F$ wins with probability $1-F_R(x)$ and earns $u_F$ by (J2.BR). At $x=\bar P$, tie priority makes it win the rival's atom, paying $(\bar P-c_F)a_R=u_F$. At any feasible $x<L$, it wins for certain and earns $x-c_F<u_F$. A price above the reserve is rejected; abstention yields zero. Ineligible $F$ cannot obtain an accepted award. This covers every focal pure action, and linearity covers any mixed deviation.

Rival $R$ wins either on focal ineligibility or when the qualified focal bid is larger. For every $x\in[L,\bar P]$, absence of focal atoms gives winning probability $1-pF_F(x)$ and payoff $u_R$. At the reserve its only win is focal absence, giving $(1-p)m_R=u_R$. At a feasible $x<L$ it wins for certain but earns less than $L-c_R=u_R$. Rejected bids and abstention earn zero. Thus no rival pure or mixed deviation is profitable. These equalities are rational-function identities on the complete support, not equilibrium claims obtained by testing a grid.

### A9.3 Payoff uniqueness and the role of reserve atoms

First consider $S$. The rival can guarantee $u_R>0$ by bidding the reserve; the qualified focal supplier can guarantee $g>0$ by bidding $c_R$. Both therefore bid rather than abstain. Write their equilibrium values as $U_R,U_F$ and their essential upper support endpoints as $\beta_R,\beta_F$. A focal bid above the rival's upper support loses surely and cannot be used. Hence $\beta_F\le\beta_R$.

Suppose $\beta_R>\beta_F$. Above $\beta_F$, a rival bid wins only on focal absence, so any such supported bid must be the reserve: its payoff $(1-p)(x-c_R)$ strictly increases in $x$. The rival therefore has a reserve atom and no other supported bid above $\beta_F$. It cannot have an atom at $\beta_F$: with focal tie priority, that bid also wins only on absence and earns less than the reserve guarantee. Focal bids approaching $\beta_F$ then win, in the limit, only the rival's reserve atom. Bidding the reserve wins that same atom at a strictly higher margin. This contradicts focal optimality. Therefore both upper endpoints coincide at some $\beta$.

If $F$ has an atom at the common top, its positive payoff there requires an $R$ atom there. But the rival can then lower its bid slightly and win the focal top atom rather than lose that tie, gaining a positive mass at arbitrarily small margin cost. This deviation is feasible because the top exceeds $c_R$ when the rival earns a positive payoff. Thus $F$ has no top atom. Positive focal payoff along bids approaching the top requires an $R$ top atom; otherwise its winning probability tends to zero. That rival atom wins only when $F$ is absent and gives $(1-p)(\beta-c_R)$. The reserve guarantee forces $\beta=\bar P$ and $U_R=u_R$.

No rival bid below $L=c_R+u_R$ can earn $u_R$, even with certain victory. Hence qualified $F$ can bid $L$, win including ties and earn $u_F=L-c_F$. If $U_F>u_F$, every focal supported bid must be at least $c_F+U_F>L$, since a bid cannot earn more than its full margin. The rival can then bid strictly between $L$ and that lower bound, win for certain and earn more than $u_R$, a contradiction. Therefore $U_F=u_F$. This proves payoff uniqueness; strategy uniqueness is unnecessary.

Now consider public success in $D$. The profile $(c_R,c_R)$ is an equilibrium: $F$ wins and earns $g$; lowering its bid lowers its margin, raising it loses; a rival undercut would violate its no-loss floor. To cover all admissible equilibria, $F$ guarantees $g>0$, so never abstains. If $R$ earned positive value, it too would bid. Their active bid supports would share a common upper endpoint because a bid above the other's top loses for sure. Without a focal top atom, the rival's payoff approaching that endpoint tends to zero. With a focal top atom, positive focal payoff there requires a rival top atom, which loses every active tie and earns zero. Either possibility contradicts positive rival value. Thus $U_R=0$. If $U_F>g$, all its supported bids exceed $c_R$ by a positive amount, allowing a profitable rival undercut. Hence $U_F=g$.

This proof permits the losing rival to mix or abstain; it does not uniquely prescribe a bid of $c_R$. For example, a rival that bids $c_R$ with probability $1-a$ and abstains otherwise is consistent with focal bid $c_R$ whenever $0\le a\le g/(\bar P-c_F)$. No higher focal deviation earns more than $a(\bar P-c_F)\le g$. Public failure makes the rival a sole supplier at the reserve. Subtracting the unique conditional focal values gives (J2.DISCLOSURE). The result is robust to losing-rival strategy multiplicity within the declared game, but not to unrestricted below-cost threats or a different tie institution.

#### Referee public mixed equilibrium

For $(c_F,c_R,\bar P)=(1,2,4)$, take focal bid $x_F=2$ and rival bid $x_R\sim\operatorname{Unif}(2,3)$. The rival CDF is zero at and below 2, $x-2$ for $2<x<3$, and one at and above 3, with no endpoint atoms. Against it the focal payoff on the complete admissible bid interval is

$$\pi_F(x)=\begin{cases}
x-1,&1\le x<2,\\
(x-1)(3-x)=1-(x-2)^2,&2\le x\le3,\\
0,&3<x\le4.
\end{cases}\tag{J2.PUBLIC-MIX}$$

Abstention and rejected bids above the reserve also earn zero. The first branch is strictly below 1; the middle branch equals 1 only at $x=2$; and the last branch is zero. Any mixed focal deviation integrates these pointwise payoffs, so its expected payoff is at most 1, with equality only for probability one on bid 2. Thus the focal best reply is unique.

Against focal bid 2, every rival bid $r\in[2,4]$ loses: at 2 it loses the tie, and above 2 it loses on price. All such bids and abstention earn zero. Every probability mixture over those actions therefore earns zero, making the uniform distribution a best reply. The continuous uniform draw has no tie atom; the declared focal tie rule still governs the rival's deviation to 2 and the earlier pure pair $(2,2)$. These facts prove the mixed equilibrium and payoffs $(1,0)$ analytically without a finite bid grid or a dominance refinement. They do not claim that pairing focal bid 2 with every rival distribution is an equilibrium: focal optimality must also hold.

The refinement terminology fails even inside the action set. Focal bid 1 earns zero against every admissible rival bid or abstention; focal bid 2 wins surely, including ties, and earns 1, so it strictly dominates bid 1. Rival bid 2 earns zero against every focal action; rival bid 3 earns at least zero and earns 1 against focal bid 4 (or abstention), so it weakly dominates rival bid 2. The dominated rival bid can still be a best reply to focal bid 2, preserving the pure Nash example. These comparisons extend to mixed opponent strategies by taking expectations. The corrected claim retains Nash equilibrium in the stated no-loss game, not an iterated deletion or other refinement.

### A9.4 Attempt choice, negative cases and exact witness

The observable stage-zero attempt incurs a funded cost $k$ and yields eligibility with the common-knowledge probability $p$; declining leaves $F$ ineligible. All continuation auctions above are specified, including off-path attempts. Expected attempt returns are $p u_F-k$ and $pg-k$. They straddle zero exactly at (J2.FLIP). Within the strict interval, attempting is uniquely optimal in $S$ and declining is uniquely optimal in $D$. Public abstention pays zero, and a deviation to attempt has negative expected return. At either equality the attempt decision may mix. This is a sequentially rational qualification-choice equilibrium followed by the derived bidding equilibria, not an assertion of negative realized profit under optimal abstention.

With $(c_F,c_R,\bar P,p,k)=(1,2,4,1/2,3/4)$, $u_R=1,L=3,u_F=2,a_R=2/3$. At $x=7/2$, $F_F(x)=2/3$ and $F_R(x)=1/5$, giving focal payoff $(5/2)(4/5)=2$ and rival payoff $(3/2)[1-(1/2)(2/3)]=1$. At the reserve the focal tie pays $3(2/3)=2$. Below-support bids earn strictly less. Public focal rent is 1; attempted-test values are $1/4$ and $-1/4$; equilibrium values after the option to decline are $1/4$ and 0. The disclosed qualified-state payoff is counterfactual in the latter no-attempt equilibrium.

The strict information-rent loss vanishes at certainty $p=1$ or zero reserve margin $\bar P=c_R$; these endpoints are solved separately rather than substituted into a degenerate CDF. At $p=1$, the information regimes coincide. At $\bar P=c_R$, qualified $F$ guarantees $\bar P-c_F=g$ by bidding the reserve and cannot exceed that margin. At $p=0$, $F$ has no on-path qualified type. Failure cannot give a negative gross operating payoff because abstention is available. The example does not extend to all procurement rules: the signed core's second-price and quantity comparisons remain intact.

### A9.5 Fixed information versus announced procedures

At a fixed rival posterior $\mu\in(0,1)$ and the corresponding bid distribution, the qualified supplier's optimal conditional value is $g+(1-\mu)m_R$. A hidden unilateral change in actual eligibility probability from $p$ to $p'$ changes only the frequency of that value, proving (J2.FIXED-INFO) at fixed qualification cost. Prior success probabilities and posterior beliefs are distinct primitives in this deviation.

If the procedure probability is publicly announced before prices lock, the rival instead reoptimizes. The difference of $p[g+(1-p)m_R]$ at $p'$ and $p$ factors exactly as (J2.ANNOUNCED). Its sign is negative when $p+p'>1+g/m_R$. At $g=1,m_R=2$, probabilities $3/4$ and $7/8$ give $9/8$ and $35/32$, differing by $-1/32$. At fixed posterior $\mu=3/4$, the same hidden improvement raises value by $(1/8)(3/2)=3/16$. Thus the signed core's information boundary is preserved: locking prices excludes a later signal, not an earlier observable change in the procedure.

J1's $Z$ is an enforceable target-income record; J2's $Q$ is eligibility. Their probabilities and cash flows are not interchangeable without an explicit joint law. An expected procurement margin cannot be used as a guaranteed advance or pathwise bonus reserve. The candidate results optimize their respective contracts and bids; they do not by themselves solve a joint financing-and-auction design problem.

## A10. Registered null inventory and identification records

All values below remain `null`. The field names, reasons, and needed observations are carried directly from the registered packets; grouping and ownership explanations above do not overwrite them.

### Symbotic–Walmart — 16 structural nulls

Source: `research/portfolio/empirical_target_symbotic.json`. SHA-256: `83f59fa4589b4247803a58d5eee0b4c940c2fd051030256d60d66013fa733958`. Physical LOC: 210.

| Field (all `null`) | Why not identified | Required observation |
| --- | --- | --- |
| `realized_commissioning_duration` | No matched project start/qualification/acceptance dates in the inspected packet. | Dated project-level commissioning records. |
| `realized_acceptance_date` | The master process is observed; actual site outcomes are not. | Named project acceptance notice. |
| `qualification_probability` | No denominator of all comparable attempted qualifications. | Assigned or complete project cohort including failures. |
| `qualification_cost` | No matched incremental validation cost or fallback account. | Project-specific labor, tests, delay and fallback costs. |
| `incremental_accepted_service` | No matched service counterfactual. | Accepted original jobs under comparable alternatives. |
| `contingent_payment_difference` | Pricing details do not establish the proposed action-contingent incentive in this packet. | Actual payment rule conditional on validation and fallback. |
| `actual_advance_payments` | No project collection history for this contract. | Project-level dated customer receipts. |
| `project_spendable_cash_path` | Company accounting balances are not payer-specific project cash. | Dated payer cash, due bills and usable credit. |
| `project_cash_time_occupancy` | Cash commitment and recovery dates by claimant are unidentified. | Matched cash tie-up and recovery schedule. |
| `binding_liquidity_constraint` | A payment remedy does not prove either party was liquidity constrained. | Feasible credit and cash at the relevant commitments. |
| `actual_supplemental_data_permissions` | No named supplemental learning permission identified for the focal target. | Express applicable data-use grant and category. |
| `causal_transfer_kernel` | Legal permissions do not measure technical generalization. | Matched source-target qualification experiment. |
| `rival_prebid_information` | Customer auditability does not establish rival observability. | Tender disclosure and information available before offers. |
| `hidden_action_wedge_established` | No direct action/payoff/observability comparison establishes the wedge. | Comparable validation and fallback records plus incentives. |
| `successor_procedure_effect` | No three-cohort carrier experiment or equivalent identification. | Executor/procedure separation and incremental successor transfer. |
| `shared_release_validation_burden` | The public agreement does not quantify the last legacy configuration cost. | Configuration-level release and validation hours. |

### GreenBox/Exol — 14 structural nulls

Source: `research/evidence/greenbox_exol_jv.json`. SHA-256: `d5cdd415ad597531015a708a2443d9a74921ea461d91b60d4e8777972f82b13e`. Physical LOC: 325.

| Field (all `null`) | Why not identified | Required observation |
| --- | --- | --- |
| `project_cash_prefixes_by_legal_payer` | Equity commitments, in-kind equipment and a purchase minimum do not date the unrestricted cash available before each project obligation. | Link opening unrestricted balances, actual equity or credit draws, cash receipts, restricted amounts and disbursements by payer and subdate at one site. Reconcile the balance after every payment. |
| `pledgeable_ordinary_collections` | The issuer separates its own contracts from Exol's subscriber contracts. The record does not establish which future receipts can be assigned or borrowed against. | Obtain the subscriber contract, borrowing base, senior claims, assignment consent, advance terms and dated collections. |
| `internal_cost_of_capital` | Equity percentages and committed dollars reveal neither an investor's required return nor the JV's incremental funding cost. | Observe dated marginal financing terms and each claimant's hurdle for an equivalent exposure, including risk, seniority and any guarantees. |
| `site_milestone_amounts_and_settlement_dates` | The agreement requires a site payment schedule. The public master and Atlanta announcement do not report the executed site schedule or actual collections. | Join the signed site statement of work and changes to milestones, invoices, disputes, payment due dates and bank receipts. |
| `site_test_criteria_and_realized_acceptance` | A procedure for accepting a system and an operator's opening announcement leave the actual project test and acceptance decisions undocumented. | Obtain the applicable criteria, logs from successful and failed tests, preliminary and final notices, challenges and decisions for the same system. |
| `validation_slot_covenants` | A test obligation does not disclose a ring-fenced validation slot, its priority or a payment surviving cancellation or expiry. | Match the executed site reservation and priority or cancellation clauses to the engineering calendar and invoices due under each outcome. |
| `binding_funding_constraint_and_deployment_order` | The disclosed financing structure does not show a rejected or delayed alternative site at a binding payer and date. | Reconstruct the feasible site menu, each candidate cash path and dated credit limits at the decision. Record the choice and what a specific relaxation would fund. |
| `validation_incentive_or_hidden_action_wedge` | Master acceptance terms do not give the validator's incremental effort, information or return from using competent fallback. | Match the admissible run/pass record and contingent receipts to effort costs and equivalent accepted service under fallback, including refusal and failed tests. |
| `subscriber_tariff_and_realized_throughput` | The operator advertises capacity. Executed service prices and accepted shipments for a named subscriber are unavailable in these records. | Link a subscriber's service-level schedule and effective tariff to dated accepted work, exceptions and collections. |
| `private_project_margins_by_party` | A contractual margin component and equity shares leave actual supplier, JV and subscriber unit economics unidentified. | Reconcile each claimant's site receipts, incremental costs and outside option at matched volume. Eliminate transfers in a consolidated calculation. |
| `effective_right_to_use_named_trace_at_another_site` | Category-level licenses and project-specific restrictions cannot classify an unspecified trace, receiving party or intended use. | Classify a dated source trace as customer, system or aggregate data and match it to recipients, purpose, site licenses, any additional consent and actual access. |
| `causal_cross_site_learning_transfer` | Rights to use some data and the opening of another site give no matched estimate of a source record's effect on target service. | Track an authorized trace to a versioned change and compare accepted work at eligible target sites with and without the trace against ordinary learning. |
| `portable_specification_and_partner_qualification_time` | Ownership of a drawing's medium and a JV operating model do not demonstrate that an independent partner can qualify an interface produced internally. | Trace a dated specification, its permitted release and the partner's independent attempts, rework and qualification clock. |
| `incremental_value_of_integration_then_delegation` | The JV supplies a feasible hybrid. Its existence does not rank internal production, outsourcing from inception or integration followed by delegation. | Compare dated internal and external bids and hybrid schedules at common quality, rights and demand. Measure creation cost of the specification, partner cost, delays and collectible proceeds. |

### WBMSCL tender — 11 structural nulls

Source: `research/evidence/tender_west_bengal_surgical_robot.json`. SHA-256: `95e453a5f636351da1e838409b0d829d22cdba5e6b4fb580154e16f3344a3e70`. Physical LOC: 177.

| Field (all `null`) | Why not identified | Required observation |
| --- | --- | --- |
| `bidder_prebid_beliefs` | The notices contain no bidder's prior or posterior about rival qualification, cost or entry. | Dated bidder forecasts or elicited probabilities linked to each last editable offer. |
| `rival_prebid_information` | The posted timetable cannot reveal intelligence obtained from demonstrations elsewhere, suppliers or private contacts. | Timestamp the signal, recipient, content and last editable offer for each bidder. |
| `rival_observed_qualification_procedure` | Published buyer criteria do not disclose which validation procedure a competitor actually committed to or when a rival learned it. | Link a dated procedure commitment and its audience to the relevant price lock. |
| `bidder_realized_technical_qualification` | The packet contains the screening rule without bidder-level determinations. | Technical opening minutes and signed qualification or rejection for each submission. |
| `qualification_cost` | A deposit or a compliance requirement gives no incremental resource cost of qualification. | Bidder-specific validation labor, test outlays, displaced work and fallback cost. |
| `actual_price_lock_and_disclosure_times` | The original timetable supplies no execution log or complete amendment history. | Final applicable notices, portal lock, revision log and distribution times of committee findings. |
| `initial_bid_prices` | The public forms request prices without showing any completed offers. | Time-stamped price schedules including losing offers, with withdrawals or exclusions recorded. |
| `award_and_payment` | A selection rule supplies no executed award or settlement. | Award notice, signed contract, actual accepted scope and payments joined to the original call. |
| `bidder_private_profit` | Prices alone omit costs, fallback opportunities and payments. | Bidder receipts and attributable costs including qualification and displaced alternatives over a common horizon. |
| `causal_price_response_to_disclosure` | The posted sequence fixes the official timing in one institution and supplies no otherwise comparable disclosure change. | Compare rival offers under matched award and payment terms when the same certificate was visible before versus after lock. |
| `causal_profit_effect_of_qualification` | No matched change in qualification or rival information is linked to both bids and realized margins. | Track entry, abstention, offers, award and costs under comparable qualification and disclosure regimes. |

The field protocol is in README §6.4. The same field names and identifying records remain attached to their separate cases; no observation from one packet fills another. The 41 structural entries are not a complete estimated vector for P1.J1–P1.J2. New-model primitives remain unidentified unless a matched lawful record supplies them. The original WBMSCL PDF timed out on live re-fetch during Wave 5; its already verified immutable packet and recorded source-byte SHA remain the basis for first-call timing. The later amendment is not substituted for the first-call source.
