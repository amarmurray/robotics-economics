# Lane 2 Wave 5 handoff · The Autonomous and Full-Stack Firm

**TRACK C + BOUNDED GATE C READY FOR SCOPED ASTRA 6.2 AUDIT**

## Source, ownership and gate status

- Exact input remote `main`: `8b951d979a64deffdf945b28a1d6cad57c2c1059`.
- Designated isolated publication branch: `lane2/p2-journal-gate-c`, based directly on that commit. Publication uses the existing supported GitHub connection. No merge or push to `main` is authorized or performed by Lane 2.
- Exclusive changed-file scope: `papers/autonomous_firm/`. Root integrates and publishes; supporting agents wrote only the two new named proof appendices. Internal author QA is not independent gate adjudication.
- P2.1–P2.5 retain the independent **PASS (GATE B CLOSED)** at [`68e6e9becf79957118f6de38521d9461a071fedf`](https://github.com/amarmurray/robotics-economics/blob/68e6e9becf79957118f6de38521d9461a071fedf/reviews/autonomous_firm_referee.md), covering the revision at `be153bc07bb23c2c4c55bc2b965bcfc1cbce9fe8`. Gate A closure is inherited.
- P2.J1–P2.J2 are **candidate extensions pending independent scoped Gate B+C**. The bounded Intuitive mapping is ready for scoped review; **Gate C remains open**. No top-journal priority or empirical parameter identification is certified.
- The version label `v1.0` records a working-paper edition only. The unchanged `GATE_A_RECORD.json` and Intuitive packet contain earlier author/preparation gate labels; the signed referee addendum governs current core status.

The [prior Lane 2 handoff](https://github.com/amarmurray/robotics-economics/blob/8b951d979a64deffdf945b28a1d6cad57c2c1059/papers/autonomous_firm/LANE2_HANDOFF.md) remains available at the exact input pin. This document replaces its pending-re-review status with the subsequent signed decision and separately records the new work.

## What changed and what remains protected

The canonical manuscript has a rewritten abstract/introduction, contribution architecture, two candidate result summaries, a complete institutional mapping with sixteen explicit nulls, literature positioning, and new proof-map entries. [P2.J1](P2_J1_SECONDARY_ACCESS.md) and [P2.J2](P2_J2_PRIVATE_LEGACY_COSTS.md) are named appendices, not parallel manuscripts. The [new claim record](P2_JOURNAL_RECORD.json) keeps inherited and pending gates separate. README navigation and this handoff are refreshed.

The entire signed analytical body from heading `3. P2.1` through the end of P2.5 is byte-identical to the base: **53,671 bytes**, SHA-256 `e9fcb911bf07b6ca2f61dc8c81decf71598b8cc999d8863a5fb9b48e24a30ee1`. Existing core `PROOFS.md`, `verify_paper2_core.py`, and `GATE_A_RECORD.json` are unchanged. Their checksums are in the Wave 5 record. Historical replication code, PDFs and ZIPs remain unchanged and unexecuted.

`research/portfolio/CANON.md`, root `artifact_manifest.json`, every existing referee report and core verifier, and all six evidence packets remain unchanged. The publication tree inherits every entry outside the seven-file allowlist from the exact base; remote tree readback is required before reporting completion. The protected Intuitive packet SHA-256 is `4495510e8541ebc87e435a7882ccefc1bd8cc5308fa9e09ed001d86407c9a486`.

## Results for the scoped reviewer

**P2.J1.** For older stock mass $M$, hardware-transfer share $h$, conditional portable-licence share $b$, reservation-premium slope $\kappa$, base total reservation $s$, and salvage depreciation $d$, define $e=hb$, $c=ds$, $S=(1-d)s$. With uniform outside values, competitive clearing on $e>0,c<1$ gives

$$p_{used}^*=\max\{(\kappa+ec)/(\kappa+e),1-Me\},\quad Q^*=1-p_{used}^*,\quad P^*=S+p_{used}^*.$$

The original first-site comparison has $\Delta=-1/8+\min(1,p_{used}^*)/4$ under permitted target reuse and $-1/8$ under denial. Routine is weakly preferred exactly when $\kappa\le hb(1-2ds)$ and $Mhb\ge1/2$. At $(s,M,h,b,d,\kappa)=(1,1,1,1,1/8,1/6)$, the endogenous net price is $1/4$, gross price $9/8$, salvage $7/8$, and site gap $-1/16$. With no equivalent route, permitted reuse restores $+1/8$; no nonexistent transaction price is fabricated.

The baseline price formula treats the focal firm as negligible. A separate commitment corollary includes a mass-one focal cohort in demand and uses a fixed licence fee $\tau=1/8$. For mean first-report probability $q$, uncovered focal demand is $m_F(q)=(1-q)/2$; licensed-market clearing gives $u(q)=(6-q)/14$, $Q(q)=(15-6q)/14$. Every feasible site mixture has $u<1/2$. Without binding commitment, strictly positive late licence receipts induce opening and all operators choose routine. Binding restriction induces unusual. Aggregate OEM commitment gain is $w/4-27/224-K_0$; it is $15/224$ at $w=1,K_0=1/16$, and $-137/672$ at $K_0=1/3$.

The reviewer should challenge the exact access equivalence, nonassignability of the focal direct relationship, committed own-machine service, feasible relicensing/subcontracting alternatives, public fixed tariff, rights authority and commitment instrument. Prices of initial hardware, durability, entry and the inherited fleet are not jointly endogenized. The first-site shift is not a welfare claim. Coase/Bulow/Waldman remain the relevant prior art.

**P2.J2.** With low private moving cost $c_L$, high cost $c_H$, low-type probability $q$, and fully captured known retirement gain $B^J$, any IC/IR menu has $x_L\ge x_H$. Minimum transfers are $t_H=c_Hx_H$ and $t_L=c_Lx_L+(c_H-c_L)x_H$. High-type clearance begins at $\overline B^J=c_H+q(c_H-c_L)/(1-q)$. The open region $c_H<B^J<\overline B^J$ gives privately optimal high-type exclusion even though pooling is feasible and profitable. Lost release surplus is $(1-q)(B^J-c_H)$.

At $(c_L,c_H,q,B^J)=(1,2,3/4,3)$, screening earns $3/2$, pooling earns 1, and lost surplus is $1/4$. Changing $q$ to $1/4$ clears both types at the same real surplus. The boundary $B^J=5$ supports a high-type lottery; $B^J=6$ strictly clears both. The proof includes signed expected payments, no-release transfers, lotteries, all participation constraints, strict-offer robustness, complete-information clearance and profitable renegotiation if another offer is possible.

The reviewer should distinguish profitable exclusion under sponsor offer power and deadline commitment from impossibility of efficient bargaining. The model has no funding constraint or transfer ban and does not invoke Myerson–Satterthwaite's two-sided private-information impossibility. It uses established screening logic and leaves costs, type probabilities and the actual protocol unestimated.

**Bounded Gate C.** Manuscript §9 maps the fixed Intuitive packet to billing units, configuration compatibility, migration opportunities and potential resale. The full set of sixteen `unidentified_parameters.<key>.value` fields remains `null`, with a reason/required observation for each in the manuscript and packet. In particular, margins, reservation values, cross-vintage transfer yields and equivalent secondary-access cost are not replaced with synthetic values. Q4 model counts and lease counts are not a model-by-tariff cross-tab. A procedure-based lease is outside the hourly-only speed calculation. Symbotic and Robin are cross-referenced only for their separate permission and physical-sampling objects.

## Exact proposed CANON.md deltas for Lane 4

These are proposals against `research/portfolio/CANON.md` at the input SHA. **Do not alter existing P2.1–P2.5 result rows, signed referee limits or core proof ownership.** No shared file is edited by this lane. Links in the fenced blocks are relative to the canon directory.

### 1. Manuscript register and Paper 2 status paragraph

Replace only the Lane 2 row under `Exactly three active manuscripts` with:

~~~markdown
| 2 | [The Autonomous and Full-Stack Firm](../../papers/autonomous_firm/The_Production_of_Capability.md) | **P2.1–P2.5: GATE A CLOSED / PASS (GATE B CLOSED — 68e6e9b)**. **P2.J1–P2.J2: PENDING INDEPENDENT SCOPED GATE B+C**. **Bounded Intuitive evidence ready for scoped Gate C review; Gate C OPEN.** | Signed timing, learning, release, vintage and portfolio core; candidate competitive secondary access, rights commitment and private-cost legacy screening. |
~~~

Append to the existing `**Paper 2.**` paragraph:

~~~markdown
Wave 5 preserves the signed analytical core and its verifier. The [candidate extensions and institutional mapping](../../papers/autonomous_firm/The_Production_of_Capability.md#p2-journal) are ready for independent scoped review; their gates are not closed. The [Wave 5 record](../../papers/autonomous_firm/P2_JOURNAL_RECORD.json) distinguishes this pending scope from the inherited pass. The working-paper v1.0 label carries no epistemic verdict.
~~~

### 2. Candidate table beside the five signed results

Immediately before `### Limits of the independent Paper 2 pass`, insert:

~~~markdown
### Paper 2 Wave 5 candidates — pending scoped audit

| Candidate | Canonical destination | Boundary |
|---|---|---|
| P2.J1 | [Market and first-site result](../../papers/autonomous_firm/The_Production_of_Capability.md#p2-j1) · [Proof](../../papers/autonomous_firm/P2_J1_SECONDARY_ACCESS.md) | Competitive secondary price with specified vintage supply and rights portability; no-trade prices undefined. Aggregate commitment corollary reprices focal demand at a fixed licence tariff. Own-machine marketability, relicensing, commitment, fixed primary prices and inherited stock remain explicit. |
| P2.J2 | [Private-cost release result](../../papers/autonomous_firm/The_Production_of_Capability.md#p2-j2) · [Proof](../../papers/autonomous_firm/P2_J2_PRIVATE_LEGACY_COSTS.md) | Sponsor-optimal exclusion with private migration cost, full financing and a binding final offer. Efficient buyout remains feasible. Different bargaining or effective renegotiation can clear it. |

These new candidates do not inherit the P2.1–P2.5 referee verdict. No author verification closes their Gate B or the bounded institutional mapping's Gate C.
~~~

### 3. Notation

Append beneath the existing Paper 2 local-translation paragraph under `One shared notation table`:

~~~markdown
P2.J1 uses $p^{used},P^{used},S^{salv},s^{reserve},d^{salv},\kappa^{supply}$ for net access price, gross price, terminal salvage, base reservation, salvage-loss fraction and the supply-premium slope. $h^{hw},b^{lic},e^{elig}=h^{hw}b^{lic},M^{used}$ distinguish physical transfer, conditional licence portability, equivalent share and stock mass. In its aggregate corollary, $q^{rep},m_F^{access},u^{lic},\tau^{lic},K_0^{commit}$ are mean timely-report probability, uncovered focal demand, all-in access price, fixed royalty and commitment cost. P2.J2's $B^J$ is $B^{ret}$, not cash; $q^{low}$ is the probability of low moving cost, distinct from P2.1's service speed and P2.J1's report probability. $x_i^{mig},t_i^{buyout}$ are migration probabilities and expected transfers. All monetary comparisons retain the named payer and program denominator.
~~~

### 4. Prior-art positioning

Append these rows to `Unified prior-art positioning`, respecting that table's columns:

~~~markdown
| P2.J1: durable-goods commitment / resale / obsolescence | Coase (1972), Bulow (1982), Waldman (1993) already make future supply, secondary markets and vintage substitution consequential. | Candidate implication: equivalent hardware-plus-rights access changes the first paid deployment; a fixed-fee aggregate relicensing game distinguishes binding from revocable restrictions. | Primary prices, durability and entry remain fixed; novelty and empirical relevance await scoped review. |
| P2.J2: information rents and release | Baron–Myerson (1982) supplies established screening logic; Myerson–Satterthwaite (1983) has a different two-sided private-information environment. | Candidate application: the final configuration's release gain under a fully funded sponsor's private-cost menu. | Efficient pooling is feasible; commitment, offer power and the operational shared-check premise need evidence. |
~~~

### 5. Reproduction ownership

After the P2.5 row under `Reproduction ownership and completeness`, insert:

~~~markdown
| P2.J1 (candidate) | [New proof appendix](../../papers/autonomous_firm/P2_J1_SECONDARY_ACCESS.md), `check_j1` in [journal verifier](../../papers/autonomous_firm/verify_p2_journal.py) | Exact competitive clearing, gross/net salvage accounting, primitive sign cutoffs, no-equivalent-market boundaries and aggregate commitment/waiver witnesses. No finite-game solver or parameter sweep. |
| P2.J2 (candidate) | [New proof appendix](../../papers/autonomous_firm/P2_J2_PRIVATE_LEGACY_COSTS.md), `check_j2` in [journal verifier](../../papers/autonomous_firm/verify_p2_journal.py) | Exact IC/IR, rent coefficient, exclusion and clearing regions, feasible efficient buyouts, strict offers and boundary lotteries. Universal regions rest on the analytical proof. |
~~~

### 6. Institutional mapping and next action

Replace only the `**Intuitive Surgical installed base ...**` paragraph under `Lane 4 empirical evidence` with:

~~~markdown
**Intuitive Surgical installed base (P2.1, P2.3, P2.4; bounded mapping also disciplines candidate P2.J1–P2.J2).** The [Paper 2 institutional section](../../papers/autonomous_firm/The_Production_of_Capability.md#p2-gatec) maps billing units, component compatibility, trade-in/upgrade options and potential resale. All sixteen explicit parameter nulls in the [unchanged packet](../evidence/installed_base_intuitive_surgical.json) remain unidentified, including margins, reservation values, cross-vintage transfer yield and equivalent secondary-access cost. No private-cost distribution, last-customer veto, equilibrium price or causal first-site effect is inferred. This mapping is ready for independent scoped Gate C review; Gate C remains open.
~~~

Replace item 2 under `Next work and gate discipline` with:

~~~markdown
2. For P2, independently audit P2.J1–P2.J2 and the bounded Intuitive mapping at the Wave 5 publication SHA. Preserve the signed core. Challenge market clearing and own-machine opportunity costs, the rights instrument and later relicensing, all screening IC/IR and renegotiation boundaries, and every explicit empirical null. Price an actual alternative before claiming a matched economic effect.
~~~

The root manifest is unchanged. After authorized integration, Lane 4 can update the three changed file hashes and add the four new files from the digest table and publishing commit message. Preserve the existing core and evidence hashes and keep all new gate statuses pending until the independent reviewer rules.

## Verification actually performed

Commands, from the repository root:

~~~bash
python3 -I -B papers/autonomous_firm/verify_paper2_core.py
python3 -I -B papers/autonomous_firm/verify_p2_journal.py
~~~

Assertions were enabled. Python subprocess wall times below include interpreter startup, measured with integer nanoseconds and a two-second timeout.

| Verifier | Physical LOC | Exit | Final wall time (ns) |
|---|---:|---:|---:|
| `verify_paper2_core.py` (unchanged) | 197 | 0 | 35768685 |
| `verify_p2_journal.py` (new) | 135 | 0 | 33625993 |

~~~text
PASS: exact Paper 2 witnesses B1–B10
PASS: P2.J1 resale clearing, access cutoffs and conditional OEM policy
PASS: P2.J2 IC/IR, private-cost exclusion, clearance and boundary lotteries
Scope: exact synthetic witnesses; independent scoped Gate B+C remains pending
~~~

The core ran once. The initial 117-line journal verifier passed, then the final 135-line version passed after adding the aggregate commitment checks. Those are the only mathematical executions. The final script imports only `fractions.Fraction`; AST inspection finds zero float literals. **Solver runs: 0. Oracle invocations: 0. NumPy runs: 0. Historical replication runs: 0.** No blanket test suite or sweep was launched.

Additional static checks compare the preserved core bytes, protected file hashes, the sixteen exact null paths, local manuscript/proof anchors, and the publication allowlist. They verify integrity and presentation, not economic novelty or empirical identification.

## Changed/added file digests and LOC

All paths are under `papers/autonomous_firm/`; SHA-256 covers final raw UTF-8 bytes. Physical LOC includes comments, blank lines and prose. These six entries are final before this handoff is serialized:

| File | Physical LOC | SHA-256 |
|---|---:|---|
| `The_Production_of_Capability.md` | 798 | `fd1252c1ffd5df92e120b4c2a3aa98759a776618f688f5911f217c6510660a92` |
| `README.md` | 80 | `5107b283a001b8777ef4fa39f87bd81b5b12a6c845c71c906be6f73cef8dae35` |
| `P2_J1_SECONDARY_ACCESS.md` | 137 | `ce4ca90187afb02e7eff1693ae44d8b5dd0a356a8a2321afb4681794f40728dc` |
| `P2_J2_PRIVATE_LEGACY_COSTS.md` | 124 | `938bd88f7c172fe43392799b44b210b691ca5e93985d9ea5610691584356ff11` |
| `P2_JOURNAL_RECORD.json` | 208 | `6641f2c590126b1270aada1a2425f0b3530a9f18fd87fc1983860da7ba623e15` |
| `verify_p2_journal.py` | 135 | `43fd11b448b2c7ce599ca431ed9493538cb9c0e78affa3b8cfab1cac30f3c156` |

`LANE2_HANDOFF.md` is the seventh changed file. Its raw SHA-256 cannot be embedded in itself without circularity. **The publishing commit message records all seven final digests and LOC, including this handoff**; the user-facing completion also reports them. Retrieve that message at the published branch head, then hash the files independently. The observed publication commit SHA and remote readback receipt are kept outside the research files for the same reason.

## Blocker and next owner

There is no mathematical execution or repository-access blocker known at preparation. The remaining scientific decision belongs to the independent scoped Astra 6.2 reviewer: P2.J1–P2.J2 and the bounded institutional mapping are candidates awaiting adjudication. The branch is the complete reviewable deliverable. No Wave 5 merge to `main` is performed by this lane.
