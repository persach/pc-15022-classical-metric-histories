# PC-15022 · How phase and contrast became separate tests

**Could a classical field with memory match both directed phases and still leave a strong entanglement signal?** The local model at 148, 549 and 634 matches both phase curves while losing most of the contrast. The study also proves two conditional bounds. G limits the entanglement witness at one setting. E limits the contrast at a delayed setting. Using E to constrain the synchronous witness requires a separate bound on the increase in contrast. Whether every relevant classical metric admits a complete record with the required phase restrictions remains open.

For the shortest route, start with the choice of a second delay at **64–73**, the four-branch argument at **102–105**, and the failed check at **115–122**. Then read **260**, **560** and **723**. These show why the delayed test can stand alone, how the revision accounts for errors, and what the second reviewer questioned before seeing the programs.

## How to find the evidence

All bare event numbers are global, one-based `seq` values in [session.jsonl](trace/session.jsonl). Each identifies a retained message, call or result. In a pair such as **115/116**, the first number is the call and the second its returned text. A range includes both ends. The run numbers below are one-based positions in [RUNS.json](trace/RUNS.json). The three-digit idea numbers refer to a separate register used to cross-check the history. Some were assigned later. The timestamps describe recorded actions. They cannot fix the instant when an idea first occurred.

| Stage and role | Global seq | Day in December 2026 | UTC, first to last | Export label | Events | Tool pairs | Runs | Nonzero exits |
|---|---:|---:|---|---|---:|---:|---:|---:|
| R1 · derivation | 1–234 | 29 | 19:14:57–19:38:10 | GPT-6.3 Astra (Max) | 234 | 107 | 14 | 3 |
| REV1 · first review | 235–411 | 29 | 20:02:49–20:30:53 | Sol (Max) | 177 | 84 | 13 | 0 |
| RC1 · author revision | 412–698 | 29 | 21:06:41–21:27:21 | GPT-6.3 Astra (Max) | 287 | 134 | 22 | 1 |
| REV2 · review of RC1 | 699–835 | 30 | 07:55:22–08:18:06 | Sol (Max) | 137 | 64 | 12 | 0 |

The model labels come from the four local exports as recorded in [SESSIONS.json](trace/SESSIONS.json). No per-event model field confirms the settings. See 254–256, 440, 732 and 835 for the distinction between the requested configuration and the environment information available. The two reviews took place in separate sessions. Both were internal AI reviews. RC1 records the author's response to REV1.

**Reading the observables.** After the two registers return, each of the four complex edges is four times a single-bit coherence of the unconditional output. Both remote outcome weights are retained. H is half the sum of their magnitudes. W sums the absolute values of the two correlations `Y_A Z_B` and `Z_A Y_B` on fixed axes. W ≤ H, and W > 1 witnesses entanglement for the stated local algebras. The directed shifts R_A and R_B are differences of edge arguments within each direction. Δ is the distance of their sum to a multiple of 2π. All four mean edges must be nonzero to use Δ. A phase taken after averaging can differ from every conditional phase. See 130–135, 553 and 808.

## R1 · Why the delay matters

**What was already there (9–31).** According to the handoff and the early note reproduced at 14 and 16, ChatGPT suggested comparing phase and contrast with memory in the broader PC-4 problem. Card 001 predates the user's confirmation. The user chose PC-15022, brought the earlier work and arranged the four sessions. The planning chat itself is absent. The recoil geometry came from PCR-3112. The author's prior PC-2474 supplied the conserved cycle, the synchronous calculation and the radiation bound. See 17–24, the rerun at 25/26 and the interpretation at 31. The check of PCR-4375 at 29/30 concerns examples for a separate spectator condition. The history bounds have their own proofs. PC-2474’s duration threshold is outside their scope.

**Which data to use (31, 46–73).** R1 chose to measure the two directed phases directly. At 46 and 49 the same Gaussian record both distinguishes branches and supplies a random phase (002). At 51–52 the first candidate bound W ≤ √2 assumes that changing the remote bit preserves the direction of each nonzero conditional coherence (003). At 64–65 R1 proposes a second setting (004). With simultaneous launches the two phases are close to π, so their sum is nearly indistinguishable from zero modulo a full turn. Moving one entire program by half the hold time, s⋆ = T/2, puts the sum near π. At 69, 71 and 73 the four conditional edges are projected onto their mean directions. The positive cosines form a two-by-two matrix between even and odd vertices (005). Its operator norm is at most the golden ratio φ when an entry vanishes. The all-acute case needs the numerical inequality below.

**Which positivity to use (92–109, 130–144).** Follow 92–93 for the joint-flip coherence and three-vertex minors (006 v1), then 99–100 for a small-source extension (002 v2). At 102–105 R1 removes the extra scaling assumption from the witness bound. Given the Gaussian kernel assumptions, positivity on the four actual branches suffices to prove W ≤ 1 (006 v2). Complementing both bits isolates an odd block. For directional losses u and v and the alternating phase q, its determinant gives sin²(q/2) ≤ sinh(u) sinh(v). Convexity and Cauchy–Schwarz separate the conditional loss from the information and phase noise. At 139 the two shifts contain opposite signs of q and the same sign of χ. An unknown joint phase χ would survive conditioning on the metric. G sets it to zero modulo 2π in the full conditional kernel. A separate stability estimate concerns a fixed defect. Scaling the sources still matters for a stronger phase estimate. At 144 the single-setting √2 argument uses compatibility with the double-flip coherence. The delayed test E uses the four single-flip edges.

**A failed certificate (111–126).** Code at 113 demanded 2.545 < 2.5. Run 6 at 115/116 failed at 19:25:13 UTC. The diagnosis at 117 and patch at 119/120 keep 509/200 and compare it with 13/5, then prove 13/5 < φ² by squaring. Run 7 passes at 121/122, 19:25:24. Follow the certificate into 123–126 and the rerun at 180/181. The wider phase interval reported at 123 is (1.56768, 1.63513) rad at T/2. These are arithmetic checks. The projection argument is in the text.

**What matching a phase can miss (135, 148–155).** The delayed calculation uses the retarded overlap at s−d. In the effective example a local meter reads each program amplitude once. The stored value multiplies the full conserved template, including the actuator, for the whole cycle. Both phases track the scan while averaging reduces contrast. A separate joint meter can give an entangled output within the algebraic class G. This control shows why G bounds one witness without guaranteeing separability. The joint readout would itself need a physical justification. The manuscript construction at 148 precedes the summary and card 007 at 152–155.

**Sources and archive checks.** Compare search attempts and errors at 33–36 and 74–81 with targeted source access at 40–43, 47–48, 56–63 and 82–91, the author's reading notes at 54, 71 and 95, and attribution at 163–176. The first lookup fails in the response parser at 34. A later direct read at 43 records a separate HTTP 404 for the thread. The searches establish no priority. Comparisons at 184–187 also distinguish the failing code from the saved corrected code. Two later failures concern packaging. A link check catches the math expression (s−d) at 205/206, followed by 210. A filename comparison still includes the JSON extension at 212/213. Comparing stems at 216 leads to 218/219. See 222–230 for the chronology, archive and final check, then 234 for the conclusion.

## REV1 · Trying to remove assumptions

The user's model choice at 254, acknowledged at 256, supersedes the recommendation visible at 243. By 249–253 the reviewer has seen the question and proof. The first reconstruction at 260/261 carries the clock reading from 258/259 (20:04:07), was written at 20:04:38 and saved at 262/263 before the additional material at 264–269. This gives a separate first reading with a known order of exposure.

| Local REV1 card → later register | Evidence | What the check separates |
|---|---|---|
| 001 → 008 | 260, 347 | Mixing with the input at the second setting gives H = √2 there and H = 2 at synchrony despite zero circular defect per record. Transfer needs its own gain bound. |
| 002 → 009 | 260, 352 | A pure state with one empty vertex attains W = √2 with free populations. Fixed diagonals are a separate question. |
| 003 → 010 | 272–273, 345 | For intermediate delays each ramp overlaps a plateau. The dF′ term cancels the distance in the overlap length and F″ vanishes. One static ramp integral remains for both directions. |
| 004 → 011 | 300, 347 | A nonlinear phase from a joint Gaussian meter yields Δ = π and H² > 1.051677643508. Affine response matters. This is an algebraic control. |
| 005 → 012 | 307, 347 | At u = v = 1/2 and q = π/3 both four-branch blocks are positive while the small-source bound fails. |

**Two kinds of computation.** Runs 16–18 at 286–291 repeat the three supplied programs. The byte comparison is at 323–326 with a later tail at 354/355. The reviewer's separate implementation is at 309. Run 20 at 311/312, 20:10:08, uses 4096 monotone panels with directed rational rounding. Each phase lies in [1.598998067036, 1.599013399069] rad at T/2. The sum exceeds π, so the distance to a full turn lies in [3.085158509043, 3.085189173107]. The original wider enclosure already suffices. The 16,000-point search and floating-point matrix tests illustrate the analytical arguments. The rational enclosures certify the numerical bounds. Card updates follow at 327. At 372 the reviewer corrects the angle diagnostic and interval formatting. In the rerun at 374/375, starting at 20:27:18, two undefined angles printed as `-0.0` in 312 become `null`. The enclosures stand. The later output is selected at 376.

**Review delivered.** See 317–322 for search versus article access, 331–341 for targeted reading and access failures, and 352 for the comparisons. The historical status checks at 294/295, 315/316 and 360–363 concern the problem and the prior entry #4375. The draft write fails at 343/344 and succeeds at 345/346. Read 347, 352, the verdict at 364 and the clarification at 382–385 for the requested changes to G, E, error accounting and the model. REV1 recommends a conditional partial submission after the clarifications. A second script-writing failure at 393/394 is repaired at 395/396. The return checks at 399–408 and summary at 411 close the review.

## RC1 · What changed after review

The revision mandate is at 412 and 420. The input checks at 423–426 precede the mapping at 431–433, the R1 and REV1 readings at 445–453 and 468–478, and a ChatGPT editorial memo read at 480. That memo also flags a shorthand equality in 411. The decimal 1.7071 is a conservative ceiling for the transferred bound. The equality sign in 411 does not report a measurement. The four baseline replays at 497–504 use the comparison procedure visible at 490. See 506 for their individual results. The review baseline is the corrected output from 375.

| Question from REV1 | Revision evidence | Consequence |
|---|---|---|
| What exactly is Gaussian? | 545 (002 v3), 553, 555, 559 | G requires positivity on four branches, affine branch means, common covariance for the full record and kernel (9) with fixed coefficients. The requirement χ = 0 modulo 2π applies to the whole conditional action including backreaction. It gives W ≤ 1 at each setting, with q allowed. The weaker edge test (16) allows four different constant moduli with one affine phase response per direction. With all four average edges present it gives H ≤ 1 at Δ − δ₀ ≥ 4 log 2 under its phase rule. |
| Which records count? | 547 (005 v2), 560, 632 | E uses the actual law for the delayed two-register plus input, including all flags. A missing conditional edge is allowed. A zero mean edge leaves the angle undefined. On records of probability at least 1−p, at least one conditional edge vanishes or the circular size of the conditional shift sum is at most δ₀. Here φ = (1+√5)/2. For Δ − δ₀ ≥ 2.9 the direct bound is H(s⋆) ≤ (1−p)φ + 2p. |
| When can E bound W at zero? | 560, 567, 569 | With total mismatch ≤ 0.04 rad per direction, defect ≤ 0.02 and p ≤ 0.1, H(s⋆) ≤ 0.9φ + 0.2 < 1.6571. Only with a separate gain bound H(0) − H(s⋆) ≤ 0.05 for the same protocol does W(0) ≤ 0.9φ + 0.25 < 1.7071 follow. R1 printed the fraction but asserted only < 1.708. RC1 checks both rounded ceilings exactly. |
| How can the tolerances hold together? | 511, 515–516 (013), 560, 638 | Two distances of 0.005 to a common estimate give a total edge disk of 0.01. A rotation of 0.005 rad plus 0.005 for other errors can fit one correlator allowance. A measured gain ≤ 0.01 plus two contrast errors ≤ 0.02 gives a true gain ≤ 0.05. The disk is sufficient. Direct angle certification is also possible. |
| What does the local example realize? | 549 (007 v2), 562–566, 634, 638 | One pair of unit-variance meters reproduces both directed phase curves in an effective linear instrument for prescribed conserved programs. Even dropping self noise gives H(0) < 0.012851 and H(s⋆) < 0.491522. The weak-field control is probabilistic. The joint entangling meter is a separate mathematical control. |

The edits prepared at 553, 555 and 560 are applied together at 562/563. The proof and all five examples from REV1 are tied together by 571, the appendix sections A1 through A5, and the change list at 644. The appendix label A1 there is unrelated to the present technical edit. The shorter statement at 590 focuses on G, the example and the reference (594). At 592 the wider comparison uses the full conserved cycle, the radiative vacuum, factorized local returns of modulus at least 0.9 and independent axis calibration. This gives W(0) > 1.799 and H(s⋆) > 1.799. See 495, 540, 544 and 605 for how RC1 separates targeted readings from abstracts and a delayed measurement from a shift of the entire launch program. At 544 the location of (138) is corrected to the preceding subsection, with numerical discussion in §IV.3. The account at 610 is retrospective.

**Archive checks.** The programs with stronger assertions at 567/568 reproduce the earlier output bytes at 576–581. The combined output is assembled at 582/583. Widening each side of each comparison by 0.02 leaves separate theoretical margins above 0.05196 for W and 0.10289 for delayed H (560, 594–596). Adding those margins would mix observables. The link parser again treats (s−d) as a filename at 621/622. Filtering math before link extraction at 623/624 leads to 625/626 and a further pass after edits at 642/643. The input check at 651/652 and receipt table at 655–659 precede packaging at 664/665. The extracted copy is checked at 667–678. Updating the two reports at 685–688 leaves the scientific archive byte-identical across builds at 692–695. Record 698 closes the author check.

## REV2 · What the second reviewer could test independently

**The first assessment has a time and a digest.** The order requested at 699 and 707 is visible at 714–719. At 715 the timing paragraph sits inside the display for (3). The appendix already credits REV1 and gives numerical bounds. The review therefore had prior information. The follow-up read at 718/719 covers the gap in 717. The clock at 721/722 reads 07:57:39. The actual write of FIRST and the first four-flag construction is at 723/724, 07:58:38. A snapshot follows at 725/726 and the file digest at 727/728, 07:58:45. The audit questions and source list follow at 729/730. The supplied programs and reference files enter the reading sequence at 750–757, after both new computations were saved at 748/749.

**An independent integral.** Question Q2 in 723 proposes even spatial moments. At 734–739 the reviewer keeps the physical kernel, constants and middle-interval reduction of Appendix A3. The new calculation expands the kernel in even powers and integrates the ramp polynomial exactly. See 808 for the geometric bound on the remainder after index 18, starting at index 19 with a ratio bound of 3/5. Run 53, **738/739 at 08:00:52**, encloses each half-delay phase in **[1.599005733052380983, 1.599005733052380984] rad**. This sits inside the REV1 interval. Even the wider phase bound leaves Δ − δ₀ above 2.90977 after allowances. The numerical phase comparison is confined to the stated settings. The scan-wide phase claim rests on the formula for the response. The label 016 was assigned retrospectively from Q2, the code, output and report.

**Two observations that stayed in the review.** The four equally weighted flags proposed at 723 attain W = √2 on common axes with a uniform *unconditional* diagonal. Conditional zeros are allowed. The diagonal operators in the construction establish completeness. Run 54, **742/743 at 08:01:46**, uses binary64 matrices to check it, alongside the contrast example, the parity blocks, the joint meter and 2,700 Gaussian trials. See 740 and 746 for the program and the updated note (REV2 001 → 014 v1/v2). The further observation at 789/790 (REV2 002 → 015) is analytical. The delayed mixture in Appendix A1 has a partial-transpose eigenvalue of −1/4 despite satisfying E with p = δ₀ = 0 and Δ = π. Thus E allows entangled outputs even in the regime where its angular test applies. These constructions make no claim to a physical implementation using a classical metric.

**Five replays and a return to the questions.** The five outputs at 758–767 report byte equality to the respective references with one unchanged FIRST digest. At 797/798 the reviewer also checks the two embedded JSON streams of 1,133 and 1,653 bytes, seven exact fields from the earlier gate calculation, and the nesting of the two phase and distance intervals. The replay of the entire prior calculation includes diagnostics beyond the dependency used here.

The report at **808** returns to Q1–Q6. It derives the phase sign directly, notes an ordering issue in an intermediate formula of PCR-3112, checks loss and normalization in G, the treatment of zeros and exceptions in E, the minors in §6 and the allowed interventions in §7.1. The source work at 769–786 and 791–795 includes failed page and JSON requests, a pinned public snapshot, searches with no match, abstracts and targeted sections. The review distinguishes movement of a whole source cycle from a delayed measurement. Its priority assessment extends only to the material it says it examined.

The verdict at **810** asks for two edits. Move the timing prose outside (3). Specify χ = 0 modulo 2π in the full conditional kernel while allowing q, and require shift-invariant factorized returns in the short statement. The proposed wording at 814 clarifies that the directed shifts are measured on the unconditional output. Follow 817–826 for the file checks and last input verification, 829–834 for packing and checking the return including FIRST, and 835 for the recommendation. That recommendation concerns a conditional partial result. Neither general causal classical metrics nor the wider PC-4 problem were settled.

## What came later

The separate development account places the ChatGPT edit **RC1.1 on 30 December 2026 UTC, after REV2**. The exact time is unavailable. It reports moving the timing paragraph, adopting the clarified short result and updating review and prior-work status. It keeps the RC1 programs, scientific outputs and appendix. The balanced example, the negative partial-transpose observation and the tighter moment enclosure remain REV2 material. REV2 reviewed RC1. The four sessions contain no fresh review of RC1.1.

The handoff and early notes date the planning discussion only to the day. The later technical A1 work prepared this filtered history and checked its provenance. The stream contains no added events for the planning discussion, RC1.1 or A1. No scientific program was rerun for this guide.

## Coverage and gaps

**`complete=false`.** There are 835 timestamped events, including five user messages, 52 assistant messages and 389 call/result pairs. Only 61 pairs carry run receipts. The four nonzero exits in that subset are preserved. Other failures remain in ordinary tool results, including the response parsing error at 34, the collation error at 202, the two script errors at 344 and 394 and the unavailable file search utility at 249 and 751. A successful outer call can still contain a failed operation.

- [SESSIONS.json](trace/SESSIONS.json) uses local indices for masks and shortening. Add 0, 234, 411 or 698 respectively. The 277 marked events include masks that cover only an identifier. All 27 original flags remain. Four of them are literal logger warnings in source listings at 24, 281, 494 and 802. Six other outputs show original application cuts at 251, 265, 367, 437, 717 and 770. Subsequent reads sometimes cover part of the gap.
- The other 17 original flags correspond to the 2,048-byte limit per stream in the logger. The run index identifies these. Only PC-2474 among these clipped streams has a complete file here. For several other previews there are later extracts, for example 187, 229, 355, 363, 533, 628 and 659. They remain separate events. The warnings in runs 3 and 5 coexist with exit 0.
- Long outside texts and code, copied forms, private context and identifiers were masked. Examples include the earlier proofs at 20–24, 484–490 and 770–772 and the code listings at 755. Some responses show only metadata. A source hit or title alone establishes neither reading depth nor priority. Use the contemporary accounts at 95, 176, 341, 352, 605 and 808 to see what the participants say they used. Several URLs, regular expressions and job handles are incomplete after filtering.
- No detector can establish complete anonymity. Timestamps, scientific details and references to prior work make linkage possible. This record supports a review of the development and its limits. Experimental implementation, statistical coverage of finite data and the universal physical hypotheses remain open.

## Run index

Use the dates in the stage table. Start and end are the UTC fields of each [run record](trace/RUNS.json). A single time means both fields have the same second. The pair points to the global call and result. The receipt digest in the returned text identifies the run. The separate stdout and stderr digests identify its streams. Compare the receipt, then the stream size and hash.

**Reading the last column.** A link supplies the full stdout matched by length and SHA-256 for that specific run. There are 23 such links to seven distinct files. A dash means no separate stream file. “Empty” means zero stdout bytes, even if a traceback appears on stderr. “Clipped” denotes a logger preview cut. A clipped preview with no link has no attached full stream. The broader `preview_shortened` flag is true for 42 results because it also reflects redaction of the surrounding message. No separate stderr files are attached. A digest alone cannot recover a missing stream.

Run 20's first matrix output survives in 312. The attached file for run 24 has a different digest despite the same byte count. The four PC-2474 calls each have their own matching digest for the shared 43,091-byte file. Its `gate.exact` fields are the numerical dependency here. The other diagnostics document what ran.

The stage notes contain 13, 12, 21 and 12 receipt hashes. Runs 14, 27 and 49 add the later archive checks. For run 23 the directory timestamp falls one second before the recorded start. The logger at 281 creates the directory before recording start. For run 34 the process starts at 518/519. Its receipt appears in the poll at 522/523, 21:10:10 UTC, after the process has ended. The table follows the receipt mapping.

### R1 · 29 December 2026

| Run | Pair | UTC | Purpose or outcome | Exit | Stdout |
|---:|---|---|---|---:|---|
| 1 | 25/26 | 19:15:36–19:15:37 | PC-2474 gate and other diagnostics | 0 | Clipped · [pc2474.json](trace/outputs/pc2474.json) |
| 2 | 29/30 | 19:15:42 | PCR-4375 examples | 0 | [pcr4375.txt](trace/outputs/pcr4375.txt) |
| 3 | 40/41 | 19:16:30–19:16:37 | First paper batch, font warnings | 0 | Clipped |
| 4 | 42/43 | 19:16:41–19:17:05 | Problem record, thread error and issue search | 0 | Clipped |
| 5 | 82/83 | 19:20:33–19:20:46 | Second paper batch, font warnings | 0 | Clipped |
| 6 | 115/116 | 19:25:13 | First certificate, false inequality | 1 | Empty |
| 7 | 121/122 | 19:25:24 | Corrected rational certificate | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 8 | 161/162 | 19:31:29–19:31:37 | Further paper checks | 0 | Clipped |
| 9 | 180/181 | 19:33:40 | Certificate repeated | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 10 | 184/185 | 19:34:08 | Source and version comparisons | 0 | Clipped |
| 11 | 205/206 | 19:36:48 | Link check reads math as a path | 1 | — |
| 12 | 212/213 | 19:37:05 | Version suffix mismatch | 1 | Empty |
| 13 | 218/219 | 19:37:18 | File and chronology check passes | 0 | — |
| 14 | 226/227 | 19:37:45 | Return archive check | 0 | Clipped |

### REV1 · 29 December 2026

| Run | Pair | UTC | Purpose or outcome | Exit | Stdout |
|---:|---|---|---|---:|---|
| 15 | 246/247 | 20:03:05 | Input manifest | 0 | Empty |
| 16 | 286/287 | 20:06:22 | R1 replay | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 17 | 288/289 | 20:06:27 | PC-2474 replay | 0 | Clipped · [pc2474.json](trace/outputs/pc2474.json) |
| 18 | 290/291 | 20:06:31 | PCR-4375 replay | 0 | [pcr4375.txt](trace/outputs/pcr4375.txt) |
| 19 | 294/295 | 20:06:53–20:06:56 | Public status check | 0 | — |
| 20 | 311/312 | 20:10:08 | Initial quadrature, undefined phases shown as −0.0 | 0 | — |
| 21 | 315/316 | 20:10:29–20:10:32 | Updated public status lookup | 0 | — |
| 22 | 325/326 | 20:11:46 | Comparison of three full runs | 0 | Clipped |
| 23 | 360/361 | 20:24:06–20:24:09 | Final public status lookup | 0 | Clipped |
| 24 | 374/375 | 20:27:18–20:27:19 | Same bounds, undefined phases shown as null | 0 | [rev1-checks.json](trace/outputs/rev1-checks.json) |
| 25 | 399/400 | 20:30:07 | Return files and chronology | 0 | — |
| 26 | 401/402 | 20:30:11 | Input manifest again | 0 | Empty |
| 27 | 407/408 | 20:30:31 | Return archive check | 0 | — |

### RC1 · 29 December 2026

| Run | Pair | UTC | Purpose or outcome | Exit | Stdout |
|---:|---|---|---|---:|---|
| 28 | 423/424 | 21:06:58 | Input manifest | 0 | Empty |
| 29 | 425/426 | 21:07:01 | REV1 review inputs | 0 | Empty |
| 30 | 497/498 | 21:09:03 | R1 baseline | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 31 | 499/500 | 21:09:05 | Corrected REV1 baseline | 0 | [rev1-checks.json](trace/outputs/rev1-checks.json) |
| 32 | 501/502 | 21:09:07–21:09:08 | PC-2474 baseline | 0 | Clipped · [pc2474.json](trace/outputs/pc2474.json) |
| 33 | 503/504 | 21:09:10 | PCR-4375 baseline | 0 | [pcr4375.txt](trace/outputs/pcr4375.txt) |
| 34 | 522/523 | 21:09:59–21:10:02 | Status lookup launched at 518, polled at 522 | 0 | Clipped |
| 35 | 576/577 | 21:15:50 | RC1 certificate | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 36 | 578/579 | 21:15:52 | RC1 appendix | 0 | [rev1-checks.json](trace/outputs/rev1-checks.json) |
| 37 | 582/583 | 21:16:11 | Embed the two streams | 0 | — |
| 38 | 621/622 | 21:20:45 | Link parser fails on math | 1 | — |
| 39 | 625/626 | 21:20:52–21:20:53 | Corrected link check | 0 | Clipped |
| 40 | 642/643 | 21:21:57 | Check after edits | 0 | Clipped |
| 41 | 651/652 | 21:23:52 | Input manifest again | 0 | Empty |
| 42 | 655/656 | 21:24:07 | Receipt table | 0 | Clipped |
| 43 | 667/668 | 21:25:17 | Extract scientific archive | 0 | Empty |
| 44 | 669/670 | 21:25:20 | Extracted manifest | 0 | Empty |
| 45 | 671/672 | 21:25:22 | Inspect extracted files | 0 | Clipped |
| 46 | 673/674 | 21:25:25 | Extracted certificate | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 47 | 675/676 | 21:25:28 | Extracted appendix | 0 | [rev1-checks.json](trace/outputs/rev1-checks.json) |
| 48 | 677/678 | 21:25:44 | Compare archives and output bytes | 0 | — |
| 49 | 694/695 | 21:26:54 | Check rebuilt archives | 0 | — |

### REV2 · 30 December 2026

| Run | Pair | UTC | Purpose or outcome | Exit | Stdout |
|---:|---|---|---|---:|---|
| 50 | 710/711 | 07:55:45 | Input manifest | 0 | Empty |
| 51 | 712/713 | 07:55:48 | Interpreter version | 0 | — |
| 52 | 727/728 | 07:58:45 | FIRST digest | 0 | — |
| 53 | 738/739 | 08:00:52 | Rational moment calculation | 0 | [rev2-moments.json](trace/outputs/rev2-moments.json) |
| 54 | 742/743 | 08:01:46 | Matrix diagnostics | 0 | [rev2-matrices.json](trace/outputs/rev2-matrices.json) |
| 55 | 758/759 | 08:02:46 | RC1 replay | 0 | [r1-certificate.json](trace/outputs/r1-certificate.json) |
| 56 | 760/761 | 08:02:50 | Appendix replay | 0 | [rev1-checks.json](trace/outputs/rev1-checks.json) |
| 57 | 762/763 | 08:02:54–08:02:55 | PC-2474 replay | 0 | Clipped · [pc2474.json](trace/outputs/pc2474.json) |
| 58 | 764/765 | 08:02:58 | PCR-3112 replay | 0 | [pcr3112.txt](trace/outputs/pcr3112.txt) |
| 59 | 766/767 | 08:03:03 | PCR-4375 replay | 0 | [pcr4375.txt](trace/outputs/pcr4375.txt) |
| 60 | 797/798 | 08:07:31 | Digests, embedded outputs and interval nesting | 0 | — |
| 61 | 821/822 | 08:17:05 | Input manifest again | 0 | Empty |
