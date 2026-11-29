# P2.J2 · Private migration costs and the last legacy customer

**Named proof appendix to [The Autonomous and Full-Stack Firm](The_Production_of_Capability.md). Candidate extension; pending independent scoped Gate B+C.** Input: `8b951d979a64deffdf945b28a1d6cad57c2c1059`. The signed P2.3 result and [A.5](PROOFS.md#a5-migration) remain unchanged. This appendix replaces the transfer ceiling in a separate information economy; it does not extend that ceiling's signed domain by assertion. All numerical examples are exact synthetic witnesses, with no empirical calibration.

## J2.1 · The remaining veto and the bargaining institution

All but one legacy customer have already migrated. Their moves are sunk. The final customer retains an enforceable right to service on its existing configuration through the next release deadline. Its migration removes one shared qualification obligation; partial retirement has not removed that obligation. The deadline is an actual loss of the focal release opportunity, rather than a date used to certify research progress.

A sponsor represents **all beneficiaries** of retiring that obligation. Let $B^J\ge0$ be its known captured release gain, in money at the agreement date. It is the increment over the best retained-release plan, after pricing adapters, separate versions, outside testing, competent human or fixed-machine service, and waiting when the opportunity survives. Customer-specific migration benefits are excluded from $B^J$ and netted against the customer's switching cost. Thus $B^J-c$ is the joint surplus from migration. The notation translates to the shared canon's retirement gain $B^{ret}$; it is not payer cash $B_{a,t}$, a learning continuation difference, or a physical productivity measure.

The last customer's net transition cost is privately known to that customer:

$$c\in\{c_L,c_H\},\qquad 0<c_L<c_H,\qquad \Pr(c=c_L)=q\in(0,1).$$

The sponsor knows the distribution and cannot verify the realized cost. Switching itself and the resulting retirement of the shared obligation are contractible. Both parties are risk neutral and have quasilinear payoffs. Their best disagreement payoffs are normalized to zero. Neither side faces a cash or borrowing limit, and any signed contingent transfer is legally permissible and collectible on the required date. There is no transfer cap, excluded financier, unfunded sponsor, or uncaptured third-party release benefit.

The sponsor makes one binding menu offer before the customer's response, at the last decision point permitting this release. The customer can reject and retain the legacy service. A rejection leaves no time for a second offer before this particular opportunity expires. Equivalently, an institution capable of committing to the menu can support the same game. This is a **sponsor-offer screening institution with a deadline**, not every bilateral bargaining protocol. A later paragraph checks exactly why unrestricted renegotiation would change the result.

We use weak incentive compatibility and individual rationality, with truthful reporting and acceptance when indifferent. Strict participation at the economically important exclusion outcome can be obtained with an arbitrarily small additional payment; the open-region result below is robust to that perturbation.

## J2.2 · General incentive-compatible menus

A direct menu assigns, after report $i\in\{L,H\}$, migration probability $x_i\in[0,1]$ and expected transfer $t_i$ from sponsor to customer. Randomization is over the migration/release decision. Transfers can initially be arbitrary signed amounts, including payments on no-release histories. Allowing those possibilities makes the optimality statement broader than a comparison of two posted prices. Risk neutrality permits using the expected transfers.

The four constraints are

$$\begin{aligned}
\mathrm{IR}_L:&\quad t_L-c_Lx_L\ge0,\\
\mathrm{IR}_H:&\quad t_H-c_Hx_H\ge0,\\
\mathrm{IC}_L:&\quad t_L-c_Lx_L\ge t_H-c_Lx_H,\\
\mathrm{IC}_H:&\quad t_H-c_Hx_H\ge t_L-c_Hx_L.
\end{aligned}$$

Adding the two IC inequalities gives $(c_H-c_L)(x_L-x_H)\ge0$, hence $x_L\ge x_H$. Conversely, for any allocation satisfying $1\ge x_L\ge x_H\ge0$, the componentwise smallest feasible transfers are

$$t_H=c_Hx_H,\qquad t_L=c_Lx_L+(c_H-c_L)x_H.\tag{J2.1}$$

**Proof.** High-type IR requires $t_H\ge c_Hx_H$. Low-type IC then requires $t_L\ge t_H+c_L(x_L-x_H)\ge c_Lx_L+(c_H-c_L)x_H$. The displayed transfers attain both bounds. Write $\Delta c=c_H-c_L>0$. Low utility is $\Delta c\,x_H\ge0$, high utility is zero, low IC binds, and the high type's gain from imitating low is $-\Delta c(x_L-x_H)\le0$. Thus all four constraints hold. Any additional transfer reduces sponsor profit without changing the allocation. The bound includes subsidies on no-release histories, negative transfers and any alternative transfer accounting with the same expectations. It does not assume a legal inability to pay. $\square$

These expected transfers have an implementation requiring no payment when release fails: if $x_L>0$, pay $c_L+\Delta c\,x_H/x_L$ on a realized low-report migration; pay $c_H$ on a realized high-report migration. Both truthful types have nonnegative payoff in each outcome. If $x_L=0$, monotonicity gives $x_H=0$ and both transfers are zero.

The low type receives the information rent $\Delta c\,x_H$. Raising high-type service necessarily raises low-type rent under this mechanism class. By the direct-mechanism argument, any equilibrium outcome of another menu the sponsor can commit to, with the same information, optional participation and quasilinear payoffs, induces these IC/IR inequalities. The optimality calculation therefore covers those menus; it does not establish optimality across different bargaining powers or commitment technologies.

## J2.3 · Optimal release and the endogenous exclusion region

Substituting (J2.1), sponsor expected profit is

$$\begin{aligned}
\Pi(x_L,x_H)
&=q(B^Jx_L-t_L)+(1-q)(B^Jx_H-t_H)\\
&=q(B^J-c_L)x_L+
\underbrace{\big[(1-q)(B^J-c_H)-q\Delta c\big]}_{C_H}\,x_H.
\end{aligned}\tag{J2.2}$$

Define the high-type cutoff

$$\overline B^J=c_H+\frac{q}{1-q}(c_H-c_L)>c_H.\tag{J2.3}$$

**Proposition P2.J2.** In the institution above, sponsor-optimal allocations over all IC/IR menus, including randomized menus, are:

| Parameter region | Optimal $(x_L,x_H)$ | Transfers under (J2.1) | Release outcome |
|---|---|---|---|
| $B^J<c_L$ | $(0,0)$ | $(0,0)$ | No type migrates. |
| $B^J=c_L$ | $(x,0)$, $0\le x\le1$ | $(c_Lx,0)$ | Low-type migration has zero joint and sponsor gain. |
| $c_L<B^J<\overline B^J$ | $(1,0)$ | $(c_L,0)$ | Low type migrates; high type retains the obligation. |
| $B^J=\overline B^J$ | $(1,x)$, $0\le x\le1$ | $(c_L+\Delta c\,x,c_Hx)$ | Sponsor is indifferent over the high-type release probability. |
| $B^J>\overline B^J$ | $(1,1)$ | $(c_H,c_H)$ | Both types migrate. |

Here uniqueness refers to the allocation away from the displayed boundaries, not to an arbitrary representation of a menu.

**Proof.** If $B^J<c_L$, both coefficients in (J2.2) are strictly negative, so $(0,0)$ is optimal. At $B^J=c_L$, the low coefficient vanishes and $C_H=-\Delta c<0$. If $B^J>c_L$, the low coefficient is positive: setting $x_L=1$ increases profit and relaxes the constraint $x_H\le x_L$. The sign of $C_H=(1-q)(B^J-\overline B^J)$ then chooses $x_H=0$ below the cutoff and $x_H=1$ above it, with every lottery optimal at equality. Linearity proves that additional lotteries cannot strictly improve the decision. $\square$

The region of **inefficient exclusion** is the explicit open set

$$\boxed{0<c_L<c_H<B^J<c_H+\frac{q}{1-q}(c_H-c_L),\quad 0<q<1.}\tag{J2.4}$$

Both types have strictly positive migration surplus there. Nevertheless, the sponsor excludes the high type, leaving the shared obligation in place with probability $1-q$. Expected joint surplus is $q(B^J-c_L)$ rather than $q(B^J-c_L)+(1-q)(B^J-c_H)$. The loss is exactly

$$L^{release}=(1-q)(B^J-c_H)>0.\tag{J2.5}$$

At fixed $B^J>c_H$, the same exclusion condition is

$$q>\frac{B^J-c_H}{B^J-c_L}.\tag{J2.6}$$

The sponsor forgoes the high customer's positive release surplus to avoid paying the additional rent $\Delta c$ to every low customer realization. Moving from low-only migration to full migration changes expected profit by $(1-q)(B^J-c_H)-q\Delta c$. This is the endogenous obstruction. It does not come from a transfer prohibition or a shortage of funds.

For $c_L<B^J<c_H$, high-type exclusion is efficient: its migration would destroy surplus. At $B^J=c_H$ high migration is socially a tie and the sponsor still excludes it. At $B^J=\overline B^J$ both types have strictly positive migration surplus, but efficient pooling is merely one sponsor optimum; clearance at that boundary requires a stated selection. Above the cutoff full migration is the unique optimal allocation. If costs become equal, the information-rent term vanishes. At $q=0$ or $q=1$, the realized type is known and its own complete-information trade test applies; (J2.3) is not evaluated at a zero denominator.

## J2.4 · Feasible buyouts, strict participation and exact witnesses

**Efficient buyout remains feasible.** On (J2.4), the pooling offer $t=c_H$ makes both types willing to migrate and gives the sponsor $B^J-c_H>0$. Paying $c_H+\varepsilon$ with $0<\varepsilon<B^J-c_H$ makes both the high customer and sponsor strictly better off. Information therefore does not make an efficient agreement impossible. It makes the efficient agreement less profitable **ex ante for the sponsor**, given its information and offer power. “Release hold-up” here means sponsor-optimal exclusion before a binding release deadline, not the nonexistence of a feasible Coasian buyout.

With complete information, the sponsor offers the realized $c_i$ and both types migrate whenever $B^J>c_H$. For strict participation it can offer $c_i+\varepsilon<B^J$. That comparator uses the same money, rights, deadline and migration technology; only verifiability of the switching cost changes.

**Strict low-type participation is robust.** Let the profit advantage of screening over the cheapest efficient pool be

$$D^J=q(B^J-c_L)-(B^J-c_H)=q\Delta c-(1-q)(B^J-c_H)>0.$$

A posted buyout $c_L+\varepsilon$, where $0<\varepsilon<\min\{\Delta c,D^J/q\}$, is strictly accepted by low and strictly rejected by high. Its profit $q(B^J-c_L-\varepsilon)$ still exceeds the profit of every efficient IC/IR mechanism, because full migration requires expected transfers of at least $c_H$ to either type. If one insists on strict participation and continuous payments throughout, the weak optimum is a supremum; this strict-offer comparison preserves inefficient exclusion on the same open region.

The following inputs are synthetic monetary units. They change only $q$ or $B^J$, holding $c_L=1,c_H=2$ fixed.

| Case | $(q,B^J)$ | $\overline B^J$ | Low-only profit $q(B^J-c_L)$ | Pooling profit $B^J-c_H$ | Optimal release |
|---|---|---:|---:|---:|---|
| Interior hold-up | $(3/4,3)$ | $5$ | $3/2$ | $1$ | Low only; high loss occurs with probability $1/4$. |
| Changed prior, same real surplus | $(1/4,3)$ | $7/3$ | $1/2$ | $1$ | Both types. |
| Boundary | $(3/4,5)$ | $5$ | $3$ | $3$ | Any high-type lottery; efficient pooling is available. |
| Higher release gain | $(3/4,6)$ | $5$ | $15/4$ | $4$ | Both types. |

For the first row the expected welfare loss is $1/4$. A strict screening offer of $5/4$ yields $21/16>1$, with low utility $1/4$ and a high-type loss of $3/4$ from accepting. A feasible strict pooled offer of $9/4$ yields sponsor profit $3/4>0$ and utilities $5/4,1/4$. Complete-information offers of $1$ and $2$ yield sponsor expected profit $7/4$; adding any sufficiently small common positive amount gives strict participation. No payment ceiling is involved in any comparison.

At the boundary row, choose $x_L=1,x_H=1/2$. Transfers are $(3/2,1)$, low utility is $1/2$, high utility is zero, and sponsor profit is 3, exactly the same as either endpoint. This verifies the randomized boundary rather than declaring a particular high-type action compulsory.

## J2.5 · Renegotiation, prior art and empirical limits

**The commitment boundary is economically material.** After rejection of a strict low-only offer, the sponsor learns that the customer is high. If another offer can still clear the same release and $B^J>c_H$, a payment strictly between $c_H$ and $B^J$ benefits both sides. Low types anticipate that opportunity and can refuse the first offer. The one-offer proof cannot be carried into this renegotiation game. A renegotiable support sunset, a different allocation of offer power, verified migration costs, or an ex ante agreement that removes the later veto can change the outcome. No claim of persistent hold-up is made without evidence for the stated information and commitment institution.

The IC/IR rent argument is an application of established screening and optimal contracting methods: [Myerson (1981), *Optimal Auction Design*](https://doi.org/10.1287/moor.6.1.58), and [Baron and Myerson (1982), *Regulating a Monopolist with Unknown Costs*](https://doi.org/10.2307/1912769). The paper-specific candidate is the operational link from the final configuration veto to a release opportunity measured **after** pricing competent legacy alternatives. Neither the virtual-cost cutoff nor one-sided screening is claimed as a new general theorem.

[Myerson and Satterthwaite (1983), *Efficient Mechanisms for Bilateral Trading*](https://doi.org/10.1016/0022-0531(83)90048-0), study a different private-information environment with private valuations on both sides. P2.J2 has a publicly known sponsor value and an explicit feasible efficient pooling contract. It is not an application of their general bilateral-trade impossibility. Relative to the complete-information [Coase (1960)](https://doi.org/10.1086/466560) benchmark, the maintained impediment is private cost combined with sponsor offer power and deadline commitment. Relative to Paper 1, no financing, pledgeability, hidden-action or payer-incidence restriction drives this result.

The [Intuitive Surgical packet](../../research/evidence/installed_base_intuitive_surgical.json) supports observing product generations, compatibility and upgrade arrangements. It does not identify $c_L,c_H,q,B^J$, cost observability, actual legacy consent rights, a shared check eliminated by the last migration, or a binding final-offer protocol. Those quantities remain unidentified; the packet's explicit nulls are unchanged. A discriminating observation would connect customer migration offers and responses to a specific release queue, show that one remaining configuration retains the check, price available alternatives, and establish what additional offer or cost verification was feasible before expiry. Product transition or a trade-in program alone does not establish information-rent exclusion.

**Verification scope.** The compact [journal verifier](verify_p2_journal.py) checks rational IC/IR inequalities, the cutoff coefficients, exclusion versus pooling, strict-participation witnesses and the boundary lottery. The continuum of parameter cases rests on the proof in J2.2–J2.3, not a parameter sweep. This appendix is author work prepared for independent scoped audit; neither exact arithmetic nor repository publication closes Gate B or Gate C.
