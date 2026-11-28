# Paper 3 — named proof appendix

This appendix proves the restricted claims in the [single canonical manuscript](README.md). It is not a separate paper. Revision input main: `8131e74a5bda73c27060c491493fe980e8060642`; recursive-source branch: `af1cabb95772524db1b34dda3b2667a54c203b43`. No finite-game solver, oracle, NumPy world or historical simulation was run. Analytical proof is distinguished from the small exact arithmetic check in A.5.

## A.0 Common lemmas

**Setting.** A policy is adapted to the declared observation history and obeys every physical, rights and dated cash constraint. The objective is expected additive claimant payoff. For the infinite-horizon statements assume $0<\beta<1$, uniformly bounded one-period rewards and well-defined measurable policies; the finite restrictions below have finite menus or an explicitly attained optimum. Rivals and prices are fixed unless stated otherwise.

**L0.1 — Optional-menu inclusion.** If an added procedure is free, may be ignored, preserves every original contingent program and changes no rival response, obligation or transition when ignored, the new optimum is weakly larger. Every old policy remains feasible with the same value, so the supremum over the larger set cannot be smaller. This is a decision-value result; public disclosure can change a rival's policy and invalidate its premise.

**L0.2 — Implementation equivalence.** Suppose each internal policy has an external implementation preserving the joint law of observations and accepted service, timing, resource use, lawful rights and claimant cash flows, and conversely. The two sets of attainable payoff distributions coincide, hence their suprema coincide. One-way implementation gives only a weak value ordering. Matching a final accuracy score alone is not implementation equivalence.

**L0.3 — Adaptive observation equivalence.** Let two candidate latent economies have the same initial observable law and the same conditional observable kernel after every history/action in a declared action class. Couple the policy's randomization. Equal observable histories induce identical action distributions; the equal next-observation kernels then give equal histories one step longer. Induction proves equality for every finite history. Infinite histories inherit equality on cylinder events. No policy restricted to that class identifies the two economies. A new diagnostic can defeat the premise by changing its observation law. All observed cash, rejection totals and settlement tags must be included in the filtration.

**Competent comparator.** A procedure is economically new only if it changes a feasible technology, information law, resource/timing cost or implementable contingent program. Identical fully informed optimization over identical laws cannot generate an organizational premium merely from assigning different controller names. Costs of acquiring or transmitting information are separate from the gross value of using information once available.

## A.1 Successor production and Economic RL

### A.1.1 The successor-value proposition

At date 0 choose one feasible program $j$. Its real/opportunity cost is $k_j$. With probability $p_j$ the current defect is resolved and incremental contribution $G_0$ is earned; failure pays zero under the normalization and offers no successor opportunity. After success choose whether to spend $c_j$. This additional spend yields a qualified successor with probability $e_j$ and next-date incremental claimant value $S$. The yield is conditional on current success and the extra expenditure. No unmodeled information changes this expenditure decision, and cash, rights and validation resources permit it.

Backward induction gives the success-branch continuation $\max\{0,\beta e_jS-c_j\}$, and therefore

$$W_j=p_jG_0-k_j+p_j[\beta e_jS-c_j]_+.$$

With common $k,c$ and both continuation investments strictly active,

$$W_1-W_0=(p_1-p_0)(G_0-c)+\beta S(p_1e_1-p_0e_0).$$

If $G_0>c$, $p_1>p_0$ and $p_1e_1<p_0e_0$, the coefficient on $S$ is negative. Dividing its zero by the strictly positive $\beta(p_0e_0-p_1e_1)$ gives the threshold in P3.1. The region also requires $S>c/(\beta e_j)$ for each positive $e_j$; outside it use the option values. At zero yields or indifference the separate branch must be evaluated directly.

For heterogeneous success outcomes, condition on the observed outcome and take the positive part before averaging. Replacing $E[X_+]$ by $[E X]_+$ generally changes the result. A fee or returned datum contributes to $S$ only to the extent that it changes value beyond the comparator; do not count the same recipient service twice.

### A.1.2 Three-layer estimand

Use a fixed carrier protocol: executor, inquiry procedure, raw data, answers, rights and resources are distinct objects. Cohort-2 history $Z$ is randomized; the probability of later passage is announced identically to both arms. Seal the incremental artifact or null carrier, then randomize passage $T$ independently with positive assignment probabilities. Fresh cohort-3 recipients have common receiving procedure $\bar m$, interface, executor, evaluator, rights, budget and initial-state distribution. Interference is controlled and outcomes are observed for every assigned pair.

Consistency and randomization give $E[Y_3\mid Z=z,T=t]=E[Y_3(z,t)]$. Subtraction identifies the factorial ITT $\mathcal D_3$ in P3.1b. If receiver procedures are crossed instead, independently randomize $R$, identify $\mathcal D_3(r)$, and average using common prespecified weights. Mixing treatment-dependent receiver distributions is not that estimand. With identical artifacts but receiver compatibility $Y_3(z,t)=zt$, the uncorrected interaction equals one. Setting the receiving state common blocks this $Z\to$ receiver path; it does not rule out every other violation of the carrier exclusions.

Let $A_z$ be availability under source assignment $z$, determined before $T$. Null transmission has zero treatment effect when $A_z=0$. Iterated expectation gives
$$E[Y_3(z,1)-Y_3(z,0)]=p_z\nu_z,\qquad
\mathcal D_3=(p_1-p_0)\nu_0+p_1(\nu_1-\nu_0).$$
The expanded decomposition assumes $p_0,p_1>0$. If an arm has zero availability, its product-form ITT contribution is zero and its conditional mean is unidentified; do not use the expanded form. The decomposition has a chosen reference arm and is not uniquely causal. For $p_1=3/4,p_0=1/4,\nu_1=\nu_0=1$, the ITT is $1/2$ entirely from availability. Both arms produce equally useful artifacts conditional on availability. All assigned failures still contribute through the factors $p_z$; analyzing only produced artifacts cannot replace the primary ITT.

Random passage, being assigned after availability, identifies $\nu_z$ for each arm's available-artifact population. It does not identify the effect of $Z$ on quality in a common population. One design supplies an independently assigned common next-production opportunity and makes the artifact carrier available for everyone, recording every attempted procedure including unsuccessful ones. The outcome then measures productivity on that common opportunity. If a usable artifact can remain absent, a survivor-conditional comparison still needs further assumptions.

For an explicit alternative bound, suppose potential availability is monotone, $A_1\ge A_0$, and individual passage gains lie in $[0,M]$. These are additional assumptions, not consequences of randomization. If $p_0>0$, the always-producer stratum has mass $p_0$ and the newly available stratum has mass $p_1-p_0$. Hence
$$p_1\nu_1=p_0\nu_1^{AA}+(p_1-p_0)\nu_1^{new},\quad 0\le\nu_1^{new}\le M,$$
which implies the sharp mixture-mean bounds
$$\max\!\left(0,\frac{p_1\nu_1-(p_1-p_0)M}{p_0}\right)-\nu_0
\ \le\ \nu_1^{AA}-\nu_0\ \le\
\min\!\left(M,\frac{p_1\nu_1}{p_0}\right)-\nu_0.$$
Every endpoint consistent with the observed means is attained by a permitted newly available mean and a corresponding always-producer mean. If monotonicity or bounded gains is unjustified, do not use these bounds. When $p_0=0$ there is no positive-mass always-producer comparison. Missing follow-up is not an absent artifact and requires separate assumptions.

Finally, production costs paid before the passage draw cancel in each $T$ contrast. Source-production profitability requires their separate accounting together with the overall $Z$-assignment effect. Randomizing announced rights before production instead changes incentives and identifies a different policy effect. The design neither proves priority nor supplies empirical successor lift.

### A.1.3 Physical MPK and the forecast's value

Let $Y^{acc}=\min(D_{job},K+H_{sub})$. At $K+H_{sub}=D_{job}-1$, an added robot increases accepted work by one. Increasing the qualified substitute $H_{sub}$ by one also adds one accepted job, but makes the next robot's physical marginal product zero. If that substitute costs less than the job's value, it improves economic contribution while decreasing $MPK_r$. Thus no universal increasing reward transform of $MPK_r$ implements the claimant's objective across this menu.

For two actions with conditional value difference $\Delta_a$, optimize before and after a signal. With costless discretion to ignore it, the resulting gross value is

$$E[(E[\Delta_a\mid\mathcal I,Z])_+\mid\mathcal I]-(E[\Delta_a\mid\mathcal I])_+.$$

Conditional Jensen proves nonnegativity. Strict positivity requires the posterior action-value difference to put positive probability on both strictly positive and strictly negative values, subject to integrability. An accurate forecast that never changes the preferred action can have zero decision value. This standard value-of-information result is not a claim that an RL system learns the correct value model.

The original Economic RL module retains its negative comparisons and information-matched ordinary-planner tie. Its correlated-proposal and delegation calculations are explicitly historical analytical support in SOURCE_DISPOSITION, not additional unproved main-text claims.

## A.2 Evidence time and allocation

### A.2.1 Deployment-time exponent

The maintained fluid law is

$$\dot n=v_i\kappa_i a_i^{\gamma_i}(n+b_i)^{-\alpha_i\gamma_i}.$$

Multiply by $(n+b_i)^{\alpha_i\gamma_i}$, integrate from $n(0)=0$, and solve. This gives the identity and exponent in P3.2a. The asymptotic comparison is in calendar/operating-opportunity time; it is not an estimated learning curve. With initial $n_0\ne0$, replace the initial $b_i^{1+\alpha_i\gamma_i}$ by $(n_0+b_i)^{1+\alpha_i\gamma_i}$.

If an additional independent admitted stream supplies useful records at constant rate $a_0>0$ and the total intake is bounded above by a finite constant, then $a_0t\le n(t)\le Ct+O(1)$. Thus $n(t)\asymp t$ and the original record-time exponent is restored. Raw audit counts with no information, duplicated labels or binding processing do not satisfy these bounds.

For a recipient with $z=\tau n$, $\tau>0$, and its own error exponent $\alpha_j$, the time exponent is $\alpha_j/(1+\alpha_i\gamma_i)$. For finitely many streams $n_i(t)\asymp t^{\nu_i}$ and fixed positive weights, their sum has exponent $\max_i\nu_i$, while their minimum has exponent $\min_i\nu_i$. Bound each by constant multiples of its dominant/slowest power. The minimum concerns complementary record requirements as specified; arbitrary skills with different transformations need another proof.

### A.2.2 Shared-hour frontier and interior derivative

At fixed source state, usable hours are $H^{free}\ge0$ and incident capacity $I^{elig}\ge0$. A unit of incident review yields $g_I$ evidence and a unit of reference work yields $g_R$, with $g_I>g_R>0$. The minimum hours needed for $z$ are

$$t(z)=\begin{cases}
z/g_I,&0\le z\le g_I I^{elig},\\
I^{elig}+(z-g_I I^{elig})/g_R,&z>g_I I^{elig}.
\end{cases}$$

Impose $t(z)\le H^{free}$, so the actual domain ends at $z_{max}=g_I\min(H^{free},I^{elig})+g_R[H^{free}-I^{elig}]_+$. If the incident pool exceeds total hours, the second segment is infeasible. This increasing convex frontier allows corners to be solved by the concave objective $U(H^{free}-t(z))+W(z)$, with $U,W$ increasing and concave.

In the mixed interior, incident review is exhaustive: replacing reference time by an unused eligible incident hour raises evidence without more hours. Hence

$$y+z/g_R=\mathcal H=H^{free}+(g_I/g_R-1)I^{elig},\quad U'(y)=g_RW'(z).$$

Differentiate the constraint and FOC, assuming $U'',W''<0$:

$$dz/d\mathcal H=g_RU''/(U''+g_R^2W'')>0.$$

At fixed workload $u$, $(H^{free})'=h_1u$ and $(I^{elig})'=-ru$, proving the sign condition. Corners use the frontier and one-sided comparisons; this derivative is not global.

For endogenous workload impose $u\le K_s$, $pu\le D_s$ and $h(p)u\le H$, all with the declared nonnegative source demand and capacity. Let $\kappa_u>0$ be the curvature of source contribution, so its value is $(v_sp-c_s)u-\kappa_u u^2/2$. In the relevant mixed interior, $\mathcal H=H-k(p)u$, $V'>0,V''<0$. The FOC is

$$v_sp-c_s-\kappa_u u-kV'=0.$$

Differentiating and substituting $\mathcal H'=-k'u-ku'$ yields

$$(\kappa_u-k^2V'')u'=v_s-k'V'+kk'uV''.$$

The denominator is strictly positive. With $k>0$, a sufficiently large expansion $u'$ can turn a positive fixed-workload resource release into negative effective resources. Heterogeneous recipient evidence, moving yields, demand prices, private capture or additional source options change this reduced objective and its derivative.

The separate average-reward review-cadence proposition from the branch remains a named historical analytical result in SOURCE_DISPOSITION. Its finite/infinite audit rule is not silently substituted for this paper's discounted dormancy theorem.

## A.3 Identification and audit location

### A.3.1 Structural/measurement product and stable repeats

Let $U_e,\eta_e\in\{-1,1\}$ have means $\tau_e^{str},\lambda_e^{meas}$. The structural family and measurement family are mutually independent, independent across edges, and each independent of all latent vertex signs $Z$; the same latent-vertex prior is used in both decompositions. Conditional on vertex signs,

$$\Pr(Y_e=y\mid Z_i,Z_j)=\{1+yZ_iZ_j\tau_e^{str}\lambda_e^{meas}\}/2.$$

Thus the one-reading likelihood, and its mixture over latent vertices, depends on the structural/measurement parameters only through their products. Distinct decompositions sharing every product are observationally equivalent. With independent new-edge errors and the specified latent prior, the equality of conditional likelihoods carries through Bayesian updating and adaptive new-pair choice by L0.3. The claim concerns this declared observation experiment, not every conceivable test.

For stable $M_e$ and independent refreshed errors with common mean $\lambda_e^{meas}$,

$$E[Y_{e1}Y_{e2}]=E[M_e^2\eta_{e1}\eta_{e2}]=(\lambda_e^{meas})^2.$$

A nonnegative sign convention recovers $\lambda_e^{meas}$, but a nonzero value and identification of the product are still needed to divide out $\tau_e^{str}$. Known vertex relations are one sufficient anchor. Cycles may supply informative products, but their identification requires the specified graph/parameter restrictions. On a forest with independent uniform vertex signs, all edge sign-products are jointly uniform; multiplying them by any independent structural noises preserves that uniform law. Repeats can reveal measurement noise while structural reliability remains unidentified. Correlated errors or changing $M_e$ invalidate the square identity.

### A.3.2 Exact audit tree and sharp bounds

For $G_A>0$ and $c_A\ge0$, a release costs $c_A$ whether the correction is novel or redundant. Its benefit is $+G_A$ on $U\cap T$, $-G_A$ on $U\cap T^c$, and zero on $U^c$. Without an audit expected net benefit is $G_A(2j-p_U)-c_A$, with the option to decline.

After a source audit, decline on $U^c$. On $U$, the probability-weighted benefit is $G_A(2j-p_U)$ and commissioning is incurred with weight $p_U$. Optimizing this branch gives $V_S$. After a recipient audit, decline on $T^c$. On $T$, novelty occurs with conditional probability $j/p_T$, giving probability-weighted benefit $G_Aj$ and cost $p_Tc_A$. This gives $V_R$. Zero-probability branches are handled without dividing; the positive-part formulas remain valid. The recipient audit must reveal $T$ even for a redundant candidate.

With $j=p_Up_T$, source value first becomes positive at $G_A=c_A/(2p_T-1)$ and recipient value at $c_A/p_U$. The maintained inequality $p_T>(1+p_U)/2$ puts source activation first. When both are active,

$$V_R-V_S=p_U(1-p_T)G_A-(p_T-p_U)c_A.$$

Its positive slope gives the stated crossing. These are release-option values before buying either audit. Different audit prices, availability and opportunity costs can reverse the purchase ranking.

For arbitrary marginals, the four joint masses are $j,p_U-j,p_T-j,1-p_U-p_T+j$. Their nonnegativity is exactly the Fréchet interval. The value difference is continuous piecewise affine in $j$, with kinks at the stated zeros of the two positive parts. A piecewise-affine function on a compact interval attains its extrema at endpoints or kinks; every permitted $j$ defines an admissible joint law, so the bounds are sharp.

### A.3.3 Selected admission and retention

Each period draws a fresh roster case independently conditional on a fixed hidden convention; the only observations are the retained signs and admission categories described here. Take two latent conventions with different original-roster probabilities $p_\ell(y)$ for latent convention $\ell\in\{0,1\}$ for diagnostic sign $y$. For each permitted route $a$, choose admission masses $b_y(a,\ell)$ and retained masses $w_y(a)$ satisfying $0<w_y(a)<b_y(a,\ell)<p_\ell(y)$ and with total admission $\sum_yb_y(a,\ell)$ the same in both conventions. Admit sign $y$ with probability $b_y/p_\ell(y)$ and retain an admitted sign with probability $w_y/b_y$.

The unconditional retained signed mass is $w_y(a)$ in both worlds. Total admitted-but-unlabeled mass is $\sum_yb_y-\sum_yw_y$, and unadmitted mass is $1-\sum_yb_y$; both also match. If hidden signs of unlabeled/rejected cases are not otherwise observed, L0.3 implies that any adaptively chosen sequence of these routes yields the same observable law. For example, the construction is feasible with original sign probabilities $3/4$ versus $1/4$ and sufficiently small common positive admission/retention masses.

This is an existence result for unknown selection under the stated filtration. Known propensities, meaningful rejection reasons, labeled settlements or an independently sampled original roster can change the likelihood and defeat it. The funding-share discussion attached to the historical source is routed to Paper 1; it is not an extra Paper 3 financing proposition.

### A.3.4 Aggregate-settlement permutation

With one order in each of two lanes, conditionally independent Bernoulli outcomes given their probabilities, and equal known margins, aggregate success count has probability-generating function

$$(1-p_1+p_1z)(1-p_2+p_2z).$$

Swapping $p_1,p_2$ leaves all coefficients unchanged. If ordinary releases, priors and hidden transitions preserve the same symmetry, the aggregate-history likelihood cannot distinguish the two fault locations, by L0.3. A release that makes success high-high in one hidden state and low-low in the other changes the count likelihood. Tagged results or unequal known margins can also reveal the lane. Approximate planner experiments are not a proof of an unrestricted optimum; only the exact likelihood symmetry is retained as a main claim.

### A.3.5 Qualified-record filter and sharp P3.5 sign bounds

The P3.3b unfiltered release can cause harm. To translate it into a nonnegative P3.5 receipt, specify an additional perfect filter which rejects all unfavorable transfers before any release. Each live, prospectively registered operating opportunity supplies one IID draw of $(U,T)$; a useful record occurs exactly on $U\cap T$. The denominator is **all such at-risk opportunities through and including the first useful arrival**, including no incident, redundant, rejected, inadmissible and nontransferable outcomes. Then $\lambda_{\rm ev}=j$. Subsequent successor qualification has its separately defined conditional probability $e_{\rm rec}$; it is not the same screening event counted twice. All additional rights, admissibility, observation and review gates are assumed satisfied on $U\cap T$ for this bridge. If another gate $G_{\rm acc}$ can reject that intersection, $\lambda_{\rm ev}=\Pr(U\cap T\cap G_{\rm acc})\le j$, on the same full at-risk denominator. Qualification/filter costs are in the declared commitment schedule.

For fixed prepaid $H_G,C,a$, define
$$F(j)=\frac{H_Gj}{1-a+aj}-C,\quad
j_L=\max(0,p_U+p_T-1),\quad j_U=\min(p_U,p_T).$$
Since $F'(j)=H_G(1-a)/(1-a+aj)^2>0$, the exact signed-NPV identified set is $[F(j_L),F(j_U)]$. All four masses $j,p_U-j,p_T-j,1-p_U-p_T+j$ are nonnegative precisely on this interval, and IID repetition implements each such law. The bounds are therefore sharp, including $F(0)=-C$ for a prepaid attempt with no arrivals. Robust strict activation needs $F(j_L)>0$; robust absence of strict standalone gain needs $F(j_U)\le0$. When the interval straddles zero, the sign is unidentified. Optimized optional project values are instead bounded by $[\max(0,F(j_L)),\max(0,F(j_U))]$.

For $p_U=p_T=1/2$, $\beta=a=1/2$, $H_G=3,C=1$,
$$F(j)=\frac{5j-1}{1+j},\quad
F(1/8)=-1/3,\quad F(3/8)=7/11.$$
The full signed bound is $[-1,1]$ and the strict threshold is $j>1/5$. The joint masses at $1/8$ are $(1/8,3/8,3/8,1/8)$; at $3/8$ they are $(3/8,1/8,1/8,3/8)$. Identical marginals support opposite investment signs. Without this IID/perfect-filter institution the mapping $\lambda=j$ does not follow, and the original harmful-release payoff requires its own decision bounds. None of these conditional calculations identifies a real useful-record rate.

<a id="b7-additional-gate-proof"></a>

**Additional-Gate Monotonicity & Sign-Reversal Note.** Since $U\cap T\cap G_{\rm acc}\subseteq U\cap T$, its indicator is pointwise no larger; taking expectations proves $\lambda_{\rm ev}\le j$ without any independence assumption. Equality holds exactly when $\Pr(U\cap T\cap G_{\rm acc}^c)=0$. Unless acceptance is already part of the measured useful event on the full opportunity denominator, $j$ only bounds the useful-record rate from above. A sample restricted to accepted records changes that denominator and cannot substitute for the required unconditional intersection probability.

In the nontrivial threshold domain $H_G>C$, at fixed $H_G,C,a$, let $\Lambda_{\rm acc}$ be the admissible set of post-gate rates $\Pr(U\cap T\cap G_{\rm acc})$. Monotonicity of $F$ gives the sign test on this set: strict investment is sign-robust only if every $\lambda\in\Lambda_{\rm acc}$ exceeds $\lambda_*$, with cash feasibility separately satisfied; no strict standalone gain is robust if every such $\lambda\le\lambda_*$. If the set crosses the threshold, the sign remains unidentified. For a closed interval $[\ell_{\rm acc},u_{\rm acc}]$ the sharp margin interval is $[F(\ell_{\rm acc}),F(u_{\rm acc})]$ when those endpoints are attainable. The earlier two-event bounds apply unchanged only to their specified filter with no additional rejection of $U\cap T$.

For the existing benchmark $H_G=3,C=1,\beta=1/2,\delta_{\rm obs}=0$, keep $j=3/8$ and introduce an independent gate with probability $1/3$. Then $\lambda_{\rm ev}=j/3=1/8\le j$, and the exact margin falls from $7/11$ to $-1/3$, crossing $\lambda_*=1/5$. Independence constructs this witness; it is not needed for the general inclusion.

## A.4 Portable interfaces and boundaries

### A.4.1 The stationary switching lemma

There is one unresolved state under each incumbent arrangement, with the same primitive laws on every return after failure. Portability is persistent. Mature flows satisfy $v_P>v_I\ge0$ and switching costs are as in P3.4. No financing or calendar restriction changes feasibility, and an effort maximizer exists. If pure costless idling is feasible, include its zero-flow, zero-transition action in both effort menus; the proposition does not silently exclude an available outside option. Let

$$\mathcal B_g(u)=\max_a\{\pi_g(a)+\beta r_g(a)W_g+\beta[1-r_g(a)]u\}.$$

This operator is a contraction with modulus at most $\beta$. Its fixed point is the stay-until-portability value $Q_g$, and rearrangement of its optimal fixed-point inequality gives the ratio formula in the main text. For $u\ge Q_g$, $\mathcal B_g(u)\le u$; at $Q_g$ equality holds.

Allow one arrangement choice before operation at each date. Repeated instantaneous switches have no payoff and are discarded. The full two-arrangement discounted Bellman operator is

$$\mathcal T_P(U)=\max\{\mathcal B_P(U_P),-C_{in}+\mathcal B_I(U_I)\},$$

$$\mathcal T_I(U)=\max\{\mathcal B_I(U_I),-C_{out}+\mathcal B_P(U_P)\}.$$

It is a contraction in the sup norm, so its bounded fixed point is unique. Set

$$\widehat U_P=\max(Q_P,Q_I-C_{in}),\quad
\widehat U_I=\max(Q_I,Q_P-C_{out}).$$

If $\widehat U_P=Q_P$, its stay value is exactly $Q_P$, while its switch value is at most $-C_{in}+\widehat U_I\le Q_P$. If instead $\widehat U_P=Q_I-C_{in}>Q_P$, nonnegative switch costs imply $\widehat U_I=Q_I$; its switch value equals $\widehat U_P$, and its stay value is no larger. The same argument applies to $I$. Thus $\widehat U$ is the unique Bellman value. This proof avoids relying on a noncontractive instantaneous-switch equation when both switch costs are zero.

Integration then delegation follows from the two strict inequalities in P3.4. This is global over the stated two-arrangement effort/switching menu. A joint lab or reserved outside resource can supply an additional continuation and defeat it, as the pinned source example does. Informative failures, changing demand, rights or financing require additional state variables. Waiting can then have value; it is not ruled out by the stationary lemma.

### A.4.2 Speed and the attainable domain

Differentiate $P(\zeta)=G_S(\zeta^{d_I}-\zeta^{d_P})$ for $0<\zeta\le\beta$. Its derivative changes sign where $\zeta^{d_P-d_I}=d_I/d_P$, proving a unique interior maximum on $(0,1)$ and the stated $\zeta^*$. If $\beta\le\zeta^*$, the accessible premium is increasing. At maximal persistence $\rho=1$ it equals $G_S(\beta^{d_I}-\beta^{d_P})$, positive when $\beta<1$. A strictly middle integration interval requires an overhead between both attainable endpoint premiums and the interior maximum. Maxima across changing arrangements or multiple payoff dates need not be single-peaked.

<a id="a5-dormancy-cash-invariance-and-sustained-recursion"></a>

## A.5 Timing, primitive dormancy, funding and true two-generation recursion

All prices and rivals are fixed. The model is risk neutral, with $0<\beta<1$, a declared ordinary comparator, and distinct tagged recipient stakes counted once. Exact constructed arithmetic is kept separate from the proofs and empirical identification.

<a id="a51-exact-experiment-and-comparator"></a>

### A.5.1 Timing and commitment lemma P35.T

Let $\lambda\in(0,1]$, $\delta_{\rm obs}\in[0,1)$, $a=\beta(1-\delta_{\rm obs})$, $D_a=1-a(1-\lambda)>0$, $K_a=\lambda/D_a$. At initiation pay $C_0$. At each still-live date pay $C_F$ before sampling. An arrival triggers $C_E$ before qualification, whose conditional expected receipt discounted back from collection is $H_G$. A miss precedes an independent survival draw. There is no new profitability information between seeing arrival and paying the event commitment. This assumption is essential: discretionary event acceptance on a newly observed quality signal needs its own positive-part expectation.

The committed active value satisfies
$$W=-C_F+\lambda(H_G-C_E)+a(1-\lambda)W.$$
Equivalently, the date-$k$ discounted live-arrival weight is $\lambda[a(1-\lambda)]^k$, while the live-draw weight is $[a(1-\lambda)]^k$. Summing the convergent geometric series gives
$$V_{\rm proto}=W-C_0=(H_G-C_E)K_a-C_0-C_F/D_a.$$
This proves P35.T for every admissible parameter, rather than only the numerical witnesses. Optional abandonment before each live draw changes active value to
$$W^*=\max\{0,-C_F+\lambda(H_G-C_E)+a(1-\lambda)W^*\}
=\max\{0,[\lambda(H_G-C_E)-C_F]/D_a\}.$$
With $C_0\ge0$, strict entry still requires $V_{\rm proto}>0$. This does not solve switching between different protocols or refunds after commitment.

Pure setup $(C,0,0)$ gives $H_GK_a-C$; event $(0,C,0)$ gives $(H_G-C)K_a$; flow $(0,0,C)$ gives $(\lambda H_G-C)/D_a$. Only setup gives P35.3. In the latter two cases unpaid invoices cancel on commercial expiry. If the event invoice instead follows physical arrival after expiry, the cost has discount factor $K_\beta=\lambda/[1-\beta(1-\lambda)]$ and value is $H_GK_a-C K_\beta$. In general $K_a\ne K_\beta$, so sign cancellation fails. With $\beta=1/2,\delta_{\rm obs}=1/2,H_G=5/4,C=1,\lambda=1/8$, the value is $(5/4)(4/25)-2/9=-1/45$; at $\lambda=1$ it is $1/4$.

<a id="b1-contract-specific-prefix-proof"></a>

The cash costs are $c_0,c_E,c_F$, separately from economic commitments. At each subdate the cumulative cash prefix is
$$B_0+A(u)+F(u)-O(u)-c_0
-c_F N_{\rm draw}(u)-c_E I_E^{\rm contract}(u)+Y(u)\ge0,$$
with the billing indicator fixed by the actual contract:
$$I_E^{\rm contract}(u)=
\begin{cases}
1_{\{\text{first live arrival billed by }u\}},&\text{cancel on expiry},\\
1_{\{T_{\rm phys}\le u\}},&\text{invoice survives expiry}.
\end{cases}$$
Here $T_{\rm phys}$ is the first physical-arrival billing subdate, including arrivals after expiry; $A$ is ordinary collections, $F$ net financing, $O$ operating cash outlays, $Y$ actual inquiry collections and $N_{\rm draw}$ the live draws already billed. Costs precede that draw's possible receipt; evaluate the prefix before and after each event. On a post-expiry arrival the commercial receipt is zero, but a surviving invoice is still debited. **The live-only cash test is invalid for this contract.** Foregone ordinary collections enter the actual $A,O$ plan once. The economic opportunity-cost difference $C_i-c_i$ is not an extra invoice. No finite cash reserve alone guarantees an unbounded run of flow payments; guaranteed refill can.

For the referee's boundary take $B_0=c_E=C_E=1$, $\lambda=\delta_{\rm obs}=1/2$ and no other inquiry fee. A miss at zero, expiry, then physical arrival at the next draw has probability $(1-\lambda)\delta_{\rm obs}\lambda=1/8$. Suppose the reserved unit is spent on an ordinary outlay upon expiry and no cash arrives before that record. The live-only prefix gives $1-1-0=0$ on this path. The surviving invoice instead gives $1-1-1=-1$ at its billing subdate, with no commercial receipt. Hence the corrected test rejects the plan. Keeping the unit reserved until billing gives $1-0-1=0$. Under cancel-on-expiry the invoice is absent and the ordinary outlay leaves zero. The surviving-invoice NPV already includes $C_EK_\beta$; correct expected valuation cannot cure the one-unit pathwise cash shortfall.

For B1, $\beta=a=1/2,H_G=3,C=1$. At $\lambda=1/8$, $D_a=9/16,K_a=2/9$, hence setup $-1/3$ and event $4/9$. At $\lambda=1/4$, $K_a=2/5$, hence setup $1/5$ and flow $-2/5$. At constant $H_G>C$, event value stays positive for every positive $\lambda$, even along a sequence tending to zero. A supplier whose identical real setup costs $C$ in present value requires live-event fee $C/K_a$ for zero rent; substitution gives exactly the prepaid NPV. Timing comparisons at equal face charges therefore describe different risk-bearing technologies or offered terms.

The concrete prepaid primitive is nonrefundable instrumentation and a validation-slot reservation completed before an admissible test is generated. Tagging by itself is not a proof of that institution.

<a id="a52-threshold-algebra-and-domains"></a>

### A.5.2 Prepaid activation threshold P3.5a

With $(C_0,C_E,C_F)=(C,0,0)$,
$$\Delta=\frac{H_G\lambda}{1-a+a\lambda}-C.$$
Receipt is increasing in $\lambda$ and bounded by $H_G$. If $H_G<C$, all margins are negative; if $H_G=C$, only $\lambda=1$ can tie. If $H_G>C$, then $H_G-aC>0$ and
$$\Delta=\frac{(H_G-aC)\lambda-C(1-a)}{1-a+a\lambda}
=\frac{(H_G-aC)(\lambda-\lambda_*)}{1-a+a\lambda},\quad
\lambda_*=\frac{C(1-a)}{H_G-aC}\in(0,1).$$
This proves the strict threshold and equality boundary without dividing by an unchecked denominator. With an additional acceptance, safety or permission gate, the $\lambda$ here is the post-gate $\Pr(U\cap T\cap G_{\rm acc})$, not its upper bound $j$; apply the admissible-set sign test in [A.3.5](#b7-additional-gate-proof). Cash feasibility is a separate question. Under the stationary fixed-technology menu, starting now rather than leaving a permanent positive opportunity unused is optimal in slack cash; with cash constraints a later funded start can dominate current infeasibility. A cost-changing successor instead needs A.5.8.

For the illustrative $\lambda=f^\gamma$, $0<f<1$, strict gain equivalently requires $\gamma<\log(\lambda_*)/\log f$. At $f=1$ changing $\gamma$ does not change arrival. A selected-record frequency or a continuous record intensity is not this per-opportunity probability.

<a id="a53-stopped-sum-verification-of-optimal-dormancy"></a>

### A.5.3 Primitive dormant set and separate all-histories certificate

#### P35.D: explicit technology and claimants

At an **unstarted** state an ordinary mature core is feasible with $L=0$ and spendable $B\ge0$; its zero-inquiry cash plan remains feasible. The archive $\mathcal M$ contains any finite set of procedures with $c_m\in[1/2,\bar c]$ and $\lambda_m\in(0,1/8]$, where $\bar c<\infty$. Let $\beta=1/2$, no expiry or collection delay, and each distinct recipient cohort have a single receipt $G\le3$. Every way of becoming a claimant to that receipt requires fresh instrumentation $c_m$ and an initial exclusive validation reservation worth $1/2$. There are no inherited free instrumented projects at the initial state. This setup is required **before** generation of any admissible natural, perturbed or bought record; an untagged record cannot be certified retroactively.

Normal operation and retained ordinary procedures yield the same declared core-plus-slot flow $r_{\rm op}$. A known-error rollback yields $r_{\rm op}-\ell$, $\ell\ge0$, and no new useful record. Thus their ordinary residuals relative to the comparator are exactly zero or $-\ell$, not an assumed optimality condition. Setup uses cash $c_m$ and forgoes $1/2$ of otherwise attainable slot value once, so $C_m=c_m+1/2$. The ordinary core's guaranteed cash surplus $s>0$ survives the inquiry; all actual diversions are already charged. Later automated natural observations have zero incremental resource cost. A single nonparallelizable validation interface permits at most one instrumented or pending cohort: complete or abandon before another start. It permits **one** evidence route before each date's draw.

An active protocol admits: natural sampling with any saved eligible procedure at rate at most $1/8$; wait; abandon without refund; buy a reference at $q_{\rm ref}\ge3/4$; or make a genuinely informative perturbation at $q_{\rm pert}\ge3/4$. Each paid fresh test consumes today's interface, is paid now, and yields a guaranteed useful record next date. It cannot run alongside a natural draw. A natural miss retains the active state; a qualifying record pays $G\le3$ once and finishes. Fresh-test fees are actual resource costs and cash outlays. The cohort tag cannot be reused to earn another stake.

On success append $m^+$ with
$$c_{m^+}=(c_m+1/2)/2,\qquad\lambda_{m^+}=\lambda_m/2.$$
The old procedure remains; failure preserves the archive. These primitive transitions imply $c_{m^+}\ge1/2$, $c_{m^+}\le\bar c$ and $0<\lambda_{m^+}\le1/8$. Rollback to any saved procedure preserves the same bounds. Thus the procedure can genuinely lower future cost, while never removing the fixed resource floor. Each fresh cohort has independent record eligibility and its own stake; no additional cross-cohort data spillover or resale right is available.

Include external providers and a competent joint lab as implementers of **every** same contingent program, including a possibly stronger preparation technology already at the cost floor. They have the same irreducible physical setup/validation requirements, evidence interface and transferable rights. Competitive invoices charge real dated costs with zero incremental rent; a guaranteed-next-date turnkey package costs at least $1/2+1/2+3/4=7/4$ at initiation. It delivers at most $3$ next date. Alternative contingent prices with the same present cost are allowed. This grants the partner every internal contingent program and potentially lower preparation cost. Literal two-way equivalence is unnecessary: the same uniform resource-bound proof defeats this stronger comparator. It is a restriction on the common technology, not a general statement that outside labs cannot be faster or cheaper.

The modeled system consists of these claimants to the **same exclusive** cohort stake and competitive test/turnkey providers. No other customer pool, subsidy, resale payoff or exogenous wealth transfer is a reward. Internal fees cancel on consolidation; the supplier's real resource costs are counted once. Voluntary trade must satisfy both counterparties' participation. These premises make total-system and internal dormancy different, well-defined claims.

#### Active bound, phase closure and optimal dormancy

Let $U=3/4$. At any paid active state, the following bounds hold, even in unlimited cash:
$$\begin{aligned}
\text{natural sample}&\le3\lambda+\tfrac12(1-\lambda)U
\le\tfrac38+\tfrac7{16}\tfrac34=\tfrac{45}{64}<U,\\
\text{reference or perturbation}&\le-q+\tfrac12\,3\le U,\\
\text{wait}&\le U/2,\qquad \text{abandon}=0.
\end{aligned}$$
The natural expression increases with $\lambda$ because $3-U/2>0$, so bounding every saved procedure by $1/8$ justifies the second inequality. The bound holds when reference purchase is chosen adaptively after any sequence of misses; it is not merely a comparison of initiation-date routes.

Assign potential zero to unstarted-cohort states, $U$ to paid active states, and the actual discounted face-value bound to a pending guaranteed test/receipt. Completion pays its stake once and returns to an unstarted state in the proved archive bounds. A new internal start has potential-adjusted payoff at most $-C_m+U\le-1/4$. A turnkey next-date package has value at most $-7/4+3/2=-1/4$. An external implementation of another adaptive schedule obeys the same action inequalities. Provider fees and profits cannot add joint surplus; any attempted rent transfer either leaves the same bound or violates another voluntary participant's payoff constraint.

Finite-horizon backward induction establishes these potential inequalities for every adapted policy. All positive rewards/potentials are uniformly bounded, at most one start is admitted per date, and $\beta<1$, so the discounted terminal potential tends to zero. Passing to the infinite horizon proves nonpositive total incremental payoff from every unstarted state. Any policy with a finite start on a positive-probability event has a strictly negative expected discounted initiation residual. The zero-start ordinary policy attains zero; it is therefore optimal, and every optimum has zero starts. Cash growth or fair financing can only relax feasibility within an action menu already dominated in unlimited cash.

This proves membership and no escape from primitives. The expanded phase set is closed under all transitions, but its active off-path states have positive sunk-cost continuation; **zero value is asserted only at the unstarted states**. A real archive improvement need not unlock positive future value because all subsequent starts retain the same bound.

Nonemptiness is constructive: $B=2$, mature bridge zero, $c=1/2,\lambda=1/8$, both fresh-test fees $3/4$ and $s>0$. Setup-plus-reference cash $5/4$ and the $7/4$ turnkey invoice are affordable. Economic loss, rather than an unavailable alternative, establishes dormancy.

#### Sharp fresh-record boundary within this menu

For minimum fresh-test fee $q_{\min}$, a common active bound is
$$\bar U=\max\{2/3,\ 3/2-q_{\min},\ 0\}.$$
Indeed $2/3$ solves the natural-sampling fixed point at $\lambda=1/8$; any $u\ge2/3$ satisfies $3/8+(7/16)u\le u$. The other displayed entries are the guaranteed next-date action values. Their maximum satisfies every Bellman inequality and is attained by an appropriate stationary action at the boundary technology. Thus $q_{\rm ref},q_{\rm pert}\ge1/2$ implies $\bar U\le1$ and weak dormancy; strict fee floors above $1/2$ imply $\bar U<1$ and strict dormancy. The concrete $3/4$ region yields the sharper $-1/4$ initiation bound.

With $c=1/2,C=1,q_{\rm ref}=1/4$, the genuinely feasible B2 reference deviation is $-1-1/4+(1/2)3=1/4$, and its direct cash cost is $3/4$. If an alternative supplier technology offers a guaranteed-next-date turnkey route at price $p<3/2$, externally purchased inquiry can likewise be profitable with zero internal starts. This is internal dormancy with system activity, outside P35.D.

Two boundaries are especially consequential. If setup can be postponed until after the reference is generated, $-3/4+(1/2)(3-1)=1/4$ defeats the strict-region claim. If a natural draw and a next-date reference can run simultaneously, at $\lambda=1/8,q=1/2$ their active value is $-1/2+3[1/8+(1/2)(7/8)]=19/16$, giving entry $3/16$. The physical ordering and nonparallelizable interface are explicit primitives, not consequences deduced from “prospective tagging.” These defeating routes are retained as boundaries and checked exactly.

#### Separate sufficient certificate for richer state spaces

For an arbitrary declared action menu, suppose the optimized ordinary comparator includes all non-inquiry alternatives. Let $\sigma_k$ be adapted initiation times. If total incremental payoff consists of additive cohort receipts minus initiation costs and an ordinary residual at most zero, and later controls cannot increase a started cohort's receipt beyond its **full** conditional priced bound, then
$$J(\pi)\le E\sum_k\beta^{\sigma_k}
\{E[\text{own discounted cohort receipt}\mid\mathcal F_{\sigma_k}]-C_k\}.$$
Bounded stakes/costs and at most one start per period justify absolute integrability, the tower property and exchange of sum and expectation. Abandonment without refunds or saved later costs cannot raise the stated bound.

A forward-invariant set where every deviation-reachable complete margin is nonpositive therefore has ordinary value as a Bellman supersolution. Strictly negative initiation margins exclude positive-probability starts. This is a **sufficient certificate**, not an algorithm for locating the set from today's $\Delta$ or $(B,f)$. Richer menus may admit reference purchases, rights changes, improved next-generation technology or resale. They must enter the full action value; checking only the observed ordinary path is invalid. P35.D supplies a primitive closed phase construction, whereas P3.5b shows exactly why a current standalone margin cannot establish membership.

<a id="a54-dated-financing-and-the-bridge"></a>

### A.5.4 Dated finance and ordinary-receipt borrowing

For a fixed post-diversion operating plan, let $O_t(u)$ be mandatory cumulative cash outlays and $A_t(u)$ certain collections through $t+u$, excluding uncertain inquiry receipts. Then
$$L_t=\sup_{u\ge0}[O_t(u)-A_t(u)]_+.$$
With $c$ the sole extra upfront cash outlay and no finance, all zero-inquiry-receipt prefixes hold iff $B_t\ge c+L_t$. Necessity for every actual project policy also needs an admissible zero-receipt path; otherwise this is a robust sufficient rule, not a necessary constraint for a guaranteed-receipt project. An enforceable advance changes $A,F$ at its actual dates.

For the continuous-flow empty pipeline, ordinary outlays are $w$ per unit time and gross collections $w+s$ start after $d$. Before any inquiry receipt,
$$B(t)=
\begin{cases}
B_0-c-wt,&0\le t\le d,\\
B_0-c-wd+s(t-d),&t\ge d.
\end{cases}$$
Its minimum is at $d$, giving immediate requirement $c+wd$. With no research set $c=0$. For $wd\le B_0<c+wd$, after warmup the date $d+(c+wd-B_0)/s$ reaches spendable $c$; mature $L_t=0$. Thus the bridge is never charged as a fresh cost every generation. Below $wd$, the indivisible operating plan is infeasible only in the autarkic menu without other cash, scaled operation or credit.

**B5 loan.** Let $B_0=w=s=1,d=2,c=2,\beta=9/10$. A competitive lender advances one at date zero against enforceable ordinary receipts and receives $R=(10/9)^4=10000/6561$ at date four. The resulting cash path is
$$B(t)=2-t\ (0\le t\le2),\quad
B(t)=t-2\ (2\le t<4),\quad
B(t)=t-2-R\ (4\le t<6).$$
The first segment decreases to zero; the second increases to two; after repayment the third begins at $2-R=3122/6561>0$ and increases. At date six cash before inquiry is $4-R=16244/6561>2$, so paying $c=2$ leaves $3122/6561>0$. Between these knots the cash path is linear with the stated slope, proving **every** prefix, not just endpoint solvency. No successor receipt secures the loan. Lender/borrower financing NPV is zero because $\beta^4R=1$.

The loan thus exits the low-cash liquidity trap without changing the technology. At the high state $z_{\rm op}=10$ the project margin remains $-213/119$; adding a fair zero-NPV loan cannot change its economic sign under the same menu. Within P35.D the stronger all-route proof is likewise unchanged by relaxing cash. Subsidies or financing contracts that alter production incentives, rights or resource prices are different actions, not this loan.

A precise non-pledgeable alternative is a senior covenant prohibiting receivable assignments **and** new unsecured/junior borrowing, with retained-cash investment permitted and no new-equity/prepayment action offered. It excludes the B5 advance and restores the autarkic prefix. Unassignability alone would not rule out unsecured debt; Paper 1's hidden validation action alone is also insufficient. General contracting and procurement remain Paper 1's ownership.

<a id="a55-a-constructive-recurrent-self-funding-set"></a>

### A.5.5 Fixed-technology recurrent funding invariant

Take the prepaid fixed-technology restriction with $\Delta>0$, $\lambda>0$, guaranteed mature core surplus $s>0$ after diversion/replenished working capital, retained predecessor after failure and fresh stakes/evidence after each cycle. Each accepted receivable is collectible after $d$ and cannot be cancelled by later expiry. Expiry concerns a focal commercial opportunity only.

Let $X$ be cash above its actual current operating bridge. With $M=\lceil c/s\rceil\ge1$, start only if $X\ge c$. Finish the declared protocol, wait until settlement, then allow $M$ refill periods. Ignoring other surplus during the protocol gives
$$X_{n+1}\ge X_n-c+sM+Y_n\ge X_n,\qquad Y_n\ge0.$$
This holds on **every** success/failure history, including arbitrarily long strings of zero receipts. The within-cycle prefix follows from A.5.4. If inquiry diversion lowers actual collections, that effect must already be included in $L_t$ and the guaranteed $s$.

For an exact conservative renewal policy, keep the physical diagnostic clock running until its first arrival $T$, even if the commercial opportunity has expired; no further setup, flow or event bill is incurred under prepayment. Then wait $d+M$ and reset. IID cycles have
$$L=T+d+M,\quad E[L]=(1-\lambda)/\lambda+d+M<\infty,$$
$$q_\beta=E[\beta^L]=\beta^{d+M}\frac{\lambda}{1-\beta(1-\lambda)}<1.$$
Commercial qualification probability is
$$p_{\rm com}=e_{\rm rec}E[(1-\delta_{\rm obs})^T]
=\frac{e_{\rm rec}\lambda}{1-(1-\delta_{\rm obs})(1-\lambda)}>0.$$
Renewal/renewal-reward laws give almost-sure attempt rate $1/E[L]$ and commercial-success rate $p_{\rm com}/E[L]$. Bounded rewards, IID regeneration and positive finite mean are the relevant assumptions. Qualification can advance a label while leaving technology fixed; it does not demonstrate improved next-inquiry cost or yield.

For this constructed policy, conditional future payoff resets independently of the preceding cycle:
$$V_{\rm regen}=\Delta+q_\beta V_{\rm regen}
=\Delta/(1-q_\beta)>0.$$
A permissible dividend can reset excess cash without creating another reward; alternatively excess cash is simply unused since it does not change this fixed policy. A finite operating/refill path to such a state makes permanent abstention suboptimal. The proof does not optimize cadence or assert all optimal policies have this rate.

Observing expiry and resetting sooner would change $L$ and requires its own calculation. Destruction of the operating core, absence of a fresh opportunity after failure, nonrenewing stakes or merely expected rather than guaranteed surplus invalidates the construction. With finite cash and no guaranteed refill/insurance/finance, a positive expected NPV can coexist with bankruptcy after a sufficiently long failure streak.

<a id="a56-cash-rich-dormancy-and-ordinal-extensions"></a>

### A.5.6 Ordinal delays and decomposed Cash-Rich witness

Let $T\in\mathbb N_0\cup\{\infty\}$ and let independent preacceptance survival be $S(k)$, nonincreasing and in $[0,1]$. Define $g(k)=\beta^kS(k)$, $g(\infty)=0$. Arrival hazards $q_k$ give
$$\Phi=E[g(T)]=\sum_{k\ge0}g(k)q_k\prod_{u<k}(1-q_u),\quad R=H_G\Phi.$$
No finite mean for $T$ is needed for the discounted receipt. If survival or yield correlates with arrival, use the full conditional/joint law; a common marginal $S$ is insufficient.

For first-order stochastic dominance, $T'$ later means $\Pr(T'\le k)\le\Pr(T\le k)$ for every $k$. Since $g$ is nonincreasing and tends to zero,
$$E[g(T)]=\sum_{k\ge0}[g(k)-g(k+1)]\Pr(T\le k).$$
All summands have nonnegative weights; substituting the smaller CDF proves $\Phi'\le\Phi$. Strict inequality needs a strict CDF gap where the weight is positive. Holding $H_G$ fixed and increasing $C$ weakly reduces $\Delta=H_G\Phi-C$. A sign reversal needs endpoints on opposite sides of zero, and all-action dormancy still requires A.5.3.

The B4 laws have equal mean one: geometric $\lambda=1/2$ has $(1-\lambda)/\lambda=1$ and deterministic $T=1$ has mean one. At $\beta=1/2$ their factors are $2/3$ and $1/2$, and at $C/H_G=3/5$ the margins are $1/15$ and $-1/10$. Their CDFs cross: at zero $1/2>0$, at one $3/4<1$. They are not ordered by FOSD, even though both have nondecreasing age hazards on their supports. Mean waiting time cannot replace $\Phi$.

In the geometric restriction
$$R_\lambda=\frac{H_G(1-a)}{(1-a+a\lambda)^2}>0,$$
and the chain rule proves P35.5. This is a fixed-rival, fixed-stake comparison. Endogenous workload and any changing stake, capture, price or cost add their actual derivative terms.

For the exact retained witness,
$$a=81/100,\quad H_G=243/20,\quad R(1/2)=1215/119.$$
The pure opportunity-cost move fixes evidence $\lambda=1/2$:
$$R(1/2)-7=382/119,\qquad R(1/2)-12=-213/119.$$
The pure starvation move fixes cost $12$:
$$R(1)-12=243/20-12=3/20,\qquad R(1/2)-12=-213/119.$$
At that cost $\lambda_*=76/81$. Thus scarcity is pivotal to the endpoint but did not change across the original two funded states.

For a combined example on $z_{\rm op}\in[5,10]$, set $B=s=v_{\rm op}=z_{\rm op}$ and donor $f=5/z_{\rm op},\gamma=1$. At five, $C=7,\lambda=1,\Delta=103/20$; at ten, $C=12,\lambda=1/2,\Delta=-213/119$. Both fund $c+wd=4$. Recipient exposure is separate and fixed. These are constructed units, not calibrated operating figures. The low state $z=1$ in the original fixed-$f$ witness is an autarkic liquidity trap only; A.5.4's ordinary-receipt loan exits it. At $z=3$ the original core can operate and later fund a positive project.

<a id="a57-no-renewal-stopping-bound-and-its-limits"></a>

### A.5.7 Portable stopping and exposure boundary

For generation-indexed prepaid projects set $n_*=\inf\{n:H_{G,n}\Phi_n\le C_n\}$. The empty set gives infinity. This indexes qualified technological generations; failures, refill waits and optional ties mean neither the number of attempts nor calendar stopping time equals $n_*$. A first weak failure defines a tail only if later margins remain nonpositive. This is a one-way standalone criterion until all other actions and recursive continuation premiums are defeated.

For $\lambda_n=f_0^\gamma\eta^{\gamma n}$, fixed $H_G>C$, $\gamma>0$, $0<\eta<1$, and $\lambda_0>\lambda_*$, monotonicity of $R$ yields the first weak stop when $\lambda_n\le\lambda_*$. Taking logs and reversing the inequality when dividing by the negative $\gamma\log\eta$ gives P35.6. If initially at/below the threshold, set $n_{\rm stop}=0$. Equality permits ties. Under live-event payment with fixed $H_G>C$, all positive $\lambda_n$ still yield positive NPV; this finite-depth prepaid claim does not apply.

More generally, if $T_n\to\infty$ in probability, then for every integer $k$
$$\Phi_n\le\Pr(T_n\le k)+\beta^{k+1}.$$
First take $n\to\infty$, then $k\to\infty$: $\Phi_n\to0$. If $H_{G,n}\le\bar H<\infty$ and $C_n\ge\underline C>0$, choose $k$ so $\bar H\beta^{k+1}<\underline C/2$, then a finite $N$ so $\bar H\Pr(T_n\le k)<\underline C/2$ for all $n\ge N$. Every later margin is negative. An informative reference floor can prevent this limit.

An **all-action** tail needs corresponding uniform bounds over every deviation-reachable route and the absence of a positive unpriced continuation: restored evidence by rollback, bought tests, increasing stakes, cost improvements and organizational alternatives otherwise break the inference. A.5.3 gives one such proof; an ordinary realized failure path does not.

Exposure supplies a different route to stopping. If donor failures improve a distinct fresh recipient population, fixed $G$ is coherent and isolates delay. For a single fixed pool, write benefit as the sum of avoidable losses over at most $Nf_n$ defective jobs, each bounded by $b$. Then $G_n\le Nb f_n$. Consequently $G_n\to0$ implies $H_{G,n}\Phi_n\to0$ even with $\Phi_n=1$, provided capture/yield are at most one and costs have a positive floor. A purchased timely reference cannot restore depleted exposure.

For the geometric fixed-stake expression, maintaining strict gain as $\lambda_n\to0$ requires
$$G_n>\frac{C}{\theta e_{\rm rec}\beta^d}
\left(\frac{1-a}{\lambda_n}+a\right).$$
Any proposed market expansion that supplies this growing stake must itself be feasible and priced. It is not implied by the failure process.

### A.5.8 Two-generation recursion, dated completion and cash

Let two fresh opportunities occur at dates zero and one. Define the date-one continuation relative to its ordinary alternative:
$$W_1(m)=[\theta_1 e_1(m)G_1-c_1(m)-h_1v_1]_+.$$
The next-cohort collection lag is zero (equivalently, $G_1$ is its date-one present value), and there are no later cohorts. The first inquiry's own value $\Delta_0$ excludes the date-one stake. Both first-action branches reach the same date-one opportunity with matched non-procedure resources and slack cash. Qualification occurs with probability $e_0$ and changes next-inquiry cost or yield; failure retains $m_0$. The old procedure always remains available. The functions and evaluators are held fixed except for the specified causal cost reduction or yield increase of $m^+$. Each pure improvement weakly dominates $m_0$; with other tradeoffs replace $W_1(m^+)$ by $\max\{W_1(m_0),[\text{new margin}]_+\}$ to retain the old option.

Backward induction gives
$$Q_{\rm start}=\Delta_0+\beta[e_0W_1(m^+)+(1-e_0)W_1(m_0)],\qquad
Q_{\rm skip}=\beta W_1(m_0).$$
Subtracting proves P35.R. In a matched frozen-procedure control the same first outcomes, cash and clocks occur, but $m^+$ is unavailable at the second inquiry. Its first-start advantage is exactly $\Delta_0$. The premium therefore comes from a changed next-inquiry technology, rather than a relabeled succession of projects.

For $\Delta_0<0$ and $\beta e_0>0$, strict rescue occurs iff
$$\Delta W_1>-\Delta_0/(\beta e_0).$$
At equality start and skip tie. If $\beta e_0\overline{\Delta W}_1\le-\Delta_0$, a proved continuation upper bound rules out strict rescue. If $e_0=0$, or the continuation premium is zero, a negative first margin cannot be rescued. **Total two-generation dormancy** additionally requires $W_1(m_0)=0$; otherwise skipping now may still be followed by a profitable ordinary-procedure inquiry at date one.

B3 sets $\beta=1/2,G_0=G_1=4,e_0=e_1=\theta=1,hv=3/2,c_0=c_1(m_0)=3,c_1(m^+)=1$. It gives $\Delta_0=-1/2,W_1(m^+)=3/2,W_1(m_0)=0$ and total $1/4$. Cash $4$ covers $3+1$ before either receipt; no borrowing or expected-receipt assumption supplies the result. The strict premium threshold is $\Delta W_1>1$. This is an exact counterexample to myopic stopping and a positive recursive theorem within this two-generation technology.

For random completion, define a **common public next-opportunity clock** $\tau\ge1$ available under both first actions, and qualification event $Q$ by that time. Let $X_\tau^I,X_\tau^O$ include dated cash, receivables, obligations, evidence and resource capacities. The ordinary interim/continuation alternatives must be feasible under both branches, with any differences priced in the first-cohort increment $\Delta_0^{dated}$. A feasible later inquiry value $W_{1,\tau}(X,m)$ includes only later-opportunity incremental rewards. First-cohort receivables counted in $\Delta_0^{dated}$ enter its feasibility constraints but not its reward again.

Under these common-clock/accounting assumptions the exact comparison is
$$\Delta_0^{dated}
+E[\beta^\tau\{W_{1,\tau}(X_\tau^I,m_Q)-W_{1,\tau}(X_\tau^O,m_0)\}],$$
where $m_Q=m^+$ on $Q$ and $m_0$ otherwise. Add and subtract $W_{1,\tau}(X_\tau^I,m_0)$ to split continuation into
$$E[\beta^\tau1_Q\{W_{1,\tau}(X_\tau^I,m^+)-W_{1,\tau}(X_\tau^I,m_0)\}]
+E[\beta^\tau\{W_{1,\tau}(X_\tau^I,m_0)-W_{1,\tau}(X_\tau^O,m_0)\}].$$
The first term is the causal technology premium at the start-branch state. The second is the cash/evidence/other-state effect, which need not be positive. In slack cash with matched non-procedure states and stationary opportunities it vanishes, leaving $E[\beta^\tau1_Q\Delta W_1]$. Deterministic date-1 completion is sufficient, not necessary, for the premium to equal $\beta e_0\Delta W_1$. No substitution of a mean completion time or independent success probability is valid without those extra assumptions. For illustration, equally likely dates one and two, certain qualification, $\beta=1/2,\Delta W_1=3/2$ give premium $9/16$; a separately priced first-cohort loss fixed at $1/2$ is then rescued by $1/16$. This is a continuation-discount illustration (for example, only artifact release is delayed), not B3 with its gross receipt silently delayed; if that receipt moves, reprice $\Delta_0^{dated}$ as well.

<a id="b3-qualified-history-timing-proof"></a>

For a constant $\Delta W_1>0$, $e_0=\Pr(Q)>0$, $\tau\ge1$ and $0<\beta<1$ under these matched-state/common-clock assumptions,
$$\beta e_0\Delta W_1-E[\beta^\tau1_Q\Delta W_1]
=\Delta W_1E[(\beta-\beta^\tau)1_Q]\ge0.$$
The integrand vanishes on $Q$ exactly at $\tau=1$ and is strictly positive on $Q\cap\{\tau>1\}$. Thus equality holds iff $\Pr(Q,\tau>1)=0$. A random clock therefore preserves the exact date-1 premium whenever every qualifying history finishes at date one; non-qualifying histories must leave continuation equal to waiting, with no opportunity/cash-clock displacement relative to the $m_0$ control. Their completion dates need not be deterministic. If $\Delta W_1=0$ or $e_0=0$, equality is trivial and does not identify timing.

The referee's equally likely $(\tau,1_Q)=(1,1),(2,0)$ yields $1/4=\beta e_0\Delta W_1$ at $\beta=1/2,\Delta W_1=1$. Splitting its failure mass equally between dates two and three makes failure timing itself random: probabilities $1/2,1/4,1/4$ on $(1,1),(2,0),(3,0)$ still give $e_0=1/2$ and premium $1/4$. This clock is common to start and skip, and failure has zero continuation difference. The activation comparison is $\Delta_0^{dated}+\beta e_0\Delta W_1$; writing $\Delta_0$ requires that its first-cohort accounting remain unchanged. Random qualifying dates retain the discounted expectation, and action-dependent opportunity/cash clocks retain the full state-contingent comparisons below.

Every admissible policy satisfies
$$B_0+\text{cumulative actual collections}
+\text{cumulative net financing}
-\text{cumulative cash outlays}\ge0$$
at every subdate on every supported history, with costs before any same-draw receipt. At the last stage, lack of cash removes an inquiry from $W_{1,\tau}$ even when its NPV is positive. An initial buffer covering both direct outlays is sufficient for the B3 paths; it is not a general necessary threshold when actual collections or credit arrive earlier.

If starting changes the opportunity clock or prevents an intervening option, the common-clock identity is not the activation rule. Instead define full semi-Markov values
$$Q_I=E\!\left[\sum_{t<\tau_I}\beta^tr_t^I+\beta^{\tau_I}V_1(S_{\tau_I}^I)\right],\quad
Q_O=\sup_{\pi\in\Pi_{\rm skip}}
E\!\left[\sum_{t<\tau_\pi}\beta^tr_t^\pi+\beta^{\tau_\pi}V_1(S_{\tau_\pi}^\pi)\right].$$
Here $V_1$ includes all outstanding receivables not already in collected rewards, and $\Pi_{\rm skip}$ contains every feasible retained, waiting, financing and contracting continuation. Start iff its full feasible action value beats the best alternative. This prices delay and cash selection without counting a future receipt twice. It is a general Bellman prescription, not a claimed solved perpetual model.

<a id="a58-sandbox-funded-null-and-verification-status"></a>

### A.5.9 Verification, sandbox and historical-null boundaries

In the supplied-interface prepaid limit $\theta=1,\lambda=1,v_{\rm op}=0,d=\delta_{\rm obs}=0$, the margin is $e_{\rm rec}G-c$. No separate organizational theory is needed to compute it; even binding cash and slots can be handled by a faithfully delegated agent. A.0's implementation equivalence applies when all contingent constraints are represented.

The archived FUNDED_EMBODIED four-date equilibrium, cash 120 and its selected zero-attempt result remain unchanged. These new mechanisms do not estimate its parameters, explain its particular selector, or re-solve it. Its attribution and all actual-deployment activation parameters remain null.

The only numerical verification is the under-220-line Fraction checker. It checks the timing identities, primitive action bounds and boundaries, recursive and dated witnesses, delay non-ordering, decomposed signs, the ordinary-receipt loan, renewal, stopping, and identification counterexamples. Finite identities complement the proofs above; they cannot certify all-history validity, empirical identification, priority or Gate B. No solver, policy enumeration, NumPy sweep or historical simulation is invoked.

## A.6 Common cost and strategic boundaries

Against fixed rival behavior on corresponding histories, take a finite common game tree with perfect recall and the same feasible policies and chance laws throughout a surcharge interval $\mathcal C$. The objective is risk-neutral expected additive monetary payoff. If $n_t\ge0$ counts the designated attempts, the surcharge contributes exactly $-c\,d_t^{obj}n_t$; every other payoff component is held independent of $c$. A fixed complete policy induces one history distribution, so linearity of expectation yields

$$V^\sigma(c)=A_\sigma-cN_\sigma,\qquad N_\sigma=E\sum_t d_t^{obj}n_t\ge0.$$

$A_\sigma$ is an algebraic intercept if zero is outside the feasible interval. Finite perfect-recall expected-payoff decision problems admit a pure optimal response; maximizing over the finite pure contingent-policy set gives the nonincreasing convex piecewise-affine envelope. Optimality at $c_1<c_2$ yields

$$A_1-c_1N_1\ge A_2-c_1N_2,\qquad A_2-c_2N_2\ge A_1-c_2N_1,$$

so $(c_2-c_1)(N_1-N_2)\ge0$. This is about total objective-weighted attempts, not each current action.

A policy's optimal region intersects all $A_\sigma-A_\tau-c(N_\sigma-N_\tau)\ge0$. Pairwise equality supplies an actual boundary only if no third policy dominates. A vector of additive charges gives half-spaces on a common feasible tree. Cash thresholds changing the tree invalidate a global extension across those boundaries.

For a fixed complete behavioral profile under perfect monitoring, let $A_i(h),N_i(h)$ be conditional intercept/count under the profile, and $A_i(h,a),N_i(h,a)$ force one current action, average over rivals' simultaneous actions and return to the profile. All-history one-shot inequalities

$$A_i(h)-A_i(h,a)-c[N_i(h)-N_i(h,a)]\ge0$$

are sufficient for subgame perfection by backward induction, including off-path histories. Two supported actions must tie; fixed probabilities over an open cost interval require equal intercepts and equal conditional counts. Equal immediate attempt counts alone are insufficient. Private information requires an information-set/belief analysis.

**Regular two-player mixed-support branches.** At a continuation matrix game with rational payoff entries, fix each player’s positive support. Normalization and supported-action indifference form augmented linear systems for the opponent’s probabilities and each player’s value: for example, $A_{S_1,S_2}y=v_1\mathbf 1$ and $\mathbf 1^\top y=1$, with the analogous system for $x,v_2$. On a square nonsingular regular system, Cramer’s rule gives rational probabilities and values. The branch is valid only where its determinants are nonzero, probabilities satisfy normalization/positivity, and all inactive-action deviation inequalities hold. Inequalities must retain denominator signs. Finite backward induction preserves rationality when transition probabilities, payoffs and the remaining operations are rational. Rectangular/degenerate supports, singular systems and more-player multilinear indifference equations require a separate analysis; rationality is not asserted for them.

**Preserved strategic counterexample.** Each firm chooses entry/research $E$, paying common charge $c$, or outside option $O$:

| | Firm 2 E | Firm 2 O |
| --- | --- | --- |
| Firm 1 E | $(5-c,1-c)$ | $(10-c,0)$ |
| Firm 1 O | $(0,3-c)$ | $(0,0)$ |

For $0<c<1$, firm 1 strictly prefers E and firm 2's best response is E. For $1<c<3$, firm 1 still strictly prefers E and firm 2 chooses O. These unique equilibria give firm 1 the branches $5-c$ and $10-c$. Its equilibrium profit can jump upward as the common charge rises. No uniqueness is claimed at $c=1$. The numbers are an analytical counterexample in constructed units, not a new synthetic simulation.

P3.5's partial derivatives hold these rival responses and the market/rights menu fixed. Endogenous withdrawal, entry or disclosure may change capture, gross stakes, cash surplus, opportunity cost or arrival/survival law. Fixed-policy convexity and the dormancy surface do not sign that equilibrium response. The globally reoptimized correspondence remains uncomputed; no frozen oracle is invoked to fill it.
