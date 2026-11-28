# Ext-1 · Recursive depth, calendar speed and the price of fresh cohorts

**Contract from the first draw.** A protocol commits economic setup $C_0$ upfront, bills $C_E$ on the first **live** useful record before qualification, and bills $C_F$ before each live draw. Unbilled charges cancel at commercial expiry. The main renewal result uses prepaid preparation and a prepaid operating slot. A separate fresh-record supplier may charge a live-event fee. Cash must cover each actual bill before its receipt. All quantities below are analytical primitives or explicitly synthetic normalized witnesses.

## From two generations to an optional sequence

A firm works on one recipient improvement at a time in a single task domain. At stage $n$, the best retained procedure costs $c_n=c\kappa^n$, $0<\kappa<1$, to prepare an inquiry and has conditional successor yield $0<e_n\uparrow e_\infty\le1$ (constant yield allowed). A qualified improvement pays one external stake $Y=\theta_{cap}G>0$ immediately, exhausts this claim and opens stage $n+1$ next date. Future cohorts have distinct recipient claims of the same size. The donor population can harden while the recipient stake remains fixed. For a single depleting *recipient* population replace $Y$ by its declining realizable stake. Nothing below guarantees restoration of demand from evidence alone.

One draw per date has useful-record probability $\ell_n=f_0^{\gamma_{ev}}\eta^{\gamma_{ev}n}=\ell_0 r^n$, $0<\ell_0\le1, 0<r=\eta^{\gamma_{ev}}<1$. This is the **joint** probability of suitable novelty, transfer, permission and admission to the inquiry, conditional on the donor state. If the measured rate omits an acceptance/legal gate it only upper-bounds $\ell_n$. Conditional successor qualification $e_n$ is a subsequent test. Contract closure occurs on any useful record or, after a miss, with probability $\delta_{obs}$ (expiry). After expiry or failed qualification the firm may try the same uncompleted stage the next date. No charge or opportunity is carried to a later date except as explicitly specified. Donor hardening follows completed stages even if the firm reverts to an old procedure. It cannot sell the same improvement twice. Keeping an old procedure preserves its higher charge and weakly lower yield on the current donor population. A competent outside provider with the same retained artifact can replicate its protocol on identical rights, slots and resource terms. Ordinary operation earns the baseline, including the alternative use of the slot; waiting leaves the state fixed. The model excludes a separate, cheaper source of tagged evidence and exogenous technical progress while idle.

Compare actual passage of the improved procedure to freezing its cost/yield after the same physical qualification, hardening and payment. The latter control still has the next opportunity. The artifact changes the feasible cost/yield of *future inquiries*. A passing firm can reproduce the frozen policy or discard surplus qualifications. This establishes weak dominance of using the best available procedure at each stage. The comparison against stopping additionally values the entire reachable sequence. Skipping today's inquiry in this stationary menu delays the same decision; the firm cannot advance to the next unsolved improvement merely by waiting. This last restriction differs from the independent date-one opportunity in P35.R.

Write $\beta\in(0,1),\ a=\beta(1-\delta_{obs}),\ D=1-a+a\lambda,\ K(\lambda)=\lambda/D$, and $H_n=e_nY$. Here $\lambda=\ell_n$ until fresh cohorts enter. The one-attempt increment $M_n$ and discounted transitions to the next decision are

$$
M_n=(H_n-C_E)K(\lambda)-C_0-C_F/D,\quad
q_n=\beta e_n K(\lambda),\quad
u_n=\beta[(1-e_n)\lambda+\delta_{obs}(1-\lambda)]/D .
$$

The geometric series counts the first draw at date zero. A miss followed by survival contributes factor $a(1-\lambda)$; a qualifying arrival opens the next generation one date later. Thus $q_n=E[\beta^\tau 1_Q]$ and $u_n=E[\beta^\tau 1_{Q^c}]$ for this protocol's *actual* random closing clock. Their sum is at most $\beta$. A common deterministic date one suffices for the familiar P35.R premium; for a constant positive matched continuation difference it also holds if all qualifying paths finish at one on the common opportunity clock, failure histories match the frozen/wait continuation, and the non-procedure states are matched. In general the frozen comparison retains the full discounted, history-dependent continuation difference. The derivation here uses no substitution of mean time.

**Exact stopping test.** With repeatable affordable protocols the Bellman equation relative to ordinary operation is $W_n=\max(0,M_n+u_n W_n+q_nW_{n+1})$. Define $d_n=M_n/(1-u_n)$, $b_n=q_n/(1-u_n)\le\beta$. Then

$$
W_n=\sup_{k\ge0}\ \sum_{j=0}^{k-1} d_{n+j}\prod_{i=0}^{j-1} b_{n+i}.
\tag{E1}
$$

Move the retry term across the equality on the active branch and use zero on the stopping branch. Iterating the resulting positive-part recursion to a finite horizon gives the maximum discounted prefix, including the empty prefix. Nonnegative costs and at most one external stake per date bound the value by $Y/(1-\beta)$; the discounted value left beyond depth $k$ is at most $\beta^kY/(1-\beta)$. Truncation therefore proves (E1) even with rising costs. Strict continuation at $n$ is equivalent to some positive prefix. A wholly negative tail makes its first stage a strict stop; a negative *standalone* stage can be crossed to reach a later positive tail. An early unprofitable bridge can strand a technically viable tail. Ties admit stopping and, where the start action also ties, inquiry. In fact $b_n=\beta e_n\lambda/(1-\beta+\beta e_n\lambda)$: expiry resets the bills and changes $d_n$, but immediate affordable retry leaves the calendar discount to the next qualification unchanged. This is a solved stopping problem for the declared menu.

**Cash convention.** For cash portions $(c^{\mathrm{cash}}_0,c^{\mathrm{cash}}_E,c^{\mathrm{cash}}_F)$, deduct setup on each initiation, flow at each billed draw and event on each billed live arrival. At every subdate, the legal payer's opening balance plus actual operating collections, net finance and already collected inquiry receipts must cover cumulative cash outlays, including prior protocols. A physical invoice surviving expiry requires a debit at the first physical arrival even after expiry, before any same-date receipt. In that alternative a fee with face amount $C_E$ costs $C_E K_\beta$, where $K_\beta=\lambda/[1-\beta(1-\lambda)]$; pending bills require a reserve and can change the continuation state. The displayed solution assumes cancellation and sufficient cash, for example opening cash covering the maximum simultaneous bill and ordinary cash replenishment before each next draw covering that bill. Forgone operating value is distinct from cash paid. No outstanding or expected stake funds an outlay.

## Asymptotic race theorem

Write $A_n=c\kappa^n+Vg^n$, where $Vg^n=h v_{op,n}$ values the displaced operating slot. $V\ge0,\ g>0$; $g=1$ gives a fixed opportunity cost and $g>1$ inflation. Compare three *different* arrangements with the same nominal charge. Let $t$ be the largest exponential base among terms in $A_n$ with positive coefficients, and $L_{cost}$ the sum of coefficients on that base. The following columns give the sign of $M_n$ and the base and coefficient of its gross comparator. Put $H_\infty=e_\infty Y$.

| What must be committed | Strict standalone condition | Gross base $s$ | Leading gross coefficient $L$ |
| --- | --- | --- | --- |
| Preparation and slot prepaid once | $H_nK(\ell_n)>A_n$ | $r$ | $H_\infty\ell_0/(1-a)$ |
| Preparation and slot called only at a live event | $H_n>A_n$ | $1$ | $H_\infty$ |
| Both consumed before each live draw | $H_n\ell_n>A_n$ | $r$ | $H_\infty\ell_0$ |

**Classification.** If $t>s$, or $t=s$ and $L_{cost}>L$, the optimal sequence stalls at a finite generation, if it starts at all. If $t<s$, or $t=s$ and $L_{cost}<L$, every sufficiently late stage is strictly profitable. From a seed with positive prefixes in (E1) at every intervening stage, all finite depths are reached almost surely under continued inquiry. In the seeded no-floor case $V=0$, $\kappa\le r$, a strictly profitable initial prepaid or flow stage suffices for all later stages: its gross comparator divided by $r^n$ weakly increases while $c(\kappa/r)^n$ weakly decreases.

If $t=s$ and $L_{cost}=L$, the gross comparator divided by $s^n$ is at most $L$ at every stage while $A_n/s^n\ge L_{cost}$. Every stage is weakly dormant. A strict gap holds for prepaid work whenever $a>0$; in the flow or event institution exact equality of normalized costs and yield permits indifference. These equality claims use approach to $e_\infty$ from below. A fluctuating yield converging from either side needs its actual lower-order terms. With rising, bounded yield the lift changes the coefficient, never the exponential base. A probability cannot compound upward without bound.

*Proof.* Divide the respective gross comparator by its displayed base to power $n$. The prepaid ratio is $H_n\ell_0/(1-a+a\ell_0r^n)$; the flow ratio is $H_n\ell_0$, and the event ratio is $H_n$. Each converges upward to $L$. Since $A_n/t^n\to L_{cost}>0$, the base comparison and coefficient ties give the signs. Use (E1) on the entire tail to exclude rescue from further generations. Positive $e_n\lambda_n$ gives eventual qualification at every active stage under independent consecutive draws and permitted retry. A countable intersection then gives attainment of every finite depth.

**Economic depth versus calendar speed.** Once active, stage $n$ takes a geometric number of draw dates with mean $1/(e_n\lambda_n)$, counting the successful draw. Define sustained takeoff as economically active recursion with a positive limiting generation rate per unit of expected elapsed time, $\liminf_{N\to\infty} N/\sum_{n<N}1/(e_n\lambda_n)>0$. Unlimited depth with rate zero is asymptotic slowdown. With fixed donors and $0<r<1$, every infinite active sequence slows by this measure, even if $\kappa<r$. A fixed or rising prepaid slot cost instead forces finite stall for *any* $\kappa>0$; it suffices that $V>0$ and $g\ge1$. Starvation alone can force strict finite stall when $V=0$ and $r<\kappa$, even for arbitrarily small $\kappa$ if $r$ is smaller still. For a fixed positive $r$, taking $\kappa$ below $r$ reverses that last comparison. Without starvation (constant positive admitted hazard), a seeded positive-margin tail with positive limiting yield has sustained speed. At most one generation can complete per draw. This one-slot clock rules out finite-time explosion.

The clock distinction also changes the *law of improvement*. Write $T_N$ for the date after the first $N$ completed stages when each is strictly active, and use independent draws across dates. For the fixed donor population, summing geometric means gives
$$
E[T_N]\sim \frac{r^{1-N}}{(1-r)e_\infty\ell_0},\qquad
\lim_{N\to\infty}\frac{\log(c/c_N)}{\log E[T_N]}
=\frac{\log(1/\kappa)}{\log(1/r)}.
$$
To see the equivalent, write the sum in reverse order, divide by $r^{1-N}$, and apply dominated convergence with summand bounded by $r^j/(e_0\ell_0)$. The same log slope holds on realized paths. For any $0<\varepsilon<\log(1/r)$ the probability that the geometric stage duration lies below $r^{-n}\exp(-\varepsilon n)$ is at most $\ell_0 e_\infty\exp(-\varepsilon n)$ by the union bound. The probability it exceeds $r^{-n}\exp(\varepsilon n)$ is summable by the geometric tail and $e_n\ge e_0>0$. Borel–Cantelli bounds the log growth of both each duration and their sum between $\log(1/r)\pm\varepsilon$, after division by the stage index. Thus exponential cost reduction per generation becomes a *power law in elapsed time* on a viable, hardening cohort. Under the renewal corollary the stage durations have uniformly bounded variance, and their means converge to $1/(e s_f)$. The independent-variable strong law ($\sum_n \operatorname{Var}(T_{n+1}-T_n)/(n+1)^2<\infty$) gives $T_N/N\to1/(e s_f)$ almost surely. Now $\log(c/c_N)/T_N\to e s_f\log(1/\kappa)$: the same technology compounds exponentially in calendar time. Both statements measure procedure cost along qualified stages, conditional on financially feasible continued inquiry.

**What changes with timing.** Calling the whole slot at a live event removes starvation from its *sign* even though the waiting time diverges. A slot that must be reserved upfront stays in $C_0$ when a supplier defers its technical fee. The mixed sign is exactly $\lambda(H_n-C_E)>C_0(1-a+a\lambda)+C_F$. An uncovered prepaid floor still kills the tail. Pricing the supplier's event fee at $A_n/K(\lambda)$ to deliver the same present cost as a prepaid commitment leaves the original cutoff intact.

## Fresh-cohort fuel corollary

Fix $H=eY$, $V>0$, prepaid $C_0=V+c\kappa^n$ and $\kappa\le r$. An unhardened **donor** cohort in the same task domain is accessible after a failed aged-source draw with probability $x$ per available draw. Its conditional probability of a permitted, admitted record is $p_f>0$. The two routes share one validation slot and at most one receipt. With $s_f=xp_f$,
$$
\lambda_n=\ell_n+(1-\ell_n)s_f.
$$
A supplier gets fee $P\ge0$ only when its fresh record is admitted live, even if subsequent successor qualification fails. Pay this fee before qualification; unused rights cancel on expiry. Flat access costs can be included in the prepaid slot when actually committed. Then
$$
M_n=\frac{(H-P)\lambda_n+P\ell_n}{1-a+a\lambda_n}-V-c\kappa^n.
$$

**Exact minimum.** Suppose the initial donor state satisfies $(H-P)K(\ell_0)>V+c$. The minimum fresh-cohort arrival probability allowing strict continuation at *every* generation is
$$
x_{\min}=\frac{V(1-a)}{p_f(H-P-aV)} .
\tag{E2}
$$
If the right side exceeds one, no feasible rate suffices. If it is feasible, equality already sustains strictly positive finite-stage margins and calendar speed $e p_fx_{\min}$, although the margin tends to zero. Strictly above it both the limiting margin and speed are positive. In particular $x=0$ cannot support unlimited prepaid recursion under this floor, however fast the procedure improves.

*Proof.* The limiting standalone margin is $(H-P)K(s_f)-V$; its unique zero gives (E2). Below the zero the entire tail is strictly negative, so (E1) rules out a forward-looking escape. At the zero write $s_*=p_fx_{\min}$. By concavity of $K$,
$$
(H-P)[K(s_*+(1-s_*)\ell_0r^n)-K(s_*)]
\ge r^n[(H-P)K(s_*+(1-s_*)\ell_0)-V]>c r^n .
$$
The last inequality uses the initial condition and monotonicity of $K$. The extra term $P\ell_n/D$ is nonnegative; hence every margin is positive. For any $s_f\ge s_*$, use the lower bound $(H-P)K(\lambda_n)-V-c\kappa^n$, which increases with $s_f$. The average expected stage length converges to $1/(e s_f)$. This proves both feasibility and minimality.

The independent variable is the actual accessible cohort supply per residual draw. An annual sales count without draw frequency, use rights and admission cannot identify it. Scope migration can sustain recursion **before** it increases the recipient's stake. It is necessary only in the priced opportunity set above. A fresh reference supplier with the same admitted hazard and event price is an exact substitute, as is a newly accessible donor at an existing customer. Delayed enrollment, payments on rejected records, rising acquisition costs or an origin capacity that shrinks with age require repricing (E2). When $Vg^n$ diverges and stakes are bounded, even certain immediate evidence cannot rescue that prepaid sequence.

## Exact synthetic normalized witness and priority

Use $\beta=2/3,\delta_{obs}=1/4,a=1/2,Y=4,e=1,\ell_0=1,r=1/2,\kappa=1/4,c=V=1,g=1$. The technical cash fee shrinks fourfold each generation; the slot is an upfront noncash opportunity cost. Ordinary cash supplies one unit before each next draw and opening cash is one, so all allowed retry histories remain funded. Fixed-donor prepaid margins at $n=0,1,2,3$ are $2,17/12,43/80,-73/576$; thereafter gross is at most $8/9<1$. The strict optimal stop is exactly stage three. The same nominal event-only contract has positive margins at all stages and zero limiting calendar speed. Under the prepaid contract with $p_f=1/2,P=0$, (E2) gives $x_{\min}=2/7$. At $x=1/3$, the limiting margin is $1/7$ and speed $1/6$. A supplier fee $P=1$ raises the minimum to $2/5$. For this separate contract the opening and per-draw cash cover are two units, covering setup plus fee before collection. The checker also verifies equality and the alternative timing regimes. [Exact witness](verify_ext1.py)

A second synthetic normalized test uses the same $\beta,\delta_{obs},Y,e,\ell_0,r,\kappa$ and sets $V=0,c=5$, with opening cash and per-draw cover of five. The first attempt loses one. At stage one the attempt margin is $17/12$ and discounted retry weight $1/9$. Committing only through the second qualification gives first-stage value at least $-1+(2/3)(17/12)/(1-1/9)=1/16$. Freezing the procedure's initial price leaves the same donor clocks and recipient stakes, but every attempt then costs five for a gross receipt bounded by four. This example isolates the causal procedure premium and shows why a first negative margin need not be a finite-generation stop.

Farboodi, Koh and Xia make task output generate persistent, heterogeneous data with cross-task spillovers. Their long-run automation can itself slow. Their baseline accumulation law has no dated choice to pay for a successor inquiry whose procedure reduces its next cost. The distinguishing prediction here is the different finite-depth outcome under prepaid versus live-event commitment with the same donor history, plus an explicit price-adjusted fresh-cohort threshold. [Data-Driven Automation, §2 and Prop. 5](https://www.nber.org/papers/w35320) · [Repository reconstruction](../../theory/data_driven_automation.md)

Luo et al. already distinguish improving an improver from using it to improve its successor, propose a frozen-knowledge control, and discuss affordability, paying back an improvement before conditions change, and the loss of informative practice. The candidate addition is a *priced optimal stopping boundary* even when each technically successful improvement compounds. More broadly, Althoff et al. already study acceleration through products of feedback elasticities. This note establishes no priority for the economics of RSI or a general macroeconomic takeoff law. [Luo et al., §§4.2 and 4.4](https://arxiv.org/html/2610.29677v1) · [Althoff et al., working paper](https://digitaleconomy.stanford.edu/publication/the-economics-of-recursive-self-improvement/)

No operational case is fitted here. The joint admitted hazard, conditional qualification yield, cash/slot split, fee trigger and fresh-cohort access rate remain unidentified. The inequalities are conditional on the stated opportunity set, distinct recipient stakes and an affordable repeat policy. P1 retains funding incidence and P2 retains deployment design; neither supplies these parameters.
