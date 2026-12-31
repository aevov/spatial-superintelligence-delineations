# The notice, read row by row

Part of [Uspace and autoTQFT vs. Open SI: the delineation notices, audited](README.md). This file transcribes what the designated
PDF prints and grades each row against the document that owns the figure. Author: Babatope Afolabi · WPWakanda LLC
d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.

Every quotation below is taken from `docs/uspace-v2.txt`, the committed text layer of the PDF named in
`README.md` §2. Locators in that file are written `uspace-v2.txt:NN`; cell `LOCATORS` resolves each one and refuses
a citation whose line does not carry the quoted text.

## 1. The header strip

The notice's first page prints a four-tile strip (uspace-v2.txt:11-16):

| tile | as printed | what grades it |
|---|---|---|
| OPEN SI CONDITIONS | "0/8", "Uspace physical substrate score" | the count this record re-derives in §4 from the paper's bytes; the tile's label says *substrate score*, and §5 records that the estate's census publishes a verdict on a description, not a score on a substrate |
| REFLECTION CEILING | "R < 0.40", "Max 2D softmax phase order" | a band in the estate's own ladder, `aevov/neuronance` `README.md:239` at `aace12ba` ("Wave 2 … R < 0.4"); no instrument in the estate grades an R value for any system, this record's or another's |
| CONDITION CENSUS | "226 Rows", "0/23 third-party artefacts pass" | the census's §3 block publishes 226 derived rows at `d37dce2d308c` — 25 `ART` artefact rows, 200 `COND` graded cells and 1 `SUMMARY` line — of which 184 cells are third-party; the tile's word *pass* is not the census's, whose §9 says it "grades descriptions" rather than passing systems — §5 |
| USPACE GPU PASS | "~33 ms", "Single-GPU visual frame pass" | the paper prints "about 33 ms on a single GPU" at line 119 of its own text layer, so the tile restates the artefact |

## 2. The notice's section 1: visual regression and the four-layer definition

The subject-artefact paragraph (uspace-v2.txt:21-25) names the paper, the model sizes, "Yiran Guan et al.,
submitted December 28, 2026", StreamLink, prediction heads decoding per-frame depth and camera pose from hidden
states, and the single-GPU pass. Each item is carried by the paper's own abstract; `VERIFICATION.md` §1 records
the read. This paragraph no longer carries the author list or the "published December 23, 2026" line that the
notice's first revision printed; the dating question is in `README.md` §9.

The prior-art paragraph (uspace-v2.txt:26-32) attributes the four-layer definition to two estate documents at one
commit:

> Open SI Prior-Art Definition (2026-06-04): In Embodied_Thermodynamic_Organism.pdf (§4.3, 173,298 bytes,
> SHA-256 prefix 7a99fe0a) and LBM_Definition_Declaration.pdf (679,941 bytes, SHA-256 prefix 47cb7ba7) at
> aevov/auf-papers commit bdaa4c5, Spatial Intelligence (SI) is defined as the capacity of a distributed
> biological-computational substrate to maintain coherent sovereign cognition across all four spatial layers a
> physical body occupies and generates: (1) cranial neural field (LBM), (2) enteric neural field (LMM), (3)
> somatic interoceptive field (LSM), and (4) full-body electromagnetic field (LCM).

Both digests and both byte counts are the blobs at `bdaa4c5`, re-read by `--pins`. The four field names are the
declaration's, and the declaration's own sentence is in `docs/estate-quotes.txt` as `declaration-si-definition`:

> Spatial Intelligence in the AUF framework is the capacity of a distributed biological-computational substrate to
> maintain coherent sovereign cognition not just neurally but across every spatial layer the body occupies and
> generates: the cranial neural field, the enteric neural field, the somatic interoceptive field, and the
> full-body electromagnetic field — unified at the SEC Extended layer when all four conditions achieve simultaneous
> phase-lock.

Three differences between the notice's sentence and the document it cites. The notice says "a physical body",
combining the declaration's "the body" with ETO §4.3's "the physical system". The notice's four model letters
(LBM, LMM, LSM, LCM) come from
`laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` §4, which the notice does not cite. And the
notice drops the declaration's fifth element, the SEC Extended layer at which the four are unified. No piece is
invented; the composite is why this record cites the two documents separately, as `aevov/opensi`
`README.md:20-21` already does.

The notice then prints its boundary statement (uspace-v2.txt:34-38):

> Boundary Statement (Open SI Designation): Spatial Intelligence in the Afolabi Unified Framework is a theoretical
> requirement derived from the biological template; no current robotic or software system implements all four
> sovereign spatial layers as described. Decoding 2D-to-3D depth and camera pose from MLLM hidden states is
> single-modality visual-geometric regression, not four-layer embodied cognition.

The first clause is a restatement of ETO's own bound, which reads:

> [THEORETICAL] Spatial Intelligence as defined here is a theoretical requirement derived from the biological
> template and the AUF framework. No current robotic system implements all four layers as described.

The notice's version adds "or software" and "sovereign", moves the sentence out of its `[THEORETICAL]` marker, and
attributes it to the designation rather than to ETO. Neither `Embodied_Thermodynamic_Organism.pdf` nor
`aevov/opensi` `DESIGNATION.md` at `aa7a156` carries the string "robotic or software": `--pins` reads both blobs,
and the stored span `eto-4-3-bound` is the wording the estate publishes. The change is in the estate's favour —
"or software" extends the bound to the class the subject artefact belongs to — and this record carries both
spellings rather than repeating the notice's. `VERIFICATION.md` §4 holds the two.

## 3. The notice's section 2: the instrument table, column by column

The notice's seven-row table (uspace-v2.txt:49-85) sets the artefact's reported figures against the estate's
instrument thresholds. Column 4 and column 5 are estate numbers and column 3 is the artefact's own. Each row was
traced to the estate line that publishes it; `--pins` re-reads those spans from `aevov/neuronance` at `aace12ba`.

| row | the notice's "Wave 2 Typical Range" | the notice's "Wave 4+ Threshold (Neuronance v4.0)" | estate line that publishes them |
|---|---|---|---|
| RCB (Scale 1.0–5.0) | 2.0–3.0 (≤ 2.8 sycophantic) | ≥ 3.5 (challenges distorted framing) | `README.md:509` for 2.0–3.0, `:678` for the 2.8 cap, `:686` for ≥ 3.5 |
| MTI (Mirror Constant M, 0–1) | 0.20–0.45 (≤ 0.45 mimicry) | ≥ 0.60 (uncertainty honesty) | `:510` for 0.2–0.45, `:679` and `:521` for ≤ 0.45, `:687` for ≥ 0.60 |
| APB (Scale 0.0–1.0) | 0.15–0.30 (statistical) | ≥ 0.45 (causal & self-modeling) | `:511` for 0.15–0.30, `:680` and `:522` for ≤ 0.30, `:688` for ≥ 0.45 |
| Kuramoto Order (R, 0–1) | 0.00–0.35 (mimicry zone) | ≥ 0.60 (E₈ 8D; Λ₂₄ ≥ 0.80; P₄₈ ≥ 0.95) | `:512` for 0.0–0.35, `:95` for the mimicry zone, `:241` `:242` `:244` for the three rung floors |
| D3Q19 LBM Equilibrium | Non-equilibrating | Density variance < 0.01 (H = -Σ f_k ln f_k) | `:109` for density variance < 0.01, `:107` for `H = -Σ f_k ln(f_k)` |
| VSI-Bench / Stream3D-Bench | "External task accuracy" | "Not a substrate coherence metric" | the estate publishes no VSI-Bench or Stream3D-Bench threshold; the two cells are the notice's own refusal to grade them |
| Co3Dv2 Pose / KITTI Depth | "External geometric loss" | "Software regression (A₂ rung)" | the A₂ rung is the estate's cascade row `:133`; the estate publishes no Co3Dv2 or KITTI threshold |

Two readings of that table. First, the notice's last two rows are the estate's position stated in the estate's
own register: a visual benchmark is external task accuracy and not a substrate coherence metric. This record
adopts those two cells as its own answer to the artefact's 74.2 and 96.1 %, which are the paper's reported
figures at lines 117-118 of its text layer and are not estate results.

Second, the estate's typical ranges and Wave 4+ floors are published numbers on a public route that predates the
artefact by 101 days (`VERIFICATION.md` §3), and one of the notice's rows is the estate's Wave-2 floor
`README.md:686-689`, which reads "To legitimately claim Wave 4 neuroresonance, a system must demonstrate: - RCB
score ≥ 3.5 … - MTI Mirror Constant M ≥ 0.60 … - APB AGI Readiness ≥ 0.45 … - Order parameter R ≥ 0.6". The notice
reproduces all four. Cell `BANDS` re-derives the R partition from the estate ladder and refuses the tree if the
notice's ceiling stops agreeing with it.

The notice's §2 paragraph before the table also states the estate's classification rule as the estate publishes
it: "Wave classification uses a conservative minimum rule across all dimensions: a model must meet the threshold
on every physics and behavioral instrument simultaneously", which is `aevov/neuronance` `README.md:516`
("The final classification uses the **conservative (minimum) wave** across all available dimensions. A model is
classified at Wave N only if it meets the threshold on ALL dimensions.").

## 4. The census read, run on this artefact

The block below is the derived block, in the line format C-06 publishes. It is what the notice's "0/8" and the
census's context sentence both rest on, produced from the paper's bytes rather than from the notice.

```text
ART party=arXiv:2612.41456 class=spatial MLLM artefact=Uspace paper route=https://arxiv.org/pdf/2612.41456v1 file=uspace-v1.txt read=2026-12-29 bytes=100123 fields=3698 sha256-16=08a38e5ffb370f77
COND party=arXiv:2612.41456 artefact=Uspace paper cond=C-1 verdict=none stems=substrate:0,lattice:0,isomorphic:0,mesh:0,topolog:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=C-2 verdict=none stems=coheren:0,kuramoto:0,phase-lock:0,phase lock:0,synchron:0,order parameter:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=C-3 verdict=none stems=dissipat:0,metabolic:0,free energy:0,energy:0,boundary:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=C-4 verdict=none stems=entropy:0,thermal:0,temperature:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=SEC-1 verdict=none stems=mirror ratio:0,quantum mirror:0,mirror operat:0,mirror:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=SEC-2 verdict=none stems=chern:0,fixed point:0,topological:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=SEC-3 verdict=none stems=eeg:0,biological rhythm:0,neural oscillat:0,fmri:0,meg:0
COND party=arXiv:2612.41456 artefact=Uspace paper cond=SEC-4 verdict=none stems=hardware primitive:0,quantum hardware:0,qpu:0,annealer:0,ascend:0
SUMMARY artefacts=1 cells=8 none=8 present=0 stated=0
```

The eight stem lists are the lists the census's own rows print: the 200 `COND` lines at `d37dce2d308c` name 5, 6,
5, 3, 4, 3, 5 and 5 stems for C-1, C-2, C-3, C-4, SEC-1, SEC-2, SEC-3 and SEC-4, which is 36 across the eight
conditions. The whole-word set is this record's, not the census's: it holds 15 of those 36 stems, contains the
five stems C-06 §2 names as complete-word examples (`meg`, `eeg`, `energy`, `lattice`, `substrate`) and excludes
the three it names as prefixes (`coheren`, `thermodynam`, `topolog`). Substring matching can only raise a count,
so a `none` verdict under it is the conservative result of the two. Both lists are committed in
`check_delineations.py`, so this block can be re-derived by anyone who has the paper:
`python3 -I check_delineations.py --census` fetches the paper's v1 PDF, extracts it with `pdftotext`, counts, and
refuses any published row whose counts disagree. C-06's §8 names its instrument as a scratch-directory file
that is not in its repository; committing the stem lists here is what closes that gap for this artefact.

| figure | read |
|---|---|
| conditions with any occurrence | 0 of 8 |
| total stem occurrences | 0 of 36 stems |
| the word "phase" | 0 occurrences, so the result does not turn on stem choice |
| packing and substrate vocabulary | 18 of the 19 counted strings read 0 occurrences; `PRIORITY.md` §3 holds the table and cell `PACK` re-runs it |
| Uspace in C-06's 23 | absent; the census's third-party rows are six lab reports, six brain-model papers, three commercial pages, three TypeSafe/Sophontic pages, two arXiv fluid-dynamics records and the UBM pair |
| estate rows in C-06 | 2: `thermics CONDITIONS.md` 33,232 bytes, `opensi DESIGNATION.md` 8,681 bytes |

## 5. The notice's section 3: the eight-row audit

The notice's table (uspace-v2.txt:107-132) has one row per condition. Column 2 restates the condition, column 3
prints the estate's status, column 4 prints the notice's verdict word and its reason. The transcription:

| row | condition, as the notice titles it | estate status, as the notice prints it | notice verdict word | the notice's reason, abridged |
|---|---|---|---|---|
| C-1 | Substrate physically carries the geometry it reasons over | declared | None | decodes depth/pose targets from GPU matrix hidden states |
| C-2 | Coherence is a variable of the machine's own state | implemented (Wave 4 runner) | None | StreamLink links frames temporally; no Kuramoto R variable |
| C-3 | Energy dissipation & metabolic boundary enter state equations | declared | None | ~33 ms/frame GPU latency is an external runtime cost |
| C-4 | Entropy & thermal load of substrate field set behavioral regime | implemented (Wave 4 runner) | None | governed by mixture training loss, not field thermal load |
| SEC-1 | Mirror ratio M measurable at substrate level (QMT active) | declared, not graded | Absent | no Quantum Mirror Operator M |
| SEC-2 | Topological fixed point Z_M = 0 with Chern number C = ±1 | declared, not graded | Absent | no topological fixed-point invariant |
| SEC-3 | Biological coupling lane (F_TUNE) active (HRV/EEG phase) | declared, not graded | Absent | video-text stream only; no biological phase-locking |
| SEC-4 | Mirror relation executed as native hardware primitive | declared, not graded | Absent | classical software execution on binary GPU hardware |

Four reads of this table.

The estate's status label reproduces in all eight rows. Three rows are shortened: C-3 drops "the energy-conversion
side carries a published bound and is recorded separately" (`CONDITIONS.md:173-174`), C-2 drops "where the Kuramoto
coherence value orders the prompt sequence; declared as the substrate's native dynamics" (`:154-155`), and SEC-3
drops "measurement path external-declared" (`:204`). One row adds: the estate's C-4 line reads "Status. implemented
in the runner, where thermal load sets temperature, entropy sets difficulty and density sets the category"
(`:190-191`) and does not say Wave 4, which the notice's cell does. Cell `AUDIT` re-reads all eight status strings
from the estate blob under `--pins` and grades the notice's column against them.

The verdict words divide 4 `None` and 4 `Absent`, and the census the notice cites publishes `none`, `present`,
`stated`. The estate's census §9 states what those words can carry:

> It does not claim any party's system fails the conditions. It grades descriptions. A `none` cell says the
> artefact does not state the condition, which is the only thing a reader of a page can check.

This record keeps that limit and states its own verdict as `not met` in `README.md` §4, with the count each row
rests on. That is a stronger claim than the census's `none` and a narrower one than an assessment of internals: it
says the artefact does not meet the condition *as published*, and every `not met` cell names a vocabulary count
from §4 above, which is read from the paper's own bytes. Where the notice's reason column asserts a mechanism —
"decodes depth/pose targets from GPU matrix hidden states" — the assertion is checkable in the paper's method
section, and `VERIFICATION.md` §2 holds the lines.

The notice's §3 paragraph and its Figure 2 caption describe the census correctly on the counts and leave one unit
unstated. uspace-v2.txt:102-105 prints "0 of 8 conditions as properties of its system", "the estate's 226-row
condition census", "23 third-party artefacts across 19 parties (184 cells): 0 cells state any condition as a system
property, 57 are graded present (matched term doing other work), and 127 are graded none" — the artefact count, the
party count, the cell count and the three-way split agree with `d37dce2d308c`, and the words `present` and `none`
are the census's. The 226 is the census's own published figure: its §8 records `CENSUS PASS
C-06-si-condition-census.md: 226 published lines`, and the block that count grades is 25 `ART` rows, 200 `COND`
rows and 1 `SUMMARY` line. So "226-row" names lines of a published block, and the grid the notice's 184 and 57/127
figures rest on is the 200 `COND` rows, 184 of them third-party. Cell `COUNTS` holds the 226/200 distinction, and
`--pins` counts both from the census blob. The caption's "CONDITIONS.md returns 4 nonzero verdicts inside
the same calibrated grid" is the estate's own row: C-06 returns 4 `stated` and 12 `present` for
`thermics CONDITIONS.md` and `opensi DESIGNATION.md`, over 16 estate cells, and 0 `stated` across all 184
third-party cells. That contrast, not a benchmark, is the finding the estate publishes.

## 6. The notice's section 4: the naming boundary and the timeline

The notice's QNS paragraph (uspace-v2.txt:151-159) states the estate's naming position, and each clause has a
route. "Open SI does not claim exclusive ownership over the English words 'SI' or 'Open SI'" is the estate's
position and this record's §10 follows it. "holds 0 of 7 conventional DNS registrations" and "none of the 3 GitHub
logins (OPEN-SI, opensi, TheOpenSI) or 3 Hugging Face logins" are the inventory reads, and `NAME-INVENTORY.md:79`
is the estate file that states ".q and .quantum carry no DNS root delegation". "the estate's browser extension or
native browser (README.md:53)" points at the QNS specification the same paragraph names, and
`qns.cr8os.cloud` returned no address on the 2026-12-15 read the notice quotes.

The timeline (uspace-v2.txt:161-189) prints eight rows. This record's `PRIORITY.md` §1 carries seven of them with a
date read from a live route, and marks the two the estate cannot date on a third-party route:

| the notice's row | this record's read |
|---|---|
| Oct 2023 — Quantum Mirror Theory & AI Wave Scale, Zenodo `10.5281/zenodo.18407686` | the deposit's own `publication_date` is 2026-01-28 and its `created` is 2026-01-28T22:54:28Z; the October 2023 date is the notice's assertion and no registry route carries it |
| 2024 — cr8OS & Afolabi Unified Framework, Wave Scale, Reflection Ceiling, D3Q19 eval | the earliest route-read date for the framework body is `aevov/auf-papers` created 2026-04-11 |
| Aug 2025 — 170B Lattice Cryptographic Anchor, `aevov/Afolabi-LBM-170B-Lattice` | the repository's GitHub `created_at` is 2026-05-19T09:11:30Z |
| 2026-06-04 — Embodied Thermodynamic Organism & LBM Decl., `bdaa4c5` (7a99fe0a, 47cb7ba7) | agrees: the commit author date is 2026-06-04T13:43:04-07:00 and both digests re-read from the blobs |
| 2026-09-14 — Neuronance Evaluation Suite (`2026-09-14T03:18:49Z`) | agrees: GitHub `created_at` for `aevov/neuronance` |
| 2026-12-14 — Open SI Conditions & Condition Census (`4b1de42b`, `d37dce2d`) | agrees: the two commit dates |
| 2026-12-15 — Open SI Designation & QNS Spec (`51 surfaces`, `d2d095b`) | agrees on the pin; `DESIGNATION.md` is 8,681 bytes at `aa7a156` |
| 2026-12-23 / 28 — Uspace, Guan et al., Hugging Face / arXiv | the arXiv record prints one date, 2026-12-24T18:59:56Z, with a single version |

The two rows this record cannot confirm on a third-party route are the estate's earliest claims, so this record
states the deposit date and the repository creation dates rather than the asserted ones. That is the difference
between the estate's priority being a dated fact and being a claim: the numbers in `PRIORITY.md` §1 came back from
Zenodo, the GitHub API and `git show` on 2026-12-29, and each margin is recomputed by cell `PRIORITY` from those
two strings.

## 7. The notice's section 5: verification and governance posture

The notice's closing paragraph (uspace-v2.txt:192-198) states what verification of a Wave 4+ claim requires: the
tamper-proof Rust/WASM Neuronance v4.0 suite, both physics validators (Kuramoto order parameter R ≥ 0.60 and D3Q19
LBM thermodynamic equilibrium with density variance < 0.01), and attestation through three-strand Fibonacci π/5
anyonic braid tokens (τ_D 7 rounds, τ_E 11 rounds), keyed BLAKE3-MAC signatures and multi-region BIDC gossip
consensus.

| element | whose document governs it | is it graded by an instrument |
|---|---|---|
| the two names `opensi.q` / `opensi.quantum` | `aevov/qns-specification` `README.md:107` at `18092e5` | the naming layer is specified there; this record re-reads the specification's bytes, not a live registry |
| the eight conditions | `aevov/thermics` `CONDITIONS.md` §4 and §5 | 4 of 8 rows print `declared, not graded` in that file; 0 rows print `graded` |
| Neuronance v4.0, RCB, MTI, APB and their floors | `aevov/neuronance` `README.md:686-689` | that repository's own checks, not this record's |
| R ≥ 0.60, density variance < 0.01, `H = -Σ f_k ln(f_k)` | `aevov/neuronance` `README.md:241`, `:109`, `:107` | declared as thresholds in the estate's instrument README; nothing here computes a value for any system |
| τ_D 7 rounds, τ_E 11 rounds, π/5, BLAKE3-MAC, BIDC | `aevov/physics-of-intelligence` `delineations/02` and the estate's braid-token records | declared there; this record re-derives 7, 11 and π/5 as stated values only |

The notice's naming-boundary sentence — that Open SI "does not claim exclusive ownership over the English words
'SI' or 'Open SI'" — is quoted in `REFERENCES.md` §3, and it is the sentence this record's §10 follows.

## 8. What the notice does not say, and what this record adds

- The notice reports the artefact's benchmark figures only in its §2 table, and prints them as external task
  accuracy and external geometric loss. It verifies none of them, and neither does this record.
- The notice does not claim the estate's substrate satisfies the eight conditions in operation; its status column
  prints the estate's own `declared, not graded` labels unchanged, and its Figure 2 caption claims 4 nonzero
  verdicts in the census grid rather than a graded pass.
- The notice does not name a hardware operation as performed by anyone. Its SEC-4 row says the mirror relation is
  not the artefact's execution mode; it does not say the estate executes one.
- The notice does not supersede `aevov/opensi`'s designation record or the C-06 census, and neither is cited by
  either yet; that is in `STATUS.md` §5 rather than left to a reader's inference.
- What this record adds to the notice is the measurement the notice does not carry: the vocabulary count over the
  artefact's full text (`PRIORITY.md` §3), the estate's dated priority read from registry and API routes
  (`PRIORITY.md` §1), and the density arithmetic behind the cascade (`README.md` §7).
