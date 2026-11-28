# Author response — Recursive Firm Theory, Gate B major revision

**State: GATE B REVISION READY FOR INDEPENDENT RE-REVIEW. Gate B remains OPEN.**

This is the author's point-by-point response to the independent [referee report](recursive_firm_referee.md), published in commit **b877b195df9a52aff9acdf6423778bf09533ab76** on analytical edition **77c36456ba97ae42bb316e6d95dea1176ba88b9b**. The full report was read before any edit. The revision starts from b877b19 and addresses all six required revisions and objections B1–B10. Historical Gate A closure is retained as provenance; this response and its supporting readers do not certify an independent Gate B pass.

The substantive files are the canonical [manuscript](../research/recursive_firm/README.md), [proof appendix](../research/recursive_firm/PROOFS.md), [Fraction verifier](../research/recursive_firm/verify_p35_dormancy.py), [Lane 3 handoff](../research/recursive_firm/LANE3_HANDOFF.md), [claim/gate record](../research/recursive_firm/GATE_A_RECORD.json), and this memo. Root is the sole file writer. Supporting agents read and challenged disjoint mathematical issues without editing. The referee report, Papers 1–2, shared CANON, Robin source packet and Symbotic–Walmart packet are unchanged. Minimal root HANDOFF/manifest changes record the scoped publication as required by AGENTS.md.

**Execution boundary:** zero finite-game solver runs, zero oracle requests/runs, zero NumPy sweeps and zero historical simulation runs. All new mathematical checks are in the 172-line Fraction verifier. No empirical parameter was estimated. Calendar acceptance deadlines remain retired.

## 1. Required revision 1 / B1 — payment timing

**The objection is accepted.** The old threshold was valid only for prepaid commitment. Prospective record tagging alone did not establish when the firm must give up money or service.

### Change

P35.T now appears immediately before the activation threshold in the manuscript and as PROOFS A.5.1 immediately before A.5.2. With live-draw cost paid before the draw and live-event cost paid after arrival but before qualification,

$$
D_a=1-a(1-\lambda),\qquad K_a=\lambda/D_a,\qquad
V_{\rm proto}=(H_G-C_E)K_a-C_0-C_F/D_a.
$$

The proof derives both the geometric sums and the active-protocol Bellman equation. It distinguishes protocol commitment from optimal abandonment or switching. The cash components \(c_0,c_E,c_F\) are separately dated; economic opportunity cost is not automatically a cash invoice, and an event obligation cannot be paid with a receipt earned only afterward.

| Institution | Value | Strict standalone gain |
| --- | --- | --- |
| Prepaid upfront | \(H_GK_a-C\) | P35.3's threshold |
| First live-event call-out | \((H_G-C)K_a\) | \(H_G>C\), for every \(\lambda>0\) |
| Every live draw | \((\lambda H_G-C)/D_a\) | \(\lambda>C/H_G\) |

The event/flow regimes explicitly cancel unpaid invoices on commercial expiry. If an event invoice survives expiry, its value is instead \(H_GK_a-CK_\beta\). At \(\beta=1/2,\delta_{\rm obs}=1/2,H_G=5/4,C=1\), this gives \(-1/45\) at \(\lambda=1/8\) and \(+1/4\) at \(\lambda=1\). Thus cancellation, not event timing alone, removes arrival intensity from the sign.

The prepaid institution is now a concrete nonrefundable site-instrumentation and exclusive-validation reservation requirement. A supplier that takes over the same prepaid cost needs a zero-rent live-event charge \(C/K_a\), preserving the original NPV. Equal face charges across payment regimes are not assumed to be economically equivalent financing.

### Reproduction and remaining scope

The verifier reproduces B1's exact \(-1/3\) versus \(4/9\), and \(1/5\) versus \(-2/5\), hybrid accounting, post-expiry billing and supplier conversion. Flow invoices require their own reserve/refill prefixes. The theorem is conditional on the declared payment contract and no newly observed profitability information before the mandatory event payment.

**Author disposition submitted:** proof plus institutional narrowing. Independent acceptance remains pending.

## 2. Required revision 2 / B2 — a primitive dormant region

**The objection is accepted.** The all-histories supersolution remains useful, but assuming every reachable margin is nonpositive does not locate a dormant region.

### Change

P35.D and A.5.3 now construct a nonempty region from a complete, dated menu. The ordinary core is already viable, with a mature zero-bridge cash plan. Every available procedure has direct setup cost \(c_m\ge1/2\), natural useful-arrival probability \(\lambda_m\le1/8\), and an initial reserved-slot opportunity cost \(1/2\). Each fresh cohort has one stake at most three, with \(\beta=1/2\).

The physical institution allows one instrumented/pending cohort and one evidence route at a time. Setup must precede generation of any admissible natural, perturbed or purchased test. The menu includes:

- Ordinary operation, waiting and retained procedures.
- Known-error rollback, whose ordinary residual is the explicitly priced lost flow \(-\ell\).
- Natural sampling after setup, including adaptive continuation after misses.
- A genuinely informative perturbation or purchased fresh reference at \(q_{\rm pert},q_{\rm ref}\ge3/4\), paid now and delivered next date.
- A competent external provider or joint lab implementing the same adaptive programs, possibly with a stronger preparation technology already at the cost floor, subject to the same physical test constraints and real resource prices.

This is a common technology restriction, not a claim that actual suppliers necessarily face those limits. Provider fees cancel within consolidated accounts; real costs are counted once. No unmodeled resale stake, subsidy or other customer pool supplies value.

The procedure can genuinely improve: success changes

$$
c_{m^+}=(c_m+1/2)/2,\qquad \lambda_{m^+}=\lambda_m/2.
$$

The cost floor and arrival cap follow from these transitions and remain valid for every retained/rollback option. Future improvement is therefore present, but cannot escape the primitive bounds.

### Proof mechanism

At an already-paid active protocol, potential \(U=3/4\) dominates every next action:

$$
\text{sampling}\le 3/8+(7/16)(3/4)=45/64<U,\qquad
\text{fresh test}\le-3/4+(1/2)3=U.
$$

Waiting gives at most \(U/2\); abandonment gives zero. Every new internal start therefore has increment at most \(-1+U=-1/4\). A guaranteed-next-date turnkey package costs at least \(7/4\) in real resources, so its value is also at most \(-1/4\).

The proof assigns zero potential to unstarted states, \(U\) to paid active states, and the discounted receipt bound to pending tests. Backward induction and discounted transversality cover every adapted history, including buying a reference after misses. Already-sunk protocols may have positive continuation; the paper does not mislabel those as zero-value states.

The example \(B=2,c=1/2,\lambda=1/8\) funds both setup-plus-reference cash \(5/4\) and the turnkey price \(7/4\). It is dormant despite feasible alternatives. Ordinary residuals are derived from the stated flows rather than presumed nonpositive.

### Exact boundary and whose dormancy

For \(q_{\rm ref},q_{\rm pert}\ge1/2\),

$$
\bar U=\max\{2/3,3/2-q_{\min},0\}\le1,
$$

giving weak dormancy; strict fee floors give strict dormancy. At \(q_{\rm ref}=1/4\), the referee's route gives

$$
-1-1/4+(1/2)3=1/4,
$$

with actual cash \(c+q_{\rm ref}=3/4\). That cheaper fresh-record market lies outside the region.

A feasible turnkey price below \(3/2\) can support external inquiry with zero internal starts. The manuscript therefore distinguishes **internal dormancy** from **total dormancy of the declared claimant/stake system**. The latter also requires voluntary participation and no additional provider stake.

Two further escape boundaries are retained explicitly: postponing setup until after a bought record arrives, and running a natural draw alongside a bought next-date test. Both can defeat the weaker boundary. Their exact counterexamples are in the single verifier.

The general all-histories supersolution is retained separately as a sufficient certificate for richer menus. It no longer substitutes for primitive membership.

**Author disposition submitted:** constructive theorem and explicit exits; no claim that a real firm has been located inside the region.

## 3. Required revision 3 / B3 — improving the next inquiry

**The objection is accepted without retreating to a fixed-technology headline.** P3.5 is now split into two theorems.

### P3.5a: fixed-technology repeated inquiry

The stationary prepaid threshold and operation-funded renewal construction have fixed next-inquiry cost, yield and opportunity laws. Relabeling successes as repeated process R&D preserves the economic program. The manuscript states this limitation directly.

### P3.5b: genuine two-generation recursion

The new theorem holds the next cohort, executor, evaluator, evidence access, rights, resource prices and ordinary alternative fixed. Qualification of \(m^+\) changes the next inquiry's cost or yield relative to the frozen \(m_0\). The simple terminal-stage formula assumes immediate evidence and zero collection lag; retained procedures remain available.

$$
W_1(m)=[\theta_1e_1(m)G_1-c_1(m)-h_1v_1]_+.
$$

Backward induction gives

$$
Q_{\rm start}-Q_{\rm skip}
=\Delta_0+\beta e_0[W_1(m^+)-W_1(m_0)].
$$

The frozen-procedure control runs the same first inquiry, cash and outcome law but withholds the new procedure's effect on the second inquiry. Its first-start advantage is \(\Delta_0\). The change in next-inquiry technology therefore causes the premium in this model.

The referee's exact witness is reproduced:

$$
\Delta_0=-1/2,\qquad W_1(m^+)=3/2,\qquad
W_1(m_0)=0,\qquad Q_{\rm start}-Q_{\rm skip}=1/4.
$$

Cash four covers both direct outlays, three and one, without counting either receipt.

### No-rescue threshold and stochastic/cash extension

A negative first margin is rescued strictly iff

$$
\beta e_0\Delta W_1>-\Delta_0.
$$

In B3 this is \(\Delta W_1>1\). Equality ties; a continuation upper bound below this threshold rules out rescue. Total two-generation dormancy also needs \(W_1(m_0)=0\); otherwise skipping now can be followed by later inquiry.

With a common public next-opportunity date \(\tau\), the exact extension is

$$
\Delta_0^{dated}
+E[\beta^\tau\{W_1(X_\tau^{start},m_Q)
-W_1(X_\tau^{skip},m_0)\}].
$$

The proof separates the procedure premium from the inherited cash/evidence-state effect. It conditions on the joint completion, qualification and cash transition; it does not replace that distribution by a mean date. Receivables may affect feasibility without being counted twice as rewards. Every branch satisfies dated cash prefixes.

If inquiry changes the next-opportunity clock or removes an intervening alternative, the paper explicitly compares full semi-Markov Bellman action values instead. A deliberately restricted illustration checks a \(9/16\) dated premium while keeping the separately priced first loss at \(1/2\).

**Author disposition submitted:** new recursive theorem, with an exact profitable first loss and a priced stopping boundary. The Bellman identity itself is not claimed as general microeconomic novelty.

## 4. Required revision 4 / B4–B5 — portable stopping, exposure and finance

### B4: arbitrary delay laws and the correct ordering

The receipt factor is now

$$
\Phi=E[\beta^TS(T)],
$$

with no-arrival paths contributing zero. A.5.6 proves the FOSD result using nonnegative CDF weights:

$$
E[g(T)]=\sum_{k\ge0}[g(k)-g(k+1)]\Pr(T\le k),
\qquad g(k)=\beta^kS(k).
$$

A later first-arrival distribution weakly lowers receipts when the same discounted survival function is nonincreasing. A rising commitment cost reinforces this. Increasing hazards with age or equal mean waiting times does not supply the required cross-state ordering.

The checker reproduces equal mean one but factors \(2/3\) versus \(1/2\), and opposite signs at \(C/H_G=3/5\). The corresponding CDFs cross.

The general candidate standalone stopping depth is

$$
\inf\{n:H_{G,n}\Phi_n\le C_n\}.
$$

A finite tail follows for bounded stakes, a positive cost floor and arrival times diverging in probability. A.5.7 proves the limit directly. It distinguishes a one-way technological sequence from all-action stopping, and successful-generation counts from attempts/calendar time. Alternative references, organizations or recursive premiums must still be defeated.

The exposure statement is explicit: fixed \(G\) concerns donor evidence improving a separate fresh recipient fleet. A single fixed job pool instead obeys \(G_n\le Nb f_n\); its stake can vanish even with immediate evidence.

### The exact witness is decomposed

| Intervention | Exact comparison |
| --- | --- |
| Opportunity cost only, fixed \(\lambda=1/2\) | \(v_{\rm op}:5\to10\), \(C:7\to12\), margins \(382/119\to-213/119\) |
| Evidence scarcity only, fixed \(C=12\) | \(\lambda:1\to1/2\), margins \(3/20\to-213/119\) |
| Combined change | \(B=s=v_{\rm op}=z\), \(f(z)=5/z\), \(z:5\to10\), margins \(103/20\to-213/119\) |

The original receipt remains exactly \(1215/119\). Its two original funded states did not change evidence intensity; that interpretive overstatement is removed.

### B5: ordinary-receipt borrowing exits the liquidity trap

With pledgeable ordinary collections, borrow one at date zero to bridge \(B_0=1\) to \(wd=2\). Repay

$$
R=(10/9)^4=10000/6561
$$

at date four. The full piecewise-linear cash path is proved feasible:

| Date/event | Spendable cash |
| --- | --- |
| Date zero after advance | \(2\) |
| Date two, warmup minimum | \(0\) |
| Date four after repayment | \(3122/6561>0\) |
| Date six before inquiry | \(16244/6561>2\) |
| Date six after paying \(c=2\) | \(3122/6561>0\) |

No successor receipt is pledged. The loan has zero NPV, \(1-\beta^4R=0\). It exits the low-cash trap while leaving the high-state economic margin \(-213/119\) unchanged under the same project/menu.

The non-pledgeable regime now has an exact institutional friction: a senior covenant bars receivable assignment and new unsecured/junior borrowing while allowing retained-cash research; no new-equity/prepayment option is offered. Merely citing Paper 1's hidden validation action is not enough to exclude this loan.

The renewal theorem retains guaranteed net refill, actual post-diversion cash prefixes, retained procedures, fresh opportunities after failure, finite-mean cycles and opportunity-specific rather than enterprise-wide expiry. It is an existence construction, not an optimal-cadence solution.

**Author disposition submitted:** portable ordinal and stopping statements, corrected witness interpretation, and an admitted financing exit.

## 5. Required revision 5 / B6–B7, B10 — identification and interfaces

### B6: common receivers, all assignments and what the interaction measures

The revised design fixes cohort 3's receiving procedure and interface, alongside executor, information, rights, evaluator, budget and initial-state distribution. Alternatively it independently crosses receiver assignment and standardizes within-receiver contrasts. This removes the \(Y_3(z,t)=zt\) compatibility-only path.

Passage is randomized after artifact production with the same announced probability during production. Null artifacts remain assigned; failures are never deleted. For positive availability probabilities,

$$
\mathcal D_3=p_1\nu_1-p_0\nu_0
=(p_1-p_0)\nu_0+p_1(\nu_1-\nu_0).
$$

This separates availability from descriptive conditional productivity. With \(p_1=3/4,p_0=1/4,\nu_1=\nu_0=1\), the interaction is \(1/2\) entirely through availability. The text does not call that higher conditional quality.

Random passage identifies each arm's available-artifact passage effect, but availability may select different producers. A causal quality claim needs a common independently assigned production opportunity plus guaranteed/common availability, or justified additional assumptions. A.1.2 supplies explicit sharp mixture-mean bounds for the always-producer stratum under monotone availability and bounded gains. When availability is zero the conditional mean remains unidentified; only its zero product-form ITT contribution is reported. Missing follow-up is not coded as a failed artifact.

Source-production costs paid before passage cancel in that contrast. Profitability requires their separate accounting and the total source-assignment effect.

### B7: no implied shared structural parameter

The Cross-Pillar Interface Table separates:

- Fluid learning clocks from discrete first-arrival distributions.
- Endogenous workload/corners from fixed opportunity-cost derivatives.
- Structural and measurement reliability from useful-record arrival and conditional qualification.
- P3.4's stationary failure reset from P3.5's cash, slot and outstanding-receivable states.
- Two pure arrangements from a priced competent joint-lab or partner menu.

For a declared IID perfect filter, useful records occur exactly on \(U\cap T\), with all additional rights/review gates satisfied there. The denominator includes every live at-risk opportunity through the successful draw. Then \(\lambda_{\rm ev}=j\); if more gates reject those records, the larger intersection must be modeled instead.

The monotonicity of

$$
F(j)=H_Gj/(1-a+aj)-C
$$

gives the sharp signed-NPV interval \([F(j_L),F(j_U)]\) over the Fréchet set. At marginals \(1/2,1/2\), the verifier reproduces \(j=1/8\mapsto-1/3\) and \(j=3/8\mapsto7/11\), with full signed bounds \([-1,1]\). Optional investment values instead lie in \([0,1]\). The harmful-release audit payoff in P3.3 remains distinct from this pre-release filter.

### B10: Robin stays at Layer 1

The Robin packet is unchanged. All 22 parameter entries remain null; two layer outcomes and a missing source-byte hash are additional unknowns. The packet supplies execution and researcher-designed sampling evidence, not successor-production lift or an economic margin.

The missing observations are now named: versioned procedure artifacts; source assignment; post-production passage into common receivers; all assigned third-cohort outcomes; complete opportunity exposure; and joined commitment, expiry, acceptance, collection, ordinary-alternative, pledgeability and refill records. The revised canonical design governs any future use of the older proposed protocol. The separate Symbotic contract cannot fill these fields.

**Author disposition submitted:** repaired estimand and sharp conditional bounds, with empirical identification explicitly pending Gate C.

## 6. Required revision 6 / B8–B9 — contribution and ownership

### B8: priority and strategic claims are narrowed

README §7 now grades only P3.1b, P3.2b and P3.3b as candidate design/model-specific contributions against their named comparators:

- Post-production passage under common receiving state and all-assigned artifact accounting.
- The mixed-interior source-workload expansion inequality.
- The declared source-versus-recipient audit crossing with sharp dependence bounds.

The remaining option, information, clock, switching, timing, funding and Bellman statements are restricted formalizations, applications or boundaries. The paper does not claim priority for learning-to-learn, routines modifying routines, active learning, improving improvers, payback before obsolescence or multigeneration controls.

P3.4 remains a two-arrangement supplied-flow comparison and a fixed-pair timing calculation. A competent external menu must be priced. P3.5 and A.COST keep fixed-rival restrictions wherever summarized. The preserved entry example gives firm-1 profit \(17/4\) at charge \(3/4\), versus \(35/4\) after rival withdrawal at charge \(5/4\), with its own entry unchanged. No fixed-rival derivative signs that equilibrium response.

P1 retains general contracting, procurement and pledgeability. P2 retains portfolio/design and fixed-deadline results. Exact proposed CANON wording appears in LANE3_HANDOFF §D; Lane 3 makes no shared-canon edit.

### B9: agent sufficiency includes binding constraints

The scope now expressly permits agent-level sufficiency with binding cash prefixes, delayed collections and scarce slots, provided the delegated objective, information, authority, rights and feasible actions faithfully encode them. A supplied physical laboratory or an equivalent turnkey contract can be sufficient. Physical embodiment alone does not require a separate firm-boundary model.

**Author disposition submitted:** contribution/ownership narrowing and a clarified sufficient delegation boundary.

## 7. Complete objection disposition and verification

Every row is an author response awaiting independent assessment, not a self-certified resolution.

| Objection | Response location | Submitted disposition |
| --- | --- | --- |
| B1 | P35.T; A.5.1–2; this §1 | Timing lemma, explicit prepaid institution, expiry and cash order |
| B2 | P35.D; A.5.3; this §2 | Primitive nonempty region, phase proof, priced adaptive/external escapes |
| B3 | P3.5a/b; A.5.8; this §3 | True technology-changing recursion and exact profitable first loss |
| B4 | P35.O/S; A.5.6–7; this §4 | FOSD, non-ordering, exposure and decomposed witnesses |
| B5 | P35.F; A.5.4–5; this §4 | Ordinary-receipt loan, explicit autarky friction, renewal boundaries |
| B6 | P3.1b; A.1.2; this §5 | Common receiver, all-assigned ITT, availability/quality distinction |
| B7 | Interface table; A.3.5; this §5 | Denominator/filter definition and sharp joint-law sign bounds |
| B8 | README §7; A.6; this §6 | Restricted contribution grades, fixed rivals, shared-canon handoff |
| B9 | README §1; A.0; this §6 | Faithful delegation can suffice with binding constraints |
| B10 | README §7; handoff §C; this §5 | Layer 1 only; 22 parameter nulls and required observations preserved |

The only numerical program executed was:

    python research/recursive_firm/verify_p35_dormancy.py

It has **172 physical lines**, imports only **fractions**, uses **Fraction for mathematical arithmetic**, and completed with exit code zero in **0.032135271000015564 seconds** under a two-second timeout. The final run followed a read-only review correction that made the frozen-control check exercise both qualification branches. It reproduces every requested referee counterexample, plus the payment/cash, primitive-action, recursive, stochastic-order, renewal, stopping and identification identities used in the revision. Mathematical proofs remain in the appendix; finite arithmetic checks do not establish universal validity or empirical truth.

The existing report's MAJOR REVISION verdict is unchanged. The required next gate action is an **independent re-review of this concrete revision**. No new research schedule or solver permission is implied.

## Addendum — minor revision of B1, B3 and B7

**Gate B: OPEN — MINOR REVISION READY FOR FINAL RE-REVIEW. Gate C remains pending.** Input main and independent re-review: **8131e74a5bda73c27060c491493fe980e8060642**, assessing **da72b0b5d92f0ecd8d06aa91b115cb332809ad83**. The referee’s lines 149–185 were read before this patch. Its verdict remains **MINOR REVISION (GATE B OPEN)**; the seven independently resolved objections **B2, B4, B5, B6, B8, B9 and B10** are preserved. Only B1, B3 and B7 are submitted for final independent re-review.

This addendum supersedes the earlier response’s current-status/checker-count wording and its reference to a “larger intersection” in §5. The original response and its 172-line verification receipt remain historical provenance; adding an acceptance condition weakly lowers the useful-record probability on the unchanged full opportunity denominator.

| Objection | Surgical correction and exact source anchor | Exact checker lines |
| --- | --- | --- |
| B1 | P35.T / A.5.1: live-only debit for cancellation, all physical-arrival debit for surviving invoices; supported one-unit shortfall. [README line 243](../research/recursive_firm/README.md#b1-contract-specific-cash-prefix); [PROOFS line 237](../research/recursive_firm/PROOFS.md#b1-contract-specific-prefix-proof) | [Lines 174–183](../research/recursive_firm/verify_p35_dormancy.py#L174-L183) |
| B3 | P3.5b / A.5.8: deterministic date one is sufficient, not necessary; exact qualifying-history equality, matched failures and full Bellman boundaries. [README line 332](../research/recursive_firm/README.md#b3-qualified-history-timing); [PROOFS line 455](../research/recursive_firm/PROOFS.md#b3-qualified-history-timing-proof) | [Lines 185–197](../research/recursive_firm/verify_p35_dormancy.py#L185-L197) |
| B7 | P3.3 → P3.5 / A.3.5 and A.5.2: additional-gate inclusion, post-gate admissible sign set and exact reversal. [README line 393](../research/recursive_firm/README.md#b7-additional-gate-monotonicity); [PROOFS line 177](../research/recursive_firm/PROOFS.md#b7-additional-gate-proof) | [Lines 199–205](../research/recursive_firm/verify_p35_dormancy.py#L199-L205) |

The B7 interface-table entry is [README line 197](../research/recursive_firm/README.md#cross-pillar-interface-table); the post-gate threshold application is [A.5.2, line 266](../research/recursive_firm/PROOFS.md#a52-threshold-algebra-and-domains). The anchors identify this patch’s source lines.

B1 checks the $1/8$ miss–expiry–physical-arrival path: spending the reserved unit produces zero under the invalid live-only test and $-1$ under the surviving-invoice test; retaining it leaves zero. B3 checks both the referee’s two-point clock and a three-point clock with failures at dates two and three, all qualification at date one, and continuation premium $1/4$. For constant positive premium and positive qualification probability, A.5.8 proves equality iff $\Pr(Q,\tau>1)=0$; matched failure continuation and correctly dated first-cohort value remain required. B7 checks the independent one-third gate, taking $3/8$ to $1/8$ across threshold $1/5$ and margin $7/11$ to $-1/3$.

**Verification:** one execution of the **208-line** checker; only fractions imported, no float literals, exit code **0**, elapsed **0.021901097 seconds** under a **2-second timeout**. The original 172 lines are retained unchanged; all new numerical checks are appended to that file. Full output:

```text
PASS P35.T/D/F/R/RD/O/S; B1-B7 counterexamples; B8 fixed-rival boundary
1215/119; 382/119 -> -213/119; first-loss recursion=1/4; loan exit verified
Exact rational identities only; zero solvers/NumPy; Gate B remains OPEN
PASS minor B1: path_probability=1/8; live_only_cash=0; physical_invoice_cash=-1; reserved_cash=0
PASS minor B3: random_clock_premium=1/4; date1_premium=1/4; failure_times=2,3
PASS minor B7: useful_probability=3/8->1/8; prepaid_margin=7/11->-1/3
```

The patch changes only the two Paper 3 texts, their Fraction verifier, this response addendum, the scoped gate record/handoff and affected manifest entries. Papers 1–2, CANON, the independent referee report and both empirical packets retain their input bytes. Zero solver runs, NumPy sweeps, historical simulation runs or new empirical estimates. Passing arithmetic and author-side review do not close Gate B.
