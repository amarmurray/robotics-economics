# Which saving lets an operator start?

A customer will accept a batch packed by hand. The operator can also set up a robotic cell and test whether it is ready for the next batch. Setup requires cash today. The test takes effort that a lender cannot observe. A pass creates a separate claim that the lender can collect later. Even if the operator skips the extra work, the cell can pass by chance.

A supplier offers two ways to help. It can lower the setup bill or make the test easier to perform. Each change raises the net return from completing the test by the same amount. Which change will persuade a lender to advance the money?

The answer depends on what the operator must promise. **If the lender must induce full effort every time, making the test easier does more for financing whenever a pass is possible without effort.** If the lender can vary the reward after setup, the setup saving can be the only one that lets the operator start. The distinction matters whenever a financed installation and a consistently executed test are different outcomes.

## Why a cheaper test can release more cash

Write $p_1$ for the probability of passing after extra effort, $p_0$ for the probability without it, and $\Delta p=p_1-p_0>0$. The operator incurs a private burden $\delta>0$ when it makes the effort. The lender can verify a pass and collect its proceeds $R$ once they arrive. It has no further signal about effort. Both parties are risk neutral, interest is zero, and the operator cannot end up with negative financial wealth. Assume $\Delta p R>\delta$, so retaining the entire pass receipt makes effort worthwhile.

A reward paid on every pass induces effort when its size times $\Delta p$ covers $\delta$. The smallest such reward is $\delta/\Delta p$. At that reward the operator is indifferent. To make effort strictly preferable, the lender must leave a little more.

This explains why the financing effects differ. Reducing the bill by $s$ lowers the required loan by $s$. Reducing the burden by $s$ lowers the minimum reward by $s/\Delta p$ **on every pass**, including passes the operator might have obtained without trying. The extra room for repayment under high effort is therefore

$$
p_1\frac{s}{\Delta p}-s=\frac{p_0s}{\Delta p}.
$$

Here $0<s<\delta$, the setup bill still exceeds cash in both cases, and effort yields positive net value in both cases. Both loans have been repriced. The advantage disappears when every pass requires effort. The amount is a change in financing capacity. It need not change the decision for an operator that can already borrow enough.

## When the operator can start without promising the same effort every time

Suppose an installation without effort would lose money, while one with effort would pay for itself. The operator accepts a random contract before setup. The lender finances the entire setup in every case. Once the bill has been paid and the assets committed, the operator learns whether this run pays a pass reward. It then chooses its effort. Neither side can withdraw after the draw. Both evaluate the deal before the draw.

On some runs the operator gets nothing on a pass and rationally skips the extra work. The lender collects the whole pass receipt on those runs. If the reward needed to induce effort is large, a run with fewer passes can generate more expected repayment for the lender. Even then, enough runs must reward effort to make the deal worthwhile for the operator.

A lower bill helps in **both** kinds of run. It also lets the operator accept a smaller fraction of runs that reward effort. An easier test raises the return on runs where the operator tries. It leaves the loss on runs without effort unchanged. As a result, the operator may be able to borrow for setup under the lower bill alone.

![Across two equal savings, only a lower bill funds a contract at one quarter of a money unit. High effort in every draw becomes feasible sooner under the easier test.](../figures/finance.svg)

**Figure 1. Two decisions in the same financing model.** The horizontal axis adds the operator’s cash to the ordinary invoice it can pledge once. Each threshold includes equality under weak incentives and participation. At the left threshold of each striped interval the operator accepts a zero expected gain and chooses effort when indifferent in the paid draws. At the right threshold it can choose effort at a tie in every draw. Above that second threshold, full effort can be strict. The example uses exact model amounts. No deployment data enter the figure.

Take a bill of $5/4$, a burden of $3/2$, a pass receipt of $4$, and pass probabilities of $3/4$ with effort and $1/4$ without it. Each saving is $1/10$. At cash of $1/4$ and no ordinary collateral, the lower bill requires a loan of $9/10$. The operator can strictly prefer effort on one third of the draws and strictly prefer to skip it on the rest. A pass reward of $46/15$ on the paid draws lets the lender break even and leaves the operator an expected gain of $1/60$. This contract shows what is feasible. A contract that maximizes the fraction of paid draws would require a tie.

Under the easier test, the loan still has to cover one full unit. The most the lender can collect in expectation while keeping the operator willing to participate is $23/24$. Even weak incentives leave a shortfall.

If the customer requires the full test on every run, the striped regions cannot meet that requirement. If the operator can walk away after a bad draw, the lender loses the commitment on which the comparison relies. And if a complete test can be bought directly and verified, the parties should price that alternative before applying either cutoff.

## What a field record would have to show

An invoice can establish that setup occurred. To distinguish the two financing decisions, match the advance, the timing of any reward draw, the right to withdraw, the executed test, and the disposition of its proceeds on the same installation. Retain failed tests and installations with no test. A record containing only passes cannot reveal how often an operator would have passed without the extra work.

[Derivation, source boundaries, and arithmetic](../records/I_financing_scope.md)
