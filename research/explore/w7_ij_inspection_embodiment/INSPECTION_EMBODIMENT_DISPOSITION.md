# Which inspection fleet gets a defect signed off?

**Workstreams I and J · exploratory note · input revision `ba1ce23591f8d0a398261db6e44dd64fff3c9728`.** A plant operator is procuring condition inspection between routine rounds and maintenance work orders. Its unit of output is **accepted defect disposition (ADD)**. One ADD is one distinct fault that has been isolated, assigned an authorized disposition and signed off against the buyer's evidence rule by the contractual deadline. An authorized referral for corrective maintenance may qualify. A suspected defect, an unreviewed alert and a duplicate observation each earn zero. Asset repair and return to production have their own timestamps.

An aerial scout can repeatedly flag heat at a cabinet without establishing its cause. A qualified ground unit can take a targeted contact reading while a technician still has time to authorize a maintenance lockout. That sequence has value only if the ground unit has been released to service, the referral identifies the right asset and the owner can sign. This note derives the prices and delays at which the sequence changes the purchase. It takes the unit sold and the timing of usable evidence from [Paper 2, §§2–3 and 7](../../../papers/autonomous_firm/The_Production_of_Capability.md) and the [full-stack edification memo](../../memos/EDIFICATION_02_FULL_STACK_VINTAGES_AND_HOLDUP.md). Claim ownership and the v1.0 gate decisions follow the [canon](../../portfolio/CANON.md).

## Matched routes, tickets and resources

Use one scheduled plant shift as the clock. Every architecture faces the same $N>0$ due asset points, $0<\lambda\le N$ distinct true faults per shift, crew budget $H>0$ technician-hours per shift, access windows, signatory and audit horizon. The buyer purchases one fleet-equivalent of installed unit slots. Pure fleets fill every slot with one embodiment. The mixed fleet fills share $0<x<1$ with scouts and the rest with ground units. All capital and maintenance costs follow the equipment actually deployed. Rates are divisible totals over replicated routes or staggered units. Cases have a common deadline with time for all scheduled stages. The model admits a representative fraction of each due cohort and measures the remainder as late or unresolved. It makes no claim about tail delays in a bursty queue.

Blind patrol follows the same preassigned route order. Before the first pass the true-fault density is $\lambda/N$ across route segments. Each primary survey reading covers a fresh point until the route is complete. More frames then revisit points. Thus $S(R)=\lambda\min(1,R/N)$ is the true fault flow encountered at $R$ point readings per shift. A reading here is a recorded inspection point, at a common counting granularity across rigs. Video frame rates and the number of channels on a probe would be poor substitutes. An exterior cue can identify *where to look* even for a fault whose cause is occluded. Fully invisible faults require a separate ground round and fall outside this cue-addressable cohort.

| Fleet | What can reach the signatory | Binding resources |
| --- | --- | --- |
| Drone $D$ | An aerial anomaly ticket goes straight to the owner technician. The scout has no contact tool. It cannot open an enclosure, turn a manual valve or clear an obstructed view. | Sortie and battery turnaround, false referrals and the crew time available for field verification. |
| Quadruped $Q$ | A slower blind patrol combines thermal, acoustic and contact inspection with permitted light manipulation. Ground evidence screens out false alarms before maintenance lockout. | More expensive unit slots, heavier per-sortie servicing and the period from a hazardous-zone fault through repair, calibration and site release. |
| Mixed $M$ | The scout supplies an asset ID and candidate location. A ground unit visits each admitted candidate, including false referrals. Its evidence goes to the same signatory. Difficult cases consume additional human exception time. | Both fleets share the slots. Referral preparation, safe routing and alignment consume verifier time. The operator also pays for coordination. |

### From raw readings to ADD

**Drone.** Let $R_D=r_D s/(s+b)$, where $r_D>0$ is the on-task scan rate, $s>0$ is flight time and $b\ge0$ is battery turnaround in the same units. Per true candidate, $f\ge0$ additional false tickets reach the queue. Triage uses $h_D>0$ human hours per true ticket and $h_F>0$ per false ticket. The crew can investigate and sign ordinary cases within $h_D$. A share $o\in[0,1]$ of genuine candidates needs contact or access the crew cannot secure before this deadline without a prior ground verification. Those cases use triage time and stay open. Hidden status and false tickets cannot be identified at admission. Every admitted cohort has the same mix. These are restrictions on routing and permits that a site can test.

$$
B_D=\min\left\{S(R_D),\,\frac{H}{h_D+f h_F}\right\},\qquad
A_D=(1-o)B_D.
$$

Indeed, processing $z$ true candidates also takes $fz$ false tickets and $(h_D+f h_F)z$ crew hours. Both bounds on $z$ are attainable under proportional admission. The occluded share survives triage as a backlog. A dispatchable contact technician, a permitted manual entry or a reliable prefilter can shrink these burdens.

**Quadruped.** In a fault-to-fault cycle let $t>0$ be released on-duty shifts, $m$ scheduled servicing accumulated over sorties, $r$ physical repair time and $d$ time from mechanical completion through calibration and formal release. The three downtime intervals are sequential and nonnegative. Withdrawal starts when the unit faults. Work attempted during $d$ is ineligible for accepted service. With no ready substitute, released duty is $u(d)=t/(t+m+r+d)$. An on-duty ground unit takes $r_Q>0$ route readings per shift including travel, local screening and contact. Each genuine packet requires $a=a_0+e a_E>0$ human hours for routine authorization plus extra work on exception share $e$. Only the owner can authorize the maintenance disposition. The configured probe and permitted manipulation can resolve the modeled contact cases.

$$R_Q=r_Q u(d),\qquad A_Q=\min\{S(R_Q),H/a\}.$$

The route supplies at most $S(R_Q)$ distinct packets and the owner signs at most $H/a$. Admitting the smaller flow attains both resource constraints. Average released duty measures scheduled unit-hours in service. A contract requiring continuous coverage by at least one unit needs the joint outage schedule and spare policy.

**Mixed fleet.** With $k>0$ targeted visits per qualified ground shift, each candidate takes $1/k$ basic ground shifts and $g\ge0$ additional ground shifts for handoff. The scout covers $S(xR_D)$ true candidates. The verifier sees the same $f$ false tickets per true ticket. A false ticket consumes its whole visit, then drops out before human lockout. Let $Z$ be the genuine flow physically verified before the human desk.

$$
Z=\min\left\{S(xR_D),\,\frac{(1-x)u(d)}{(1+f)(1/k+g)}\right\},
\qquad A_M=\min\{Z,H/a\},\qquad R_M=xR_D+(1+f)Z.
$$

Every genuine verified candidate has an audit-ready packet. The proof is the ground shift budget $(1+f)Z(1/k+g)\le(1-x)u(d)$, followed by the same signatory constraint as $Q$. Balanced, buffered stage loads can attain these minima. $R_M$ counts one recorded ground inspection for every targeted visit as well as the aerial readings, even if a human signature is pending. False and duplicate readings can increase the raw metric. If signatures expire between stages, contact fails, or drones cannot nominate hidden cases, measure the loss at that stage before applying the comparisons.

## Three decision boundaries

**1. A raw-scan winner can finish last on ADD.** Put $L=\min(A_Q,A_M)$. In this model the reversal is strict exactly when
$$
R_D>R_Q,\qquad (1-x)R_D>(1+f)Z,\qquad o>1-L/B_D .
$$
The first two inequalities compare every recorded reading. For the third, $B_D>0$ under positive survey and human capacity, so dividing $(1-o)B_D<L$ proves necessity and sufficiency. If $L=0$, strict last place is impossible. If $L>B_D$, it can occur even at zero occlusion. At an attainable equality the corresponding comparison ties. For fixed $L>0$ and $o<1$, the same ADD boundary is
$$
(1-o)S(R_D)<L \quad\text{or}\quad
f>\frac{(1-o)H/L-h_D}{h_F}.
$$
This follows by applying the strict inequality to either member of the minimum. When changing $f$ or $H$, recompute the rival flows as well. The worked case below solves that joint comparison.

**2. Repair completion can pass a mechanical readiness test while missing the plant's inspection-service SLA.** For contracted minimum released duty $0<\sigma\le1$,
$$
u(d)\ge\sigma\quad\Longleftrightarrow\quad d\le d_* =t(1/\sigma-1)-m-r.
$$
Multiply by the positive cycle length. A release delay causes a pass-to-fail crossing exactly when $0\le d_*<d$. Equality meets the SLA. If $d_*<0$, even immediate release misses the target. A dispatched spare could cover the gap only if its qualification and task configuration satisfy this contract.

If the buyer instead specifies **plant production uptime**, add a restoration assumption. Suppose each due fault lacking timely disposition causes $\ell>0$ *incremental*, nonoverlapping plant-shifts of lost production before a fallback restores service. Timely disposition averts that loss. Measure uptime against one scheduled plant-shift, with $\ell\lambda\le1$ and other downtime held at zero. Then $U_i=1-\ell(\lambda-A_i)$. For target $\tau$, write $Y=\lambda-(1-\tau)/\ell$. A nonpositive $Y$ makes the target automatic. If $Y>\min(\lambda,H/a)$ the ground fleet cannot meet it even with ample traversal. Otherwise, for $Y>0$, $U_Q\ge\tau$ iff $u(d)\ge NY/(\lambda r_Q)$. This follows by imposing $A_Q\ge Y$ on both arguments of its minimum. Substitution for $\sigma$ above gives the release cutoff, with a negative cutoff if required duty exceeds what the plant can buy. ADD records alone do not identify $\ell$.

**3. The mixed fleet must pay for the handoff and both kinds of hardware.** Let $v>0$ be buyer value per timely ADD, $C_D,C_Q$ the per-shift booked costs of the full homogeneous fleets, and $C_x=xC_D+(1-x)C_Q$ the cost of the split slots. Include capital recovery, servicing and repair in the booked costs. The reserved crew payroll is common and cancels. $K\ge0$ is the incremental per-shift integration/support charge. Ground time $g$ has already reduced output. For $P_j=vA_j-C_j$ and $P_M=vA_M-C_x-K$ the exact monetary cutoff is
$$
K<K_*=\min_{j\in\{D,Q\}}\{v(A_M-A_j)+C_j-C_x\}.
$$
Subtract each pure-fleet payoff from $P_M$ and require both differences to be positive. If $K_*\le0$, no nonnegative fee buys strict dominance. At $K=K_*$ the best pure fleet ties. A buyer with a hard SLA can first remove infeasible offers. Comparing against both unconstrained payoffs is a stronger test when an offer fails the SLA.

The condition also yields a procurement limit on *time per referral*. Define $T=(\max(P_D,P_Q)+C_x+K)/v$. For $T>0$, $P_M>\max(P_D,P_Q)$ iff all three conditions hold:
$$
S(xR_D)>T,\qquad H/a>T,\qquad
g<g_*=\frac{(1-x)u(d)}{(1+f)T}-1/k .
$$
Each stage must pass $T$ ADD per shift. Solving the ground-stage inequality gives $g_*$. If $T\le0$, use $A_M>T$ directly. Equality in a limiting stage ties the best pure alternative if the other stages can reach $T$. These conditions apply to a specified feasible mix and workflow. An operator free to choose $x$ needs at least one feasible split satisfying the same inequalities. They do not establish a universal optimal fleet share.

## Synthetic normalized witnesses · exact arithmetic throughout

All numbers in this section are **synthetic normalized witnesses** in shift, technician-hour, slot and value units. None estimates a field rate, price or legal requirement.

| Input | Synthetic normalized witness |
| --- | --- |
| Common plant and signatory | $N=4,\ \lambda=H=1,\ v=4$ |
| Drone | $r_D=16,\ s=b=1/4,\ f=1/2,\ o=1/4,\ h_D=h_F=1$ |
| Ground | $r_Q=3,\ t=4,\ m=r=1/4,\ d=1/2,\ a_0=1/2,\ e=1/4,\ a_E=1$ |
| Coordination and costs | $x=1/2,\ k=5,\ g=1/20,\ C_D=1/4,\ C_Q=3/4,\ K=1/4$ |

| Per scheduled shift | Drone | Quadruped | Coordinated mix |
| --- | ---: | ---: | ---: |
| Raw point readings | $8$ | $12/5$ | $11/2$ |
| Distinct accepted dispositions | $1/2$ | $3/5$ | $1$ |
| Net buyer payoff after booked costs | $7/4$ | $33/20$ | $13/4$ |

The drone's booked equipment cost per raw reading is $1/32$ versus the quadruped's $5/16$. The ground unit's released duty is $4/5$. In the mix the scout covers the route, and the verifier can handle $8/5$ tickets, enough for the $3/2$ referred. The signatory needs $3/4$ hour per accepted packet. For the pure drone the same roster admits $2/3$ genuine candidates. One quarter of these still lack contact. An additional frame can consume staff time while leaving the number of signed dispositions unchanged.

**Reversal and its two margins.** Vary the false-ticket ratio across its one-ticket-per-benign-point range $0\le f\le3$ while keeping $o=1/4$. The formulas reduce to $A_D=3/[4(1+f)]$, $A_Q=3/5$, $A_M=\min(1,8/[5(1+f)])$. Both mixed bounds exceed $A_D$, and $R_M\le4+8/5=28/5<8$. Thus drones rank first on raw readings across this range, and last on ADD exactly for $f>1/4$. At $f=1/4$ they tie the ground fleet. Holding $f=1/2$ instead, the strict reversal requires $o>1/10$. Holding the other friction at its witness value, removing false referrals gives the drone $3/4$ ADD and removing occlusion gives it $2/3$. Each change takes the drone past $3/5$.

**SLA crossing.** A standalone ground fleet meets $\sigma=5/6$ at the exact cutoff $d_*=3/10$. The repair-only proxy $u(0)=8/9$ passes. Actual released duty $u(1/2)=4/5$ fails. For a production buyer taking $\ell=1/2$ and $\tau=13/16$, the required ADD flow is $5/8$ and the required ground duty is again $5/6$. With immediate release, $A_Q=2/3$ and $U_Q=5/6$. At the actual delay the three production uptimes are $3/4,\ 4/5,\ 1$ for $D,Q,M$. The mixed fleet clears this particular production SLA even though its ground units face the same release delay.

**Price, dispatch and the value of actually sharing the cue.** The split costs $C_x=1/2$ before coordination. Its payoff before the fee is $7/2$, leaving fee headroom $7/4$ against drones and $37/20$ against quadrupeds. The drone offer sets $K_*=7/4$. At the stated fee $1/4$, strict dominance requires $T=5/8$ and $g<17/75$. The actual $g=1/20$ passes. At $17/75$, the ground queue brings payoff down to the drone's $7/4$.

For a control, give the same split independent patrol routes and remove the digital cue transfer. The aerial leg can deliver at most $1/2$ even if it gets the whole human budget. Blind ground patrol adds at most $3/10$ on fresh points. Giving it full credit and ignoring overlap or crew contention is generous to the independent split. It still yields at most $4/5$ ADD. The linked mix's extra payoff over that upper bound is at least $4(1-4/5)-1/4=11/20$, charging only the linked fleet the fee. Targeting shortens the ground search without relaxing the shared crew or fault budgets.

Reproduce these synthetic normalized witnesses with `python3 research/explore/w7_ij_inspection_embodiment/verify_w7_ij_inspection.py`. The verifier evaluates derived cutoffs on both sides and at equality using exact fractions.

## Non-binding exploration and alternative methods

**A weaker proof from the work-order ledger.** Let $L>0$ now be a *demonstrably attainable lower bound* on each rival's timely ADD on the same cohort. Give the drone every admissible dispatch advantage. Suppose at most $B$ distinct true candidates can reach it. Across each feasible admitted mix, at least fraction $\underline o$ of its true candidates still needs access unavailable before the deadline. For every true candidate triaged, at least $\underline h>0$ technician-hours are unavoidable, and false referrals consume at least another $\underline w\ge0$ hours on average. These are lower bounds on total work divided by true candidates admitted, including any selective triage the site actually permits. If $z$ true candidates are admitted, then $z\le B$, $(\underline h+\underline w)z\le H$, and signed dispositions are at most $(1-\underline o)z$. Consequently
$$
(1-\underline o)\min\{B,H/(\underline h+\underline w)\}<L
$$
suffices whenever the observed raw ranks favor drones. No independence of visibility, fault type or service time is needed. Requalification need only leave enough *released* ground capacity during the due windows for the rivals to attain $L$. Positive occlusion, positive false-positive cost and positive delay by themselves imply no ranking. Strict separation certifies the reversal from these bounds alone. Overlapping bounds leave the comparison open. If cheap prescreening or earlier manual access breaks either workload bound, remeasure it. A population-average occlusion rate alone cannot bound the cases a dispatcher selects.

**Spare parts, certified configurations and common failures.** Suppose the site's acceptance procedure requires a documented release after a specified actuator swap on its hazardous-area configuration. A stocked actuator removes the procurement wait while the repaired unit still owes calibration and release. A pre-cleared replacement with the required tools and site authorization can cover part of that interval. Value the replacement at the incremental signed work and any separate contractual penalty it avoids during the uncovered window, less carrying cost and the expense of keeping its qualification current. When the human desk already binds, the extra spare may add zero ADD. Standardizing the ground fleet pools compatible parts, test fixtures and qualified repair capacity. A common-component hold can also suspend the entire pool. A second approved family offers continuity only if it can legally perform the same task, with its own stock and release capacity. Check the actual site rule, equipment certificate, repair scope and substitution terms for an ATEX or US Class I, Division 1 deployment. The IECEx directory records distinct scopes of repair and protection for service facilities. The post-swap site procedure here is an assumption. [IECEx service facilities](https://www.iecex.com/who-we-are/excbs/service-facilities/)

**What a utility or process-plant buyer could test.** TenneT's substation pilot design selects frequently inspected points that a robot can observe and explicitly calls out visibility, accessibility and output-quality testing. Route completion on those points has a selected denominator. It leaves open how many faults in a full due cohort could earn closure by the deadline. The pilot motivates a matched route study. It supplies none of the witness values. [TenneT Grid Field Operations, 18 September 2024, slide 10](https://www.nen.nl/media/wysiwyg/Presentatie_TenneT_Digitale_transformatie_onder_hoogspanning.pdf) · [Repository inspection evidence and scope](../../quadruped_operator_followup.md)

| Buyer measure | Records and denominator | Comparison it can overturn |
| --- | --- | --- |
| Accepted closure yield and timeliness | Link asset, unique fault, original alert, contact packet, work order, signer and timestamp. Count once per due fault at a common audit horizon. Reconcile reopened/rejected cases. Report ADD per scheduled plant-hour and share of all due confirmed faults signed on time. Independently sample alert-negative assets for missed faults, weighting for sampling probabilities. | A raw-scan lead that survives this denominator contradicts the proposed reversal for that cohort. |
| Cost of false handoffs and unresolved access | Record every referral, crew minutes, lockout request, exception cause and hours used on false tickets. Track contact-required cases still open at cutoff. Compare raw points per shift, human minutes per ADD and marginal coverage from permitting earlier technician entry. | Identifies which of $f h_F$, $o$ and human slack could change the award. |
| Accepted service and physical outage | Record withdrawal, repair completion, calibration pass, site release and first accepted route. Separate post-release idle time. Divide released unit-hours by contracted unit-hours. Use plant event logs and credible avoided-outage comparisons to estimate $\ell$ separately. | Distinguishes parts shortages, release queues, lack of due work and actual production lost. |
| Delivered cost of coordination | Match route IDs, scout referrals, ground arrival, evidence acceptance and paid support charges. Include unsuccessful dispatches. Recover occupied verifier time per ticket, feasible human-only follow-up, spare coverage and equivalent independent patrol costs. | Tests the $g$ and $K$ limits against the buyer's best eligible offer. |

Compare route-shifts on the same access class, asset risk, workload, staffing, deadlines and audit rules. Rotate assignments on matched routes where feasible and reconcile order effects from faults already fixed. Use blinded adjudication and shadow scoring where the same fault cannot be served twice. Differences in route selection, deferred jobs or permission to touch an asset can otherwise produce the ranking. Paired causal ADD, actual queue loads, post-repair release delays, spare substitution rights, signed prices and avoided outage time remain unidentified. The next purchasing question is whether the scout's cue changes which defects the buyer can sign before its existing crew window closes.
