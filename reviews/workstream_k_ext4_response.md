# Workstream K Ext-4 — response to minor revision

**Status: MINOR REVISION READY FOR INDEPENDENT RE-REVIEW.** The author-side calculations below do not close the Workstream K audit or change any Paper 3 gate.

**Inputs.** Exact main/base: `8b951d979a64deffdf945b28a1d6cad57c2c1059`. Independent report read in full: [K1–K6, MINOR REVISION](https://github.com/amarmurray/robotics-economics/blob/46abdddae7d14555dfac664b68ebcb77d05db3bd/reviews/workstream_k_ext4_referee.md), commit `46abdddae7d14555dfac664b68ebcb77d05db3bd` on `review/ext4-workstream-k-audit`. Publication branch: `lane3/ext4-minor-rev`, with the specified base as its sole commit parent.

**Scope.** Only the [lead note](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md), [Fraction verifier](../research/workstream_k/verify_lab_operator.py), and this new response change. CANON, manifest, existing reports, canonical papers and evidence packets are untouched. Every number is an exact synthetic witness; all actual contract and operating parameters remain unidentified.

## Point-by-point response

The verifier's named K1–K5 blocks check arithmetic; its K6 line records the scope restriction. Neither output nor this response certifies independent acceptance.

| Objection | Revision and exact manuscript anchor | Verification and retained boundary |
| --- | --- | --- |
| **K1 — rising reservation price** | [K1. Identification control](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#k1-identification-control) separates accepting value $A$ from refusing value $R$, preserves the baseline minimum-rebate argument at K2, and adds the zero-peer-benefit control. | K1 verifies $A(0)=4/7$, $A(q)=1/2$, rebates $2/21$ and $1/6$, and increase $1/14$ when $b=0$. Network size alone identifies neither disagreement rents nor a causal free-riding effect. The test varies refusal-side eligibility at fixed routing and contributor payoffs. |
| **K2 — access windows and tariffs** | [K2. Access windows and license discounts](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#k2-access-windows-and-license-discounts), equation K2a, distinguishes full-profile support from guaranteed willingness. [Actors and contracts](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#actors-dated-payoffs-and-feasible-contracts) explicitly makes the cap cover all slot-linked monetary concessions and fixes ordinary license components in the baseline. | K2 verifies full-profile floors $(5/21,1/21,0,0)$ versus guarantee floors $(5/21,2/21,2/21,2/21)$ for $d=(1,2/3,4/9,0)$, threshold $d<7/12$, and gated mix $p=2/9$. Permanent gating leaves strict full-supply and joint-refusal equilibria. The standing-fee waiver gives margin $1/84$, debit $5/2$, profit $1$; a cash-rebate-only ban cannot exclude it. Strict floor implementation needs cash/ceiling slack. |
| **K3 — root selection** | [K3. Participation selection](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#k3-participation-selection) lists both strict asymmetric pure profiles beside the interior mix and compares each with exit and the pilot. | K3 verifies deviation margins $5/42,-1/42$, zero profit under $(S,R)$ and $(R,S)$, mix $p=5/6$, donor probabilities $(1,10,25)/36$, mixed profit $71/72$, and ordinary pilot $1/2$. A random designated sole donor still earns zero. The $\sigma=1/2$ mixed continuation loses $13/18$; no universal intermediate-rivalry advantage is asserted. |
| **K4 — bilateral comparator** | [K4. Bilateral pilots and four regimes](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#k4-bilateral-pilots-and-four-regimes), equation K6 and the four-regime table, explicitly prices the exclusive anchor release and an external turnkey pilot. | K4 verifies exclusive buyer value $5/8$, fee $1/2$, surplus $1/8$, lab profit $1$, and exact advantage $1/72$ over $71/72$. The interval $35/72<\phi<5/8$ gives strict superiority and buyer participation. Fixed-entitlement hybrid gains $(13/24,7/15)$ and $(11/18,47/90)$ all lie below $2/3$, even after license receipts free cash. The external facility gives supplier surplus $1/12$, debit $17/6$, lab profit $2/3$. These rights must be held by the actual grantor. Adequate rebates instead give $3/2-2(1/42)=61/42>1$ at $\sigma=1/4$; exclusivity dominance is restricted to the specified zero-rebate/discount menu. |
| **K5 — cross-paper interfaces** | [K5. Timing and rights interfaces](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#k5-timing-and-rights-interfaces) preserves separate payer cash, actual qualified-event timing, post-gate denominators and complete enforceability; it links the existing owning proofs without editing them. | K5 verifies residual cash $11/21$, the defeating post-expiry invoice prefix $-1/6$, successor increment $1$, frozen pilot profit $0$, admitted rate $1/12$ and profit $-12/13$, and hidden-effort savings $1/2$. The note states the event mass $x[a(1-x)]^t$, continuation at $t+1$, every required rights holder, Paper 1's funded implementation ownership and Ext-3's residual-assent ownership. |
| **K6 — novelty and strategic use** | [Priority, scope and possible falsification](../research/workstream_k/LAB_OPERATOR_VERTICAL_RECURSION.md#priority-scope-and-possible-falsification) adopts the referee's **narrow analytical application** grade and specifies linked contracts, refusals, access dates, eligible draws, invoice timing and the frozen-successor control. | K6's scope line makes no novelty or empirical certification. Platform subsidies, mixing and exclusion mechanisms receive no priority claim. Candidate firm comparisons are case designs only. Executed terms, useful-record rates, successor effects, actual equilibrium selection and firm profit rankings remain explicit nulls; there is no general ownership premium or estimated scaling law. |

Both minimal required revisions are covered: item 1 by K1–K2, and item 2 by K3–K4. The four regimes are conditional institutional menus, not a rivalry-only classification. Captive necessity requires the high-rivalry shared-access cell with rebates, discounts, access windows and feasible equivalent external pilots excluded. Even an equally priced external pilot earns $1/2$ and defeats captivity's necessity; excluding only cheaper facilities would be insufficient. Jointly richer rights, nonmonetary slot rewards or contract menus require reoptimization.

## Complete verifier output and execution record

One assertion-enabled execution under Python `3.12.14`:

```text
PYTHONOPTIMIZE=0 python3 -B research/workstream_k/verify_lab_operator.py
```

```text
K1 verified: zero-peer rebates 2/21 -> 1/6; increase 1/14 is not rent identification
K2 verified: access floors 5/21,1/21,0,0; d<7/12 strict; d=0 guarantee 2/21; mix 2/9; waiver profit 1
K3 verified: (S,R)/(R,S) each profit 0; mixed p=5/6 profit 71/72; pilot 1/2; sigma=1/2 mix -13/18
K4 verified: external pilot 2/3; exclusive buyer surplus 1/8; lab 1 beats 71/72 by 1/72
Four regimes verified: flat high-rivalry exit 0; rebated 43/42 or selected mixed 71/72; exclusive 1; captive 1/2
Boundary verified: adequate rebates give 61/42 > exclusive 1; captive necessity excludes access/fee/turnkey deviations
K5 verified: post-expiry prefix -1/6; frozen pilot 0; admitted-rate profit -12/13; shirking saves 1/2
K6 scope: exact synthetic contract witnesses; no empirical estimates or general ownership/novelty certification
MINOR REVISION READY FOR INDEPENDENT RE-REVIEW
```

**Exit code:** `0`. **Physical verifier LOC:** `143` (limit: fewer than `150`). **Wall time including interpreter startup:** `0.034175492` seconds (`34175492` nanoseconds; limit: less than `2` seconds). **Stderr:** empty. The sole import is `from fractions import Fraction as F`; static AST/token inspection found zero float/complex literals and no loop/comprehension nodes. All witness arithmetic uses integers and `Fraction`. Solver runs: `0`; oracle invocations: `0`; NumPy sweeps: `0`.

This record reports author-side verification only. The pending decision is an independent re-review of Workstream K, not a self-awarded pass. Publication SHA and final three-file SHA-256 values are reported after remote readback, outside the committed files, to avoid self-reference.
