# Which saving unlocks the deployment, and who should see the test?

**Independent target reading, version 1.** This record fixes questions, readings, and potential falsifiers before opening the proof appendix, author verifier, or referee report. Source statements, diagrams of ownership in CANON, and the portfolio register were available. The same researcher encodes and tests this reading in later steps. That limits independence. A separate semantic reviewer and an adverse economic reader still have work to do.

Read [Paper I](../../papers/learning_and_capital/README.md#5a-p1j--endogenous-contracts-and-sealed-procurement) at `58546d7d559cfebac5a2991aa2bc62442f2add37`, especially lines 13–23, 280–345, and 351–410. The [claim register](../portfolio/CLAIMS.json) contains the older groups P1.1 and P1.2. [CANON](../portfolio/CANON.md#paper-1-track-c) records the later signed scope of the extensions. No register, verdict, paper, or publication edition changes here. The operating supplement is [§8 at 627eb28](https://github.com/amarmurray/robotics-economics/blob/627eb289f6a54a93f2f61663d5cc7f50a4dc5929/AGENTS.md) without importing that branch.

## P1.J1 · One validation project and two sources of savings

An operator chooses whether to commission an installation. A legacy service can still produce the ordinary invoice. Would equal improvements in expected private value unlock the same installation? If a setup bill falls, less must be borrowed. If hidden diligence costs less, the operator also needs less upside to prefer validation over fallback. A buyer signing for the same shipped units under both actions does not distinguish those actions.

The source asks several different questions. Preserve their separation.

1. Can a financier break even, the operator participate, and validation be strictly optimal **in every draw**? Is the weak boundary attainable, and what selection is needed?
2. Can the project get built with **some** distribution of efforts when setup is certain, a lottery is irrevocable, and only ex ante participation matters?
3. Which saving raises the high-effort financing margin more after reoptimizing the contract? Does that comparison carry to the larger class in question 2?

### Target model

Amounts are in one common money unit at zero interest, and probabilities are unitless. Date-0 spendable wealth is $W$, with $0\le W<I$. The project requires a publicly verified, nondivertible bill $I$. The same ordinary claim $C\ge0$ matures at date 2 even if the project is declined. The new outcome $Z$ pays $RZ$ separately, with $R>0$. A risk-neutral competitive financier advances at least $D=I-W$ at date 0, settles after receipts, and cannot seize assets twice. The operator loses net private value $\delta=c-v>0$ under hidden high effort, a utility cost with all cash prerequisites already included in $I$. The good outcome has probabilities $1\ge p>q\ge0$ under high and low effort, respectively. Let $d=p-q$ and require $dR>\delta$ in the paper's interior. Outside wealth is $W+C$. No active monitor, side signal, renewed contract, or second guarantee enters this reading.

A contract may leave the operator arbitrary nonnegative terminal funds $r_0,r_1$ after failure and success. A useful necessary constraint comes directly from total available assets. At effort with probability $z$, average operator funds satisfy

$$r_0+z(r_1-r_0)\le W+C-I+zR$$

when the lender breaks even on that contract. Ex ante break-even replaces the inequality by its expectation for lotteries. This representation also allows the operator to retain unspent advances. To claim economic sufficiency, construct a date-0 advance and feasible state payments. A residual inequality alone does not exhibit such a contract.

High-effort incentive compatibility is $d(r_1-r_0)\ge\delta$. Strictness means $>$. With $N=pR-I-\delta>0$, write $H=p(R-\delta/d)$, $L=qR$, and $M=W+C+H-I$. The target is weak high-effort existence iff $M\ge0$ and strict high-effort existence iff $M>0$. At $M=0$, an indifferent operator must choose high effort. A fixed-contract effort mixture with positive high effort cannot supply extra pledgeability if $M<0$. Test excess advances and contingent assignment of $C$ explicitly.

For $N_0=qR-I<0<N$, a lottery is drawn **after irrevocable setup and before effort**. The operator cannot withdraw after seeing the draw. Ex ante participation requires a high-effort share $t\ge t_0=-N_0/(N-N_0)$. The claimed upper bound on average pledgeable project income is $\max\{H,L+t_0(H-L)\}$. Verify necessity for arbitrary admissible drawings and sufficiency by actual contracts. If only finite lotteries get formalized, disclose that restriction. Distinguish a fixed incentive tie from commitment to a random menu. Establish whether a strict optimum exists or only a supremum, and whether a lottery can rescue the project at $M=0$.

Compare a common saving $0<s<\delta$ in $I$ or $\delta$ with $p,q,R,W,C$ held fixed. Recheck domains **in both arms**. The printed all-high margin gain is $s$ versus $ps/d$, and the same private NPV gain is $s$. A zero fallback probability removes the extra channel. A zero likelihood gap with positive burden breaks high-effort incentives at the source. Any limit toward zero with $R$ fixed must respect $dR>\delta$, or switch models explicitly. Monitoring that makes the action contractible, direct purchase of a complete run, and cash costs falling due before settlement require separate menus.

### A new prediction to challenge, beyond the printed all-high comparison

If low effort pledges more than high effort, setup savings may instead help **sure setup with some high draws** more. Write $T=dR-\delta$, $K=I-qR$, and $a=W+C$. Under $0<s<K<T$, $0<s<\delta$, and $p(T+s)/d<qR$, the candidate minimum available wealth plus collateral in the two arms is

$$a_S=\frac{(K-s)q\delta}{dT},\qquad a_E=\frac{Kq(\delta-s)}{d(T+s)}.$$

The candidate sign of $a_S-a_E$ is the sign of $KdR-\delta(T+s)$. Test both directions, equality, and the transition to high-effort pledgeability dominance. Try $(p,q,R,I,\delta,s,W,C)=(3/4,1/2,4,21/10,3/4,1/20,2/5,0)$ as a prospective counterexample to an unqualified saving ranking. Require an explicit strictly implementing menu with strict participation in the successful arm, and an upper bound in the unsuccessful arm. This would narrow an extrapolation only. Do not label the paper refuted unless its own quantifiers fail.

## P1.J2 · Eligibility and rival prices

A service supplier can pay for a qualification attempt. Its rival may observe the procedure without observing the result. Does revealing a favorable test before rival prices lock reduce realized eligibility rent enough to make the supplier decline the attempt? Hold auction rules, costs, and attempted technology fixed. A post-lock official finding is a different treatment.

Two risk-neutral suppliers quote for one complete indivisible lot. A buyer pays the winning eligible supplier its own quote under an inclusive reserve $B$. Known delivery costs satisfy $0\le f<r<B$. Bids lie in $[c_i,B]$ or the supplier abstains. Ties favor focal supplier F. Rival R is always eligible. F knows its binary eligibility before quoting. The attempted procedure and chance $0<p<1$ of success are public. Concealed eligibility means no informative participation signal until prices lock. Public eligibility means a compulsory truthful pre-lock report. Entry costs for R, private costs, endogenous reserves, and repricing are excluded.

Define $g=r-f$, $m=B-r$, $u=(1-p)m$, and $l=r+u$. The target concealed profile has continuous focal CDF $(1-u/(x-r))/p$ on $[l,B]$. R uses $1-(g+u)/(x-f)$ on $[l,B)$ and a reserve atom $(g+u)/(B-f)$. Reconstruct a probability law with the advertised strict and weak tails. Check every admissible pure deviation, both boundary bids, abstention, and averaging over mixed deviations. R loses ties even when eligible F bids at the reserve. Proving the displayed identities only on the open support would leave the institution unchecked.

On public failure R is alone. On public success a pair of bids $(r,r)$ achieves rents $(g,0)$. The rival's losing strategy need not be unique. Distinguish existence of the displayed equilibrium, uniqueness of its payoffs among all equilibria, and uniqueness of strategies. Seek mixed or gapped-support counterexamples to any uniqueness claim. The floor removes one class of threats while leaving other dominated bids available.

With an observable, already funded fee $k\ge0$ paid **before** the test, attempt values are $p(g+u)-k$ and $pg-k$. The optimum can abstain for zero. A strict switch requires and is implied by $pg<k<p(g+u)$. Equality gives indifference in exactly one regime. Do not describe an off-path public loss as realized negative equilibrium value. Vary the lock date, rival posterior, and whether the procedure itself is announced. Test rents at zero and full eligibility, a binding cost-level reserve, rival abstention, and alternative tie priority without carrying the interior equilibrium into an altered game by fiat.

## Predeclared verification boundaries

The first executable checks will use real-valued Lean statements and small exact rational witnesses. The tests target the above inequalities, constructive contracts, CDFs, and deviation arguments. No market solver, parameter sweep, simulation, schedule, or experiment on live operations is authorized. A test passes when its declared identity, sign, counterexample, or impossibility certificate holds. A failed example is retained with its reason. The formal and computational tracks remain separable.

The relevant observations join the same installation, legal payer, deposited amount, test specification, original deadline, and enforceable settlement. For the tender, record each eligible bidder's last editable price, disclosures, and participation, including failed qualifications. A timely ordinary invoice, paid monitor, or repricing opportunity can overturn the intended interpretation. The same offer, receipt, or supplier rent may enter a consolidated account only once. A bridge between J1 and J2 needs a joint law, enforceable assignment, delivery funding, and settlement timing. No observation of the paper's exact parameter vector or field treatment effect is presumed.
