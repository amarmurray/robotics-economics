# Paper I | Scope of the two financing comparisons

This note supports the [reader passage](../revisions/I_financing.md). The question is whether a change that is best for inducing effort on every deployment also does the most to make **any** lender-funded deployment feasible. A revealed lottery already belongs to the source model. The comparison of two savings across its full set of contracts is a proposed extension. No change to the frozen result, independent review, or formal verification is implied.

## Where the claim comes from

The source is main at `58546d7d559cfebac5a2991aa2bc62442f2add37`. Use the [canonical statement, lines 278–345](https://github.com/amarmurray/robotics-economics/blob/58546d7d559cfebac5a2991aa2bc62442f2add37/papers/learning_and_capital/README.md#L278-L345), [proof A8](https://github.com/amarmurray/robotics-economics/blob/58546d7d559cfebac5a2991aa2bc62442f2add37/papers/learning_and_capital/PROOFS.md#L217-L304), and [the existing presentation, lines 221–269](https://github.com/amarmurray/robotics-economics/blob/58546d7d559cfebac5a2991aa2bc62442f2add37/publications/p1_learning_and_capital/learning_and_capital_working_paper.tex#L221-L269). The current [positioning register](https://github.com/amarmurray/robotics-economics/blob/58546d7d559cfebac5a2991aa2bc62442f2add37/research/portfolio/CANON.md#L263-L283) treats ordinary pledgeability as established work. The dated evidence and [field protocol](https://github.com/amarmurray/robotics-economics/blob/58546d7d559cfebac5a2991aa2bc62442f2add37/papers/learning_and_capital/README.md#L432-L461) supply no matched estimates for this comparison.

I recorded the distinction, the common negative-slope formula, and the example below independently before comparing findings with the verification researcher. That researcher had identified the issue earlier and used a different numerical witness. Agreement on a reading provides no independent gate decision. The proposed extension belongs with Paper I if its owner adopts it.

## Economic statement before algebra

A risk-neutral operator owns cash $W$ and a separate certain invoice $C$ payable even without the project. Setup costs $I>W$ in cash and occurs for sure once the parties agree. Competitive risk-neutral lenders can advance money at zero interest. They can enforce assignment of the invoice and the binary pass receipt $RZ$ once each. The operator’s private burden $\delta=\delta_J=c-v$ is in money-equivalent units. All cash bills are already in $I$. The project pays $R>0$ only on a pass. Pass probabilities are $0\le p_0<p_1\le1$, the high-effort probability being $p_1$. The operator has nonnegative final financial wealth. Its outside alternative is $W+C$.

The order is acceptance of committed terms, irreversible setup, revelation of any draw, private effort, and settlement. Any pass bonus settles after its underlying receipt. Both parties evaluate participation before the draw. There is no subsequent exit, extra signal, supplementary guarantee, or renewal. A lottery over efforts under a single contract uses a single reward difference. A lottery over contracts can vary the reward difference before effort. Randomizing whether to build would change the economy.

Fix the probabilities, proceeds, cash, and ordinary collateral. In one arm lower $I$ by $s$, and in the other lower $\delta$ by $s$. Require $0<s<\delta$, $W<I-s$, and $(p_1-p_0)R>\delta$. Each arm has positive high-effort private NPV and negative low-effort private NPV. Equating social value to receipts also requires no relevant externalities and equality of social output value and collectible proceeds.

## Recover the source cutoffs

For this calculation alone, use $h=p_1-p_0$, $\alpha=p_0/h$, $K=W+C$, $t=I-p_0R=-N_0$, $k=hR-\delta=N-N_0$, and $\omega=\alpha\delta$. The letter $h$ denotes the probability gap throughout this note. The displayed single-arm equations first take $0<t<k$. In the comparison substitute each arm’s parameters before checking this restriction. The common starting project need not have positive NPV.

If the operator’s final financial wealth is $u_0$ on failure and $u_1$ on success, then high effort requires $h(u_1-u_0)\ge\delta$. With $u_0\ge0$, expected retained wealth under high effort is at least $p_1\delta/h$. The maximum project repayment is

$$
P_H=p_1(R-\delta/h)=p_0R+k-\omega.
$$

An excess advance adds the same amount to the available assets and to the lender’s required repayment. It cancels. The all-high financing margin is $K-t+k-\omega$. Strict positivity permits a break-even loan with strict effort by leaving the borrower the residual needed for repayment. Equality requires high effort at indifference. Negative margin rules out financing high effort on every draw. Mixing effort at a fixed contract requires exactly the minimum reward difference, so its expected repayment cannot exceed $P_H$.

A revealed lottery can pay zero for a pass in a low-effort draw. A fraction $\theta$ of draws with high effort gives total incremental surplus $-t+\theta k$. Financier participation and borrower participation therefore require $\theta\ge t/k$. The maximum project repayment is $p_0R+\theta(k-\omega)$. When $k\ge\omega$, the upper endpoint $\theta=1$ maximizes it. When $k<\omega$, the participation floor maximizes it. At the maximum, the relevant reward draws attain the weak bound using a pass reward $\delta/h$ for high effort and zero for low effort. The source proof constructs the competitive optimum, including when a smaller amount needs to be raised.

The **algebraic cutoff** on $K$ for funding some contract is consequently

$$
B(t,k,\omega)=
\begin{cases}
t-k+\omega & k\ge\omega,\\
t\omega/k & k<\omega .
\end{cases}
$$

Weak financing requires $K\ge B$. A negative algebraic cutoff makes every nonnegative $K$ sufficient, subject to the bill and asset restrictions. The minimum nonnegative resource level is then zero. The cutoff for all-high effort is $H=t-k+\omega$. In the second case $B<H$. At $K=B$ a positive mass of high-effort draws is necessary because $t>0$. The repayment bound binds, so effort on those draws cannot be strict. Borrower participation binds there when $k<\omega$.

For $k<\omega$ and $B<K\le H$, choose a share strictly between $t/k$ and $\theta^*=(K-t)/(\omega-k)$, sufficiently close to the latter. A pass bonus of

$$
\delta/h+\frac{K-t+\theta(k-\omega)}{\theta p_1}
$$

on high draws then raises the reward strictly, stays below $R$ by continuity, and uses the repayment slack to make the lender break even. Low draws pay zero to the operator and induce low effort strictly. Borrower surplus is positive by the lower bound on $\theta$. These allocations can approach the best weak surplus. The strict allocation need not attain it. At $K=H$ this reasoning allows a strict lottery while all-high effort is weak. For $K>H$ the ordinary strict all-high construction works.

## Which saving dominates?

The setup and effort arms move $(t,k,\omega)$ to $(t-s,k,\omega)$ and $(t,k+s,\omega-\alpha s)$, respectively. Both have high-effort NPV $k+s-t$. The common restrictions reduce to $0<s<t<k+s$, in addition to the primitive restrictions above. The difference $H_{\rm setup}-H_{\rm effort}=\alpha s$ recovers the source’s incidence result. The all-high margin always moves further under the effort saving when $p_0>0$.

To compare the full financing cutoffs, set $[x]_+=\max(x,0)$. Subtract the reduction in required resources made possible by varying the reward,

$$
B=H-\frac{k-t}{k}[\omega-k]_+ .
$$

Applying the transformations separately gives

$$
B_{\rm setup}-B_{\rm effort}
=\alpha s-(k+s-t)\left(
\frac{[\omega-k]_+}{k}
-\frac{[\omega-k-(1+\alpha)s]_+}{k+s}
\right).
$$

| Which arm can lower its cutoff using a lottery? | $B_{\rm setup}-B_{\rm effort}$ |
| --- | --- |
| Neither, if $\omega\le k$ | $\alpha s$ |
| Only setup, if $k<\omega\le k+(1+\alpha)s$ | $\alpha s-(k+s-t)(\omega-k)/k$ |
| Both, if $\omega>k+(1+\alpha)s$ | $\alpha s[hRt-\delta(k+s)]/[k(k+s)]$ |

For the last row, expand the previous display and use $\omega=\alpha\delta$ and $k+\delta=hR$. A negative difference means less collateral is required for the setup arm. A decision changes only if actual resources lie between the cutoffs, with the appropriate treatment of equality. This comparison concerns feasibility. It does not rank expected surplus at arbitrary wealth levels.

Two limiting checks are useful. If $p_0=0$, then $\omega=\alpha=0$, the advantages vanish, and positive high-effort NPV makes the all-high margin strictly positive. If $h$ falls while $R$ and $\delta$ stay fixed, $hR>\delta$ eventually fails. One cannot take the incidence coefficient to an infinite financing gain by extrapolating beyond this domain. A new monitor, a directly enforceable procedure, or an earlier bonus payment changes the feasible contracts and requires a new calculation.

## A strict allocation and a failed loan

The [reader’s figure](../figures/finance.svg) uses $p_1=3/4$, $p_0=1/4$, $R=4$, $I=5/4$, $\delta=3/2$, $s=1/10$, $W=1/4$, and $C=0$. The example is an analytical check on an overbroad paraphrase. It uses normalized model money, with no data, estimates, or parameter search.

| Quantity | Setup saving | Effort saving |
| --- | ---: | ---: |
| High-effort NPV | $7/20$ | $7/20$ |
| Low-effort NPV | $-3/20$ | $-1/4$ |
| Minimum share required for participation | $3/10$ | $5/12$ |
| Required advance | $9/10$ | $1$ |
| All-high project repayment ceiling | $3/4$ | $9/10$ |
| All-high margin | $-3/20$ | $-1/10$ |
| Full project repayment ceiling | $37/40$ | $23/24$ |
| Full financing margin | $1/40$ | $-1/24$ |
| Full financing cutoff $B$ | $9/40$ | $7/24$ |
| All-high cutoff $H$ | $2/5$ | $7/20$ |

The setup arm can induce high effort with probability $1/3$, below the weak optimum $2/5$. The paid pass bonus is $46/15$. The high-draw incentive slack is $(1/2)(46/15)-3/2=1/30$. No bonus is paid in low draws. Expected lender collections are $(1/3)(3/4)(4-46/15)+(2/3)(1/4)4=9/10$. Expected operator gain is $(1/3)[(3/4)(46/15)-3/2]-1/4=1/60$. Both action choices are strict, the lender breaks even across draws, and the operator strictly prefers participation ex ante. The effort arm misses the full cutoff by $1/24$.

Run `python3 checks/finance_figure.py --check` from the pilot directory to reproduce these fractions and compare the stored figure. The standard-library check computes the ceilings from the two repayments independently of the algebraic shortcut. It verifies this illustration only. The original proof and witness remain at the source links above.

## Editorial dependencies and evidence

| Premise changed | Text and figure that need a new derivation |
| --- | --- |
| The parties learn the draw before accepting it or permit exit afterward | The participation floor, striped regions, strict allocation, and opening comparison |
| A second performance signal becomes enforceable | The minimum reward, both funding cutoffs, and the claim that the easier test releases more borrowing capacity |
| Setup or reward settlement moves to another date | The date-zero advance, branch solvency, and horizontal axis |
| A rival sees the test before pricing | The assumed proceeds $R$ if procurement determines them. Link the qualification, bid, delivery, assignment, and collection laws before changing this example |

The private burden, counterfactual pass probabilities, draw terms, lender priority, and matched settlement amounts remain unknown. A useful next observation is a signed agreement paired with actual installation-level advances, complete offer and test logs, and collections. Establish whether terms were randomized and irrevocable before estimating any probability. A directly purchased test or a right to refuse a bad draw would weaken the proposed field interpretation. A new result would still require independent economic, external, and empirical assessment.
