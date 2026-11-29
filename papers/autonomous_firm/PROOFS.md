# Paper 2 · Proof appendix

These proofs use dated monetary payoffs for the named claimant. Apply physical and financial constraints to the feasible menu before taking its maximum. Numerical witnesses are synthetic apart from the three observed Open X cells per suite in A.8. [Canonical manuscript](The_Production_of_Capability.md) · [Independent report](https://github.com/amarmurray/robotics-economics/blob/e5bd44de63490a200d86bb4a23005da392a96d0e/reviews/autonomous_firm_referee.md)

<a id="a1-slot"></a>

## A.1 · The validation clock

For integrable $X$, write $(v-X)_+=v-X+(X-v)_+$. Multiply by $I$ and take expectations to obtain the covariance identity in P2.1. The correction has a nonnegative integrand. It vanishes iff $\Pr(I=1,X>v)=0$. When only $I$ is observed and $p>0$, the firm reserves against $E[X\mid I=1]$. At $p=0$ both gross options are zero.

Take $X=(0,2,4)$ with masses $(1/4,1/2,1/4)$, $v=2$ and $k=1/4$. A trace arrives at the extremes in one schedule and at the middle in the other. Both give $p=1/2$, $E[X]=2$, $E[IX]=1$, and zero covariance. The observed-slot gross options are $1/2$ and 0, so net gains are $1/4$ and $-1/4$. Reserving before seeing $X$ gives $-1/4$ in both. In the original quiet/independent/busy comparison $X\le24$, yielding $4,0,-4$.

<a id="a2-tariffs"></a>

## A.2 · Price transmission and contract payments

Log-differentiate $H=D(p(q))/q$ to obtain $\varepsilon(p)\eta-1$. For a finite change multiply the demand ratio by $q_0/q_1$. Under $p=r/q$ and constant elasticity this gives the manuscript's hourly power law. Under $r=2,D(p)=4-p$, speeds 1 and 2 give outputs 2 and 3, and hours 2 and $3/2$. Profit in levels is $(r-c(q))H(q)$ before development expense.

For a fixed two-unit order with buyer value above 4, take real supplier operating cost of 1 per hour. The costs at the two speeds are 2 and 1. The hourly contract pays 4 then 2. The two-part contract pays $1+2(3/2)=4$ in either state. The lease pays 4 conditional on timely accepted completion. The sharing contract pays current verified cost plus 2 plus half the saving relative to baseline cost 2, giving transfers 4 and $7/2$. Subtract operating cost to obtain supplier profit changes $-1,1,1,1/2$. The real saving less development expense is $1-3/4=1/4$. The half-sharing supplier would lose $1/4$. A fixed fee cancels for a supplier serving both states. Fixed service, participation, acceptance, verifiability, slack capacity and cost incidence enter this comparison.

<a id="a3-windows"></a>

## A.3 · Which exposure counts justify setup?

Write $u_j$ for the next hazard conditional on surviving through $n$, so $S_j(n+1)=S_j(n)(1-u_j)$. The own qualification difference is $g(S_0-S_1)$, and the rival remains unqualified with probability $R_n=1-h-g+gS_r(n)$. Conditional independence gives $G(n)=Dg(S_0-S_1)R_n$. Weight that product within each date and target type. If the firms' qualification shocks are shared even within strata, use the change in the joint probability of own qualification and rival nonqualification.

At fixed discounted stake the exact increment is

$$G(n+1)-G(n)=Dg\{[S_1(n)u_1-S_0(n)u_0]R_{n+1}-gS_r(n)u_r[S_0(n)-S_1(n)]\}.$$

The first term measures the change in the lead. The second measures lost exclusivity. Dominance of the accelerated hazard leaves the sign open. Under full coverage and geometric survival let $x=ac,z=bc$ with $0<z<x<1$. The increment has the sign of $z^n(1-z)-x^n(1-x)$. The ratio $(z/x)^n$ falls through $(1-x)/(1-z)$ once. Positive-cost upper level sets are intervals in this restriction. At equality either action is optimal.

**Complete disconnected set.** The survival histories under the ordinary and accelerated programs give

| $n$ | $S_0$ | $S_1$ | $S_r$ | $G$ at $D=g=1$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 |
| 1 | $3/4$ | $1/2$ | $3/4$ | $3/16$ |
| 2 | $9/16$ | $1/3$ | $9/16$ | $33/256$ |
| 3 | $27/64$ | $1/24$ | $27/64$ | $657/4096$ |

The fee $9/64$ lies above the middle value and below both neighbors. Telescoping the later survival factors gives $S_0(n)=27/[16(n+1)]$ and $S_1(n)=5/[6(n+1)(n+2)]$ for $n\ge3$, with $S_r(n)=(3/4)^n$. For every $n\ge4$, $0\le G(n)\le S_0(n)S_r(n)\le S_0(4)S_r(4)=2187/20480<9/64$. Both the strict and weak investment sets equal $\{1,3\}$ over the infinite horizon. Both search programs have polynomial tails and the accelerated hazard is strictly higher at every age.

**Payoff dates and persistence.** Placing half of one pool at each of two adjacent dates changes $K(n)=x^n-z^n$ to $[(1+x)x^n-(1+z)z^n]/2$. Its increments cross at most once by the same ratio argument. At $x=1/2,z=1/4$ the levels are $1/8,7/32,19/128$ at $n=0,1,2$ and go to zero. Adding new cohorts instead sums positive $K(t)$ for $t\ge1$. At fixed lags $(d_I,d_P)=(1,2)$ the normalized P3.4b premium is $\zeta-\zeta^2$. Substituting $\zeta=2^{-n}$ gives $K(n)$ wherever $\zeta\le\beta$. P3 varies $\rho$ in $\zeta=\beta\rho$. At $\beta=3/4,\rho=1$ its endpoint is $3/16$ and at $\beta\le1/2$ its accessible interval has no interior maximizer. The archived both-sites-before-tooling result varies a common reporting speed at a fixed tooling date. [P3 proof](../../research/recursive_firm/PROOFS.md#a42-speed-and-the-attainable-domain) · [Tooling comparison](FULL_STACK_FIRM.md#why-fleet-maturity-and-learning-speed-can-reverse-site-choice)

<a id="a4-failure"></a>

## A.4 · Adaptive investigation with informative misses

Fix the rival, settlement margin of a known method, and known-state continuation across fixture types. For an unknown firm at belief $\pi$, action $j$ costs $k_j$ with $k_0=0$ and $k_1=k_t$. It succeeds with probability $u_j(t,\pi)$. Conditional on failure its posterior is $\pi_j^-$. Its optimized shortfall relative to a knowledgeable firm is

$$B_t(\pi)=\min_j\{k_j+(1-u_j(t,\pi))[m_t+\delta B_{t+1}(\pi_j^-)]\}.$$

Success erases the shortfall. A failure loses the present margin and carries the indicated continuation. If both actions reach the same failure state, subtracting the two action values gives the scalar positive-part recursion. When successes reveal other payoff-relevant states, include their own continuations as well.

With $\delta=1$, only the second shift paying $m_2=1$, and $k=1/5$, take $u_0(t)=1/(t+1)$, $u_1(1)=7/8$, $u_1(t)=1/t$ thereafter. The always-ordinary and always-accelerated survival laws are $1/(t+1)$ and $1/(8t)$ for $t\ge1$. The last gain is $1/6<k$. Ordinary work leaves $B_2=2/3$. The early gain is $(7/8-1/2)(2/3)=1/4>k$. The suffix argument in the manuscript uses constant yields and costs.

For an equiprobable easy/hard fixture, ordinary hit probabilities are $(1/4,1/4)$ and accelerated hits $(3/4,1/4)$. Conditional on type, tests are independent. Bayes' rule gives probability easy $1/2$ after an ordinary miss and $(1/4)/(1/4+3/4)=1/4$ after an accelerated miss. The last-shift gain on stake 1 is $\pi/2$. At cost $3/16$ the firm investigates after the first history and skips after the second.

<a id="a5-migration"></a>

## A.5 · The price of the last veto

All customers must retire the configuration before the shared check disappears. With $n\ge2$, a lone mover incurs $c_i>0$, confirming the strict all-stay equilibrium in the physical-move game. A partial profile includes a mover who can save its cost without changing service. Full migration is a pure equilibrium exactly if each customer's share covers its own net cost.

Normalize each signer's disagreement return to zero after pricing the best retained configuration, waiting, adapter and separate release. Let $z_i$ be its captured benefit less its own moving cost. With complete information, transferable claims, enforceable contracts and dated funding, a zero-sum transfer vector can deliver any net payoffs summing to $\sum_i z_i$. Thus weak individual participation is feasible iff the sum is nonnegative. A strictly positive sum can give everyone a strict gain. For different disagreement payoffs subtract them first. Gains outside the bargain can enter its funding only through enforceable payments.

A sponsor barred from charging beneficiaries must pay each customer at least $[c_i-\alpha_i B]_+$. Paying those amounts attains the lower bound. Equality gives weak consent. Under simultaneous signatures conditional on unanimity, universal refusal can be a weak equilibrium even if each signer prefers a completed deal. A coordinated agreement, enforceable ex ante sunset or sequential offer to the final remaining customer can implement clearance under the specified participation terms.

For costs $(1,2)$ and claims $(5,0,1)$, net surpluses before transfers are $(4,-2,1)$. The last customer needs 2 and the sponsor has 1. Under a binding all-party contract a payment $5/2$ from the first to the last yields $(3/2,1/2,1)$, summing to 3. With the first customer's migration sunk, its incremental gross release gain is still 5, enough for the same buyout. Now cap *all* enforceable transfers from that customer before expiry at $\ell$, preserve the last customer's veto, and exclude outside funds. At most $1+\min(\ell,4)$ reaches the last customer without making another signer worse off. The bound is attainable when the transfers can be collected at the required date. It permits weak participation at $\ell=1$ and strict gains for all at $\ell>1$ by sharing the slack. At $\ell<1$ the veto persists even though aggregate surplus is positive. P1.1 owns the general funding and hidden-action problems. [P1.1](../learning_and_capital/README.md#3-p11--where-the-saving-lands)

<a id="a6-access"></a>

## A.6 · Three vintages and the secondary-access ceiling

At the final factory the unreported specialized build earns $(10+0)/2=5$, while a conclusive report permits $(10+4)/2=7$. Thus a timely diagnosis is worth 2. A future trace candidate earns $4-1=3$ on the surviving old workcell. With independent diagnosis and candidate draws, the later field values are

| Field opportunity | Service margin + factory + timely diagnosis + training |
|---|---|
| Routine | $2+5+(1/4)2+(1/4)3=33/4$ |
| Unusual, reuse denied | $1/2+5+(3/4)2+(1/4)3=31/4$ |
| Unusual, reuse permitted | $1/2+5+(3/4)2+(3/4)3=37/4$ |

Taking the better field opportunity gives incremental access $A=0$ or 1. If standard can purchase the same access after learning the mechanical state, its extra continuation is $[A-f]_+$. A directly qualified specialized build gets $A$. Common continuations cancel, leaving $a=\min(A,f)$. The option to decline purchase matters even with a liquid resale market. If more outside routes are available, compare against the best one. A financially infeasible purchase, delayed qualification or loss of permissions breaks equivalence. An expected salvage quote suffices in these calculations only when risk, timing and feasibility are already priced.

At the first factory the incremental payoff to specialization is $2+a$ in the mechanical state and $-4$ in the control state. The gains with and without an early report differ by

$$I_1(a)=\tfrac12(2+a)-[(a-2)/2]_+=\min(1+a/2,2),\qquad a\ge0.$$

The extra $1/2$ probability of a diagnosis gives $\Delta_{\rm site}=I_1(a)/2-5/8=\min(a,2)/4-1/8$. Thus the uplift over denied access is at most $f/4$, and at most $1/2$ even if the outside route is very expensive. At $a=2$ the prior first-build choice ties and the value formula is continuous. These coefficients are those of the stated first-stage information structure.

In the original economy denied rights give root profit $2+4+33/4+(1/4)I_1(0)=29/2$, and permitted rights give $11/8+4+33/4+(3/4)I_1(1)=59/4$. First specialization requires an early mechanical report and has probabilities $1/8,3/8$. With denial the later site is routine. With permission it is unusual with probability $3/8$. Thus the marginal later report probability is $1/4$ or $(5/8)(1/4)+(3/8)(3/4)=7/16$. In this example the trainable candidate has the same marginal rates. Second specialization probabilities are $1-q/2=7/8,25/32$ and extra old-cell orders $2q=1/2,7/8$.

* **Resale.** Purchase cost 1 and net sale receipt $3/4$ after the shift give $f=1/4$ at the common valuation date. Standard captures $3/4$ of the option. First-site gain becomes $-1/16$ with permission, versus $-1/8$ without.
* **Depreciation.** Charge training before the old workcell's independent survival draw. At survival $5/8$ a candidate is worth $[4(5/8)-1]_+=3/2$. The extra value of the later unusual site is $[1+(1/2)(3/2)-3/2]_+=1/4$ with permission, giving $-1/16$ at the first site. If survival is observed before training, the training option needs a new clock.
* **Entry.** Auction exclusive later access at reserve zero under the posted service terms. At truthful bids a rival valuing it at 2 and paying $1/4$ to enter earns at least $2-1-1/4=3/4>0$ in either rights regime. The incumbent takes routine work and its first-site gain is $-1/8$. Only this access auction is solved.
* **Customer refusal.** In the archived posted-price example the buyer value is uniform on $[0,4]$, refusal preserves an immediate routine fallback, and the supplier's break-even price is $w=2$ or $1/2$. The best price $(4+w)/2$ gives option value $(4-w)^2/16$, thus $A_0=1/4$ and $A_1=49/64$. The same first-site threshold applies to those optimized values. [Original participation model](FULL_STACK_FIRM.md#when-the-firm-brings-a-new-customer-into-the-market)

<a id="a7-sensor"></a>

## A.7 · Conditional sensing and machine choice

Set $L=\beta h p_f q_cNb\ge0$. Relative to the original bare machine, payoffs are $0$, $G-L$ and $G-(1-\lambda)L-C$. Their maximum equals $[G-L+[\lambda L-C]_+]_+$. The value of making the sensor available is that maximum less $[G-L]_+$. It can be zero even when $\lambda L-C>0$. At $L=0$ the redesign option is $[G]_+$, and at $\lambda=0$ it is $[G-L]_+$ for $C\ge0$.

For $G=1$, $\lambda=1/2$, $C=1/4$, $\beta p_f q_cNb=2$, the two redesign payoffs and the option to sense are respectively $(1/2,1/2,0)$ at $L=1/2$, $(-1/4,1/8,1/8)$ at $L=5/4$, and $(-1,-1/4,0)$ at $L=2$. At $L=2$ sensing conditionally recovers a net $3/4$, while adoption is strictly dominated by retaining the original. At $L=5/4$ give the old design a gross sensing use $R_0=1$. Its sensing payoff is $3/4$, above the redesigned machine's $1/8$, and redesigned gross sensing value $5/8$ is $3/8$ lower. In general maximize relative to the best old option $[R_0-C]_+$. Reprice $L$ if the mechanical improvement also removes useful recipient orders.

<a id="a8-release"></a>

## A.8 · Routed portfolio results

**Site and recipient interaction.** Fix programs, lawful uses and costs. One discovery suffices. Partition histories into incumbent success, incumbent miss with success unique to the new source, and misses by both. Only the first group earns $b_i$ on the added site without improving any incumbent job. The second earns $B_R+b_i$. This proves $\Delta_i V=\pi_i+F_C b_i+u_i(B_R+b_i)$. For the four-site choices, incumbent successes have zero cross-difference. On exclusive individual successes the other site earns $b_j$ or $b_i$ as a new recipient. On the overlap the incumbent stake is counted twice by the two singletons and once by the pair. Subtracting yields $b_js_i+b_is_j-B_Rd$. It follows that a recipient-only increment raises the single-source values at rates $u_i=s_i+d,u_j=s_j+d$ and changes the interaction at rate $-d$.

For a fixed recipient with monotone binary potential availability, the cross-difference in order $(00,10,01,11)$ equals $+1$ for $(0,0,0,1)$ and $-1$ for $(0,1,1,1)$. It vanishes for every other monotone history. Multiply by the same dated captured stake and take the joint expectation to get the signed condition in the manuscript. With unit stake, no incumbent success and an event of mass $1/2$, OR yields $(0,1/2,1/2,1/2)$ and AND yields $(0,0,0,1/2)$. The sign reverses at the same joint availability. Adding displacement, new recipients or changed prices requires their actual payoff differences. [Pinned four-portfolio derivation](https://github.com/amarmurray/robotics-economics/blob/af1cabb95772524db1b34dda3b2667a54c203b43/research/recursive_firm/inquiry/deployment_portfolio/README.md#L20-L61)

<a id="a8-audit"></a>

**Buying information about source entry.** Let $\bar a=(1-q)a_L+qa_H$. Subtract the ordinary optimized entry value from perfect-information value. The resulting function of stake $B_R$ is zero up to $c/a_H$, then $q(a_HB_R-c)$ up to $c/\bar a$, then $(1-q)(c-a_LB_R)$ up to $c/a_L$, and zero above. The parts meet continuously. For the manuscript's parameters the internal threshold is 1 and the peak $1/8$. If $a_L=0$, a high-stakes audit can keep saving the wasted expense in the low state. A delayed or imperfect audit cannot exceed the value of a timely perfect audit for this same decision with an unchanged feasible menu.

<a id="a8-scores"></a>

**The missing cell.** In reported percentage points the contrast equals full minus other-only minus Bridge-only plus baseline. The three observed cells below are baseline, other-only (full except Bridge), and full. $x$ denotes Google plus Bridge without the other added sources. Bounds use $0\le x\le100$ and refer to reported scores conditional on comparable protocols.

| Suite | Observed cells | Contrast | Unrestricted range | Monotone-inclusion restriction |
|---|---|---|---|---|
| Selected emergent skills | $273/10,428/10,758/10$ | $603/10-x$ | $[-397/10,603/10]$ | $273/10\le x\le758/10$ gives $[-31/2,33]$ |
| Generalization | $62,54,61$ | $69-x$ | $[-31,69]$ | The observed move from 62 to 54 violates monotonicity. |

The conditional gains are 33 and 7 points. On the selected suite $x=50$ or $70$ gives $103/10$ or $-97/10$. Both are feasible monotone completions. Mixture exposure, selection of emergent skills and sampling uncertainty preclude reading these contrasts as economic effects. Gate C still needs paid or otherwise valued recipient work and its deployable alternative. [Open X, Table II](https://arxiv.org/html/2310.08864v9) · [Transcribed cells](https://github.com/amarmurray/robotics-economics/blob/af1cabb95772524db1b34dda3b2667a54c203b43/research/recursive_firm/inquiry/deployment_portfolio/open_x_cells.csv)

<a id="a9-gaussian"></a>

## A.9 · Noise, validation and capped manufacturing

**Correlated readings.** Keep the normal latents independent of each other and of the jointly normal errors. Let error covariance be $e$. Then $\operatorname{Cov}(y_A,y_B)=T+e$ and $\operatorname{Cov}(\theta,y_A)=0$. Conditional on $y_B$ the latter covariance is $-S(T+e)/(S+T+r_B)$. The variance reduction from $A$ after $B$ is its squared conditional covariance with $\theta$ divided by the positive residual variance of $y_A$. At fixed positive exposure $W$, this gives strict complementarity iff $T+e\ne0$ in this nonsingular model. With unit independent variances residuals are $s_A=S=1,s_B=2/3,s_{AB}=3/5$, giving a gain of $1/15$ at $W=1$. An independent observed common outage half the time multiplies all information gains by $1/2$ and leaves the interaction $1/30$. With $r_A=r_B=2,S=T=1,e=-1$, the error covariance determinant is 3 and $s_{AB}=s_B=3/4$. An outage that depends on the latent state calls for conditioning on the erasure itself.

<a id="a9-entry"></a>

**Validation and costs.** In the unit independent case put $m=\kappa=\gamma=\beta=1,a=0$. Over these posteriors $N^*(s)=1-s$ and $H(s)=(1-s)^2/2$. Thus $G_B=1/18,G_{AB}=2/25$ over the prior. Costs $(1/100,3/50)$ give net values $(0,-1/100,-1/225,1/100)$ for neither, $A$, $B$, both. A joint engineering surcharge of $1/50$ turns $1/100$ into $-1/100$. With one pre-tooling slot and one indivisible check per source, the available choices are only the first three. In general compare $G_{AB}-C_{AB}$ with $\max(0,-C_A,G_B-C_B)$ on the actual feasible menu. Infeasibility and an additional cash cost are different constraints.

<a id="a9-cap"></a>

**Gaussian cap and a finite boundary.** Under the original uncapped Gaussian assumptions the conditional manufacturing problem gives $Z=m+a\mu_D-\kappa s$ and $V(Z)=[Z]_+^2/(2\gamma)$. With a physical cap the chosen quantity is $N_c(Z)=\min(\bar N,[Z]_+/\gamma)$. The envelope gives $V'_c=N_c$ and $V''_c=\mathbf1_{\{0<Z<\gamma\bar N\}}/\gamma$ away from the two kinks. The ex ante normal mean is $m+a\mu_0-\kappa s$ and variance $a^2(S-s)$. On the positive-dispersion interior differentiation in the mean gives $E[V'_c]$. Integration by parts in the normal density gives $\partial E[V_c]/\partial\operatorname{Var}(Z)=E[V''_c]/2$ because $V'_c$ is continuous and bounded under the cap. Thus
$$-H'_c(s)=\kappa E[N_c]+\frac{a^2}{2\gamma}\Pr(0<Z<\gamma\bar N).$$
Without the cap the last probability is $\Pr(Z>0)$ and the optimized quantity is $[Z]_+/\gamma$. At atoms or degenerate endpoints use the finite decision or a one-sided limit. The uncapped expected quantity increases weakly with information because better precision raises the mean and a mean-preserving spread raises the expectation of a positive part.

Take a separate finite law $\theta=\pm1$ equiprobably and $m=2,a=3,\kappa=\gamma=\bar N=1$. The prior yields $Z=1,N=1,V=1/2$. Full revelation yields $Z=5$ or $-1$, with $(N,V)=(1,9/2)$ or $(0,0)$. Expected value rises to $9/4$ and units fall to $1/2$. This witness uses the same manufacturing objective and a binary prior. It does not use a Gaussian approximation.

<a id="a10-external"></a>

## A.10 · External experiments and contribution scope

After observing $B$, let $g_B$ be the conditional expected increase in the best feasible design-and-quantity payoff from observing $A$. With a free option to ignore the result, $g_B\ge0$. Paying $c$ is worth $[g_B-c]_+$. For $c_{ext}\ge c_{on}\ge0$, subtraction yields
$$0\le[g_B-c_{on}]_+-[g_B-c_{ext}]_+\le c_{ext}-c_{on}.$$
Take expectation, discount to the build date and subtract fixed setup $F_h$. This proves the secondary experiment bound for every posterior. If acquisition is precommitted, the positive parts apply to $E[g_B]$. Both expressions assume the same lawful signal, release timing, reserved review resources and downstream choices. With both costs $1/4$ and setup $1/8$, the internal option loses $1/8$ whatever the signal. Ownership priority requires a difference in feasible rights, real resources or payoffs. [Historical adaptive proof](DEPLOYMENT_PORTFOLIOS_AND_DESIGN.md#the-competent-alternative-bounds-the-result) · [Priority and empirical contrasts](The_Production_of_Capability.md#p2-priority)
