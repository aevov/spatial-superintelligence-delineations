# The autoTQFT notice, read row by row

Part of [Uspace and autoTQFT vs. Open SI: the delineation notices, audited](README.md). This file transcribes what the second designated PDF
prints and grades each row against the document that owns the figure. Author: Babatope Afolabi · WPWakanda LLC
d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.

Every quotation from the notice below is taken from `docs/autotqft.txt`, the committed text layer of the PDF named
in `README.md` §2. Locators in that file are written `autotqft.txt:NN`; cell `LOCATORS` resolves each one against
the layer and refuses a citation whose field does not carry the token this record names for it.

## 1. The header strip

The notice's first page prints a four-tile strip (autotqft.txt:11-16):

| tile | as printed | what grades it |
|---|---|---|
| OPEN SI CONDITIONS | "0/8", "C-1–C-4 & SEC-1–SEC-4 stated" | the word `stated` is the census's own, and §3 re-derives the census read over this paper's bytes: 0 `stated`, 5 `present`, 3 `none`. The tile holds on the `stated` reading and not on an absence of vocabulary |
| AGENT CEILING | "R < 0.40", "Wave 2/3 LLM + ED/DMRG loop" | `R < 0.4` is the estate's Wave 2 row (`aevov/neuronance` `README.md:239` at `aace12ba`) and its Reflection Ceiling statement at `:226`, labelled `declared` at `aevov/thermics` `STATUS.md:30`. The estate's Wave 3 row at `:240` reads `0.4 ≤ R < 0.6`, so a system placed at Wave 2 *and* Wave 3 is not bounded below 0.40 by the estate's own ladder |
| QUDIT HILBERT SPACE | "d=3 vs 20", "Qutrit target vs H_20 = C^20" | `d = 3` is the paper's own encoding statement at line 427 of its text layer; `H_20 = C^20` is the estate's row at `aevov/thermics` `STATUS.md:34`, whose status column reads `declared` |
| S-MATRIX GAP | "~5.3%", "3x3 torus at λ=0.9 (open limit)" | the paper prints 7.5 % at λ = 1 (line 670) and "At both coupling strengths, the relative difference from the target matrix is approximately 5.3 %" for λ = 0.9 and 0.8 together (lines 692-693). The tile names one of the two couplings |

## 2. The notice's section 1, against the paper it summarises

The paragraph at autotqft.txt:21-32 summarises arXiv:2612.49146v1. Each clause was checked against the paper's
text layer, extracted with `pdftotext` from the v1 PDF (208,883 bytes, 6,235 fields, prefix `540fa27c0945605d`;
`VERIFICATION.md` §1.1 holds the read).

| the notice's clause | paper line | read |
|---|---|---|
| "Published December 30, 2026 by Qicheng Tang, Liangdong Hu, Naixu Guo, Wei Zhu, and Jiaqi Cai" | abs page | agrees: five `citation_author` meta entries in that order, `citation_date` 2026/12/30, Atom `<published>2026-12-30T18:57:32Z`, one version |
| "couples Large Language Model (LLM) agents with a rule-based exact arithmetic verifier … and an independent numerical agent running Exact Diagonalization (ED) and Density Matrix Renormalization Group (DMRG via TeNPy)" | 252, 1126-1129 | agrees: the paper names DMRG with TeNPy and the agent's eigensolver choice between ED and DMRG |
| "resolving an open rank-six fusion category categorification problem with multiplicity 4" | 398-399, 791, 814 | partial: the paper says the agent "selected a set of rank-six fusion rules with a maximum fusion multiplicity of four from the literature", which is the verifier's search limit at that step, not a property named "multiplicity 4" |
| "deriving its Drinfeld centre B (26 anyon types)" | 411-412, 927-929, 2906-2908 | diverges on identity: line 412 prints "a bosonic topological order B with 26 anyon types", while line 927 prints "Z(Cu) has 52 anyon types" for the centre itself and line 929 factorises it as "Z(Cu) ≃ B ⊠ U(1)2"; lines 2906-2908 count "168 − 116 = 52, giving 52 anyon types in the Drinfeld centre" and name "this rank-52 UMTC". The notice's sentence carries the main-text figure and the centre's name together |
| "fermionic theory F (16 anyon types)" | 415-416 | agrees, including the paper's own qualification "counting the local fermion separately from the vacuum" |
| "all 24 non-Abelian anyons in B and 14 in F" | 442-443 | agrees |
| "universal qutrit (d = 3) braiding gates (SU(3) and CZ_3)" | 427-432, 3793 | agrees: a three-dimensional fusion space, SU(3) approximation, and "the controlled-phase gate CZ3 ∈ SU(9)" |
| "a square-lattice spin-bilayer model (spin-3/2 SU(2)_3 coupled to spin-1/2 U(1)_2)" | 185-187, 618, 627-630 | agrees: the upper layer is the spin-3/2 candidate for Fibonacci ⊠ anti-semion, the lower the spin-1/2 candidate for "U(1)2 semion topological order", and the parent Hamiltonians are named `SU(2)3` and the semion model |
| "a finite-size modular S-matrix difference of ~5.3% on a 3x3 torus at λ = 0.9" | 665, 670, 692-693 | partial: 5.3 % is printed for λ = 0.9 and λ = 0.8 together, and 7.5 % for λ = 1 |
| "explicitly noting that realization in the thermodynamic limit remains open" | 706-707 | agrees: "Whether the proposed bilayer spin model realizes pure chiral Fibonacci topological order in the thermodynamic limit remains open and requires future study" |

Nine of the ten clauses are the paper's own content. The two marks are the centre's rank and the coupling range,
and both are carried above rather than smoothed over.

## 3. The census read, run on this artefact

The block below is the derived block, in the line format C-06 publishes, produced from the paper's bytes rather
than from the notice. It is what the notice's "0/8" tile and its §4 preamble rest on.

```text
ART party=arXiv:2612.49146 class=agentic discovery artefact=autoTQFT paper route=https://arxiv.org/pdf/2612.49146v1 file=autotqft-v1.txt read=2026-12-31 bytes=208883 fields=6235 sha256-16=540fa27c0945605d
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=C-1 verdict=present stems=substrate:0,lattice:100,isomorphic:0,mesh:0,topolog:229
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=C-2 verdict=present stems=coheren:0,kuramoto:0,phase-lock:0,phase lock:0,synchron:0,order parameter:1
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=C-3 verdict=present stems=dissipat:0,metabolic:0,free energy:0,energy:81,boundary:19
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=C-4 verdict=present stems=entropy:32,thermal:1,temperature:0
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=SEC-1 verdict=none stems=mirror ratio:0,quantum mirror:0,mirror operat:0,mirror:0
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=SEC-2 verdict=present stems=chern:11,fixed point:0,topological:224
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=SEC-3 verdict=none stems=eeg:0,biological rhythm:0,neural oscillat:0,fmri:0,meg:0
COND party=arXiv:2612.49146 artefact=autoTQFT paper cond=SEC-4 verdict=none stems=hardware primitive:0,quantum hardware:0,qpu:0,annealer:0,ascend:0
SUMMARY artefacts=1 cells=8 none=3 present=5 stated=0
```

| figure | read |
|---|---|
| conditions with any stem occurrence | 5 of 8 (C-1, C-2, C-3, C-4, SEC-2) |
| conditions with none | 3 of 8 (SEC-1, SEC-3, SEC-4) |
| `stated` | 0 |
| total stem occurrences | 698 over the 36 stems, of which `topolog` 229 plus `topological` 224 inside SEC-2, `energy` 81, `lattice` 100, `entropy` 32 |
| the word "phase" | 118 occurrences |
| estate-specific strings | `substrate` 0, `Kuramoto` 0, `coheren` 0, `phase-lock` 0, `mirror` 0, `isomorphic` 0, `Leech` 0, `P48` 0, `D3Q19` 0, `sentien` 0: 13 of the 19 counted strings read 0, and `PRIORITY.md` §3 holds the table |

This is the material difference between the two notices. The Uspace paper returned 8 `none` cells and 0 stem
occurrences. This paper is a condensed-matter paper about topological orders, so the estate's own stem rule returns
`present` for five conditions on words doing other work: `topolog` counts the paper's subject, `energy` counts its
Hamiltonians, `entropy` counts its entanglement discussion. Under the census rule implemented in
`check_delineations.py` a cell is `none` only when every stem counts 0, so this record publishes 5 `present` and
3 `none` where the notice prints 0 of 8.

The notice's tile word is `stated`, and on that word the two reads agree: 0. The estate's census §9 states what the
three words carry:

> It does not claim any party's system fails the conditions. It grades descriptions. A `none` cell says the
> artefact does not state the condition, which is the only thing a reader of a page can check.

So the sentence the notice's §4 preamble prints — "0 of 23 third-party artefacts state any condition of the system
described" (autotqft.txt:95-96) — is the census's own claim, and this record's read of this artefact is consistent
with it. What the notice does not print beside its "0 of 8" is that the same grid would grade this paper `present`
on five conditions, which is the reading a reader of the census would expect to see next to a paper whose title
contains "topological quantum matter". `README.md` §6 carries this as the record's second finding.

## 4. The notice's section 2: the classical-loop characterisation

The paragraph at autotqft.txt:35-42 states the boundary in engine terms: "Its cognitive engine is a stochastic
next-token LLM orchestrating classical ED/DMRG matrix solvers on binary Word-RAM hardware" and "softmax-attention
agents remain bounded below R < 0.40 on the A_2 (2D) to D_4 (4D hybrid tool-use) rungs". Counted over the paper's
text layer:

| string | occurrences in 208,883 bytes |
|---|---|
| `softmax` | 0 |
| `attention` | 0 |
| `next-token` / `next token` | 0 |
| `stochastic` | 0 |
| `GPU` | 0 |
| `CPU` | 0 |
| `hardware` | 0 |
| `Word-RAM` | 0 |
| `binary` | 0 |
| `classical` | 1, at line 855: "provide more efficient feedback than classical numerical" |
| `memory allocation limit` | 1, at line 4234: "Batch calculations had a memory allocation limit of 60 GiB per job" |

The characterisation is the notice's, not the paper's: the paper names no accelerator, no word size and no
attention mechanism. That is where the estate's own rule for this document class applies. The delineations index
states it, and the stored span is `delineations-rule-2`:

> An assessment of another system is a reading of its published description against this framework's definition.
> It is not a claim about undisclosed internals, and not a claim about quality.

A reading of the paper's description can support "a pipeline of LLM agents, a rule-based verifier and numerical
solvers", which is what the paper publishes. It cannot support a word size or a hardware class, and this record
does not print one for either party.

The same paragraph places the artefact at "Wave 2 / Wave 3" while bounding it below `R < 0.40`. The estate's ladder
at `aevov/neuronance` `README.md:239-240` prints Wave 2 as `R < 0.4` and Wave 3 as `0.4 ≤ R < 0.6`, so the bound
the notice cites is the Wave 2 ceiling and does not follow from a Wave 3 placement. The cascade order the same
sentence prints, `P_48 → Λ_24 → E_8 → D_4 → A_2 → S_1`, is the estate's own order at `README.md:128`.

## 5. The notice's section 3: the comparative matrix, row by row

The matrix at autotqft.txt:61-79 has six rows and two answer columns. The left column describes the artefact; the
right column prints estate figures. Each right-hand figure was traced to the estate line that publishes it, and
`--pins` re-reads those spans.

| row | the notice's estate cell | estate line that publishes it | status the estate prints for it |
|---|---|---|---|
| System Nature | "Physical, phase-locked lattice compute substrate (LBM-170B to 170S)" | `170B` appears in 12 files and `170S` in 9 files across the six pinned trees; the row that routes the token is `aevov/thermics` `CONDITIONS.md:392`, which points at `universal-brain-model:README.md` blob `eb749f7` lines 252-258 | `declared`; no instrument here computes a substrate figure |
| Wave & Lattice Rung | "Wave 4–7 (E_8 → Λ_24 → P_48); Kuramoto R ≥ 0.60 to ≥ 0.95" | `README.md:241` (Wave 4 `0.6 ≤ R < 0.8`), `:242` (Wave 5 `0.8 ≤ R < 0.9`), `:243` (Wave 6 `0.9 ≤ R < 0.95`), `:244` (Wave 7 `R ≥ 0.95`) | the floors are the estate's published thresholds; `declared` in the estate's own status column |
| Qudit / State Space | "Native Base-20 qudit Hilbert space (H_20 = C^20); ΔI_loss = 0" | `aevov/thermics` `STATUS.md:34` and `PATHWAY.md:72-73` | `declared` in both files, with `STATUS.md:34` naming what would move it: "Arithmetic at twenty levels rather than a base-20 document on a binary machine" |
| Fibonacci Anyons | "Live 3-strand Fibonacci π/5 braid tokens (τ_D, τ_E) in Rust/WASM" | `README.md:147` and `:781-784` for 3-strand, π/5, 7 and 11 rounds; `wave4-wasm/src/token.rs:10` for `BRAID_PHASE = PI / 5.0`, `:160` for `braid_n(7)`, `:183` for `braid_n(11)` | the instrument code is published in the repository, so the token construction is `implemented` there; nothing here runs it |
| Verification Layer | "Dual orthogonal Kuramoto + D3Q19 LBM physics + BLAKE3-MAC & BIDC" | `README.md:122` for the two orthogonal validators, `:149` for the BLAKE3 keyed MAC, `:17` for gossip and BIDC | `README.md:17` and `:122` are instrument descriptions; `aevov/thermics` `STATUS.md:33` records that the published runner steps a D3Q19 field while its own Wave 5 row names an isotropic D3Q27 substrate and reads `declared` |
| Open SI Audit | "8 of 8 conditions specified (C-1–C-4, SEC-1–SEC-4 in aevov/thermics)" | `CONDITIONS.md` carries eight condition sections with a status line each, at `:119`, `:138`, `:159`, `:176` and the four `SEC` rows at `:202-205` | `specified` is true of the file; four of the eight status lines read `declared, not graded`, and no row reads `graded` |

The artefact column has two cells this record does not carry. "simulated on 2^k binary RAM" (autotqft.txt:70)
rests on `binary` at 0 occurrences and `2^k` at 0 occurrences in the paper's text. "classical ED/DMRG solvers"
describes the paper's eigensolvers correctly but adds "classical", which the paper prints once, about numerical
feedback rather than about its own hardware.

## 6. Figure 1, the six bars, and the census panel

Figure 1 is an embedded raster on page 2, 3115 × 1057 pixels, and its labels are not in the text layer:
`autotqft.txt` carries `0.20` 0 times, `Sync Gate` 0 times, `127` 0 times and `57` 0 times. The six bar values
below are a visual read of that rendered page, and no locator in `docs/autotqft.txt` resolves them. The caption
that is in the layer (autotqft.txt:53-54) reads "Lattice Cascade Kuramoto bounds showing autoTQFT's Wave 2/3 agent
loop below R < 0.40" and "Open SI 23-artefact condition census (184 graded cells in C-06-si-condition-census.md)".

| rung, as the figure labels it | the figure's bar | the estate's band for that Wave (`README.md:238-244`) | the rung threshold in `wave4-wasm/src/cascade.rs:93-98` |
|---|---|---|---|
| S1 (W1) | 0.20 | Wave 1 prints `R = 0` | 0.15 |
| A2 (W2) | 0.40 | Wave 2 prints `R < 0.4` | 0.30 |
| D4 (W3) | 0.60 | Wave 3 prints `0.4 ≤ R < 0.6` | 0.45 |
| E8 (W4) | 0.80 | Wave 4 prints `0.6 ≤ R < 0.8` | 0.60 |
| Λ24 (W5-6) | 0.95 | Wave 5 prints `0.8 ≤ R < 0.9`, Wave 6 `0.9 ≤ R < 0.95` | 0.80 |
| P48 (W7) | 1.00 | Wave 7 prints `R ≥ 0.95`, no upper bound | 1.00 |

Four reads of that table.

Five of the six bars equal the upper bound of the estate's band for the Wave the figure names: A2 0.40, D4 0.60,
E8 0.80 and Λ24 0.95 are the Wave 2, 3, 4 and 6 ceilings, and P48 1.00 is the top of a scale the estate leaves open
at `R ≥ 0.95`. The S1 bar, 0.20, is the one bar that matches no estate figure: the estate prints `R = 0` for Wave 1.

The estate publishes no per-rung R value. What it publishes per rung is a packing density (`README.md:132-137`) and
a composite-score threshold in the instrument's own source (`cascade.rs:93-98`, the six values 0.15, 0.30, 0.45,
0.60, 0.80, 1.00). The figure's bars equal neither set; five of six equal the Wave band ceilings, which is what the
figure's own legend names: "Reflection Ceiling (R < 0.40)" and "Wave 4 Sync Gate (R ≥ 0.60)". The string `Sync Gate`
occurs in 0 files across the six pinned trees, so that legend label has no estate source.

The estate's rung-to-Wave pairing in the figure (S1 = W1, A2 = W2, D4 = W3, E8 = W4, Λ24 = W5-6, P48 = W7) is the
pairing `README.md:132-137` prints, so the figure's row labels are the estate's.

The right panel prints 0, 57 and 127 over "Graded Cells (184 Total)". Those four numbers are the census's third-party
grid at `d37dce2d308c`: 184 cells dividing into 0 `stated`, 57 `present` and 127 `none`. The panel's bar labels are
"Stated of System", "Term Doing Other Work" and "Term Absent"; the census's words are `stated`, `present` and
`none`. §8 records the same divergence in the audit table's verdict column.

## 7. The Base-20 arithmetic block

The block at autotqft.txt:83-88 cites `lattice-architecture-delineation.pdf` §3.3 and states the divisibility
argument. Recomputed with Python integers over the same claim:

| N | 20^N | factorisation | 5^N | divides 2^k for any k ≤ 60 |
|---|---|---|---|---|
| 1 | 20 | 2^2 · 5 | 5 | no |
| 2 | 400 | 2^4 · 25 | 25 | no |
| 3 | 8,000 | 2^6 · 125 | 125 | no |
| 4 | 160,000 | 2^8 · 625 | 625 | no |
| 5 | 3,200,000 | 2^10 · 3,125 | 3,125 | no |
| 6 | 64,000,000 | 2^12 · 15,625 | 15,625 | no |

The arithmetic half of the block is correct and machine-checkable: 20 = 2^2 · 5, so 20^N = 2^(2N) · 5^N, and a
factor of 5 never appears in a power of 2. The block's companion claim, `log2 20 = 4.3219` bits per 20-level state
against a 3-bit glyph holding 8 states, also reproduces. Cell `ARITH` recomputes both and refuses the tree if the
table above stops matching.

What the block then concludes is a physical claim, and the estate labels it. `aevov/thermics` `STATUS.md:34` prints
the row "Base-20 qudit state space | H_20 = C^20 | declared", and `PATHWAY.md:72` prints the state-space row with
its status column reading `declared; the published statement of the substrate is in the estate's own dated corpus`.
No instrument committed here grades a substrate's metric compression loss in either direction, so this record
carries `ΔI_loss = 0` as the estate's declared reading and not as a measured value.

The cited document is a separate finding. `lattice-architecture-delineation.pdf` appears as a path in 0 files and as
a mention in 0 files across the six estate trees this record greps at their pinned commits (`aevov/auf-papers`
`bdaa4c5`, `aevov/physics-of-intelligence` `d37dce2d`, `aevov/neuronance` `aace12ba`, `aevov/thermics` `4b1de42b`,
`aevov/opensi` `aa7a156`, `aevov/qns-specification` `18092e5`). The copy this record read is 244,660
bytes, SHA-256 prefix `f8f2b33c6f4aece7`, 4 pages, Producer `Skia/PDF m143`, `CreationDate` 2026-12-01T17:18:28Z.
Its §3.3 heading reads "Why base 20, and why it is not a bit-width choice" at extraction line 118, and the
divisibility sentence is at line 121, so the notice's citation points at the right section. It is not committed
here and no pinned estate route carries it, so the arithmetic is re-derived above rather than quoted from it.

## 8. The notice's section 4: the eight-row audit

The table at autotqft.txt:106-130 has one row per condition. Column 2 restates the requirement, column 3 prints the
notice's verdict word and its reason. The estate's own requirement wording is the heading of each condition section
in `CONDITIONS.md` at `4b1de42b0f25`, and the four `SEC` rows are at `:202-205`.

| row | the notice's requirement wording | the estate's own wording | tokens added | tokens dropped | notice verdict word | this record's verdict, and its basis |
|---|---|---|---|---|---|---|
| C-1 | "Substrate physically carries the geometry it reasons over" (autotqft.txt:108) | "The substrate carries the geometry it reasons over" (`CONDITIONS.md:119`) | `physically` | `the` | Fails | not met: `substrate` 0 occurrences; `lattice` 100 and `topolog` 229, counted and graded `present` in §3 |
| C-2 | "Coherence is a variable of the machine's own state" (autotqft.txt:111) | "Coherence is a variable of the machine's own state" (`:138`) | none | none | Fails | not met: `kuramoto` 0, `coheren` 0, `phase lock` 0; `order parameter` 1 occurrence, graded `present` |
| C-3 | "Energy dissipation and metabolic boundary enter state equations" (autotqft.txt:114) | "Energy dissipation and a metabolic boundary enter the state equations" (`:159`) | none | `a`, `the` | Fails | not met: `dissipat` 0, `metabolic` 0; `energy` 81 and `boundary` 19, graded `present` |
| C-4 | "Entropy and thermal load of substrate field set behavioral regime" (autotqft.txt:117) | "Entropy and thermal load of the substrate's field set the behavioural regime" (`:176`) | `behavioral`, `substrate` | `behavioural`, `substrate's`, `the` ×2 | Fails | not met: `temperature` 0; `entropy` 32 and `thermal` 1, graded `present` |
| SEC-1 | "Mirror ratio M observable at substrate level (QMT active)" (autotqft.txt:120) | "The mirror ratio is measurable at substrate level, with the Quantum Mirror Operator active" (`:202`) | `m`, `observable`, `qmt` | `is`, `measurable`, `mirror`, `operator`, `quantum`, `the` ×2, `with` | Absent | not met: `mirror` 0 occurrences, graded `none` |
| SEC-2 | "Topological fixed point Z_M = 0 with Chern C = ±1 (χ → ∞)" (autotqft.txt:123) | "A topological fixed point Z_M = 0 with Chern number C = ±1 (the isomorphic synthesis condition)" (`:203`) | none | `a`, `condition`, `isomorphic`, `number`, `synthesis`, `the` | Absent | not met on the reading this record grades: `chern` 11 and `topological` 224 occurrences, graded `present`; `fixed point` 0 |
| SEC-3 | "Biological HRV coupling lane (F_TUNE) active" (autotqft.txt:126) | "The biological coupling lane is active, so a biological rhythm drives the substrate's phase" (`:204`) | `f`, `hrv`, `tune` | `a`, `biological`, `drives`, `is`, `phase`, `rhythm`, `so`, `substrate's`, `the` ×2 | Absent | not met: `eeg` 0, `meg` 0, `fmri` 0, `biological rhythm` 0, graded `none` |
| SEC-4 | "Mirror relation executed as native hardware primitive" (autotqft.txt:129) | "The mirror relation is executed as a hardware primitive rather than computed in software on a non-isomorphic substrate" (`:205`) | `native` | `a` ×2, `computed`, `in`, `is`, `non-isomorphic`, `on`, `rather`, `software`, `substrate`, `than`, `the` | Absent | not met: `hardware primitive` 0, `quantum hardware` 0, `qpu` 0, graded `none` |

The `added` and `dropped` columns are token multisets. Each text was case-folded, split on
`[A-Za-z][A-Za-z'-]*`, and the two counts subtracted, so `(F_TUNE)` contributes the tokens `f` and `tune` and
`Z_M = 0` contributes `z` and `m` on both sides of a row. Cell `AUDIT` re-derives both columns from the layer and
the pinned blob and refuses a row whose list stops matching; the columns are that read, not a description.

Three reads of this table.

One row, C-2, carries the estate's wording with no token change. Seven rows differ: C-1 adds one adverb and drops
one article; C-3 and SEC-2 only drop words, two and six tokens; C-4 respells one word and drops the possessive and
two articles; SEC-1 shortens the operator's name and substitutes an initialism; SEC-3 keeps `HRV`, which the
conditions file at `:204` does not print; SEC-4 adds `native` and drops the estate's second clause.

Those initialisms and short names are estate wording, but not from the file the notice cites. `HRV`, `F_TUNE`,
`QMT`, and the names 𝕄 observable, Z_M = 0 stable, F_TUNE coupled and Mirror Operator native are printed at
`aevov/physics-of-intelligence` `delineations/02-lbm-qualification-conditions.md:75-78` and at that repository's
`README.md:160-163`, two records of the same four conditions; `aevov/thermics` `CONDITIONS.md:202-205` carries
neither initialism. `delineations/02:81-88` is that file's section "A naming variant to expect", and it closes by
saying the variant is recorded rather than reconciled silently (`:88`). That section concerns a different variant,
SEC-1 glossed as "Mass observable" in a record a reader cannot fetch, so what this record borrows from it is the
estate's handling of variants, not a sanction of the notice's wording.

The verdict words divide 4 `Fails` and 4 `Absent`. The census the notice cites publishes `none`, `present` and
`stated`, and its §9 refuses the word `fails` for any party's system. This record states its verdicts as `not met`,
with the count each row rests on, and keeps the notice's words in the column above as what the notice printed. Cell
`REGISTER` grades the census's words, the nonzero counts and this record's `not met` column together, and refuses a
row that asserts an internal property the paper's text does not describe.

The "0 of 8" in the section heading (autotqft.txt:92) and the preamble's "autoTQFT records 0 of 8 conditions"
(autotqft.txt:96) are the reading this record cannot reproduce: the estate's stem rule over this paper's bytes
returns 5 `present` and 3 `none`, and `stated` 0. The preamble's other two figures, the commit `4b1de42b0f25` dated
Dec 14 2026 and the 226-row census, are correct; `VERIFICATION.md` §3 holds both reads.

## 9. The notice's section 5: the Fibonacci table, sourced

The table at autotqft.txt:137-147 sets the paper's bilayer proposal against the estate's token stack.

| element | the notice's estate cell | estate line | what this record can check |
|---|---|---|---|
| Role of Fibonacci Anyons | "Deterministic cryptographic execution primitive inside cr8OS / Neuronance WASM" | none | the string `deterministic cryptographic` occurs in 0 files and `execution primitive` in 0 files across the six pinned trees; the estate's own words for the same object are "Fibonacci pi/5 anyonic braiding" at `README.md:781` and the token construction in `token.rs` |
| Braiding Specification | "3-strand Fibonacci π/5 non-commutative braiding: τ_D (7 rounds) and τ_E (11 rounds)" | `README.md:147`, `:781-784`; `token.rs:10`, `:160`, `:183` | the round counts and the phase are published in prose and in source; this record re-reads them as stated values and runs nothing |
| Verification & Consensus | "Dual Kuramoto (R ≥ 0.60) + D3Q19 LBM (var < 0.01), BLAKE3-MAC, BIDC gossip" | `README.md:241`, `:109`, `:149`, `:17` | the thresholds are the estate's published instrument floors; `aevov/thermics` `STATUS.md:33` records the D3Q19-versus-D3Q27 divergence in the estate's own ladder |
| the artefact column | "TeNPy DMRG/ED modular S, T overlaps (~5.3% gap at λ = 0.9; limit open)" | the paper at lines 665, 670, 692-693, 3887 | agrees with the paper except for the omitted λ = 0.8 and the 7.5 % at λ = 1 |

## 10. The notice's section 6: prior art, naming, and the date reads

The paragraph at autotqft.txt:151-157 states the estate's naming position and a four-row timeline. Each date was
re-read on the route that owns it.

| the notice's row | the read | verdict |
|---|---|---|
| "Open SI (opensi.q and opensi.quantum via Quantum Name Service, aevov/qns-specification)" | `aevov/qns-specification` `README.md:107` at `18092e5` names both handles | agrees |
| "rather than an exclusive claim over conventional condensed-matter or agentic-discovery terminology" | the same naming position the Uspace notice prints, and the position `README.md` §12 follows | agrees |
| "Quantum Mirror Theory (DOI 10.5281/zenodo.18407686, Jan 28, 2026)" | the deposit's `publication_date` is 2026-01-28 and its `created` is 2026-01-28T22:54:28Z | agrees |
| "aevov/neuronance (Sep 14, 2026)" | GitHub `created_at` 2026-09-14T03:18:49Z | agrees |
| "aevov/thermics and C-06-si-condition-census.md (Dec 14, 2026)" | `CONDITIONS.md` at `4b1de42b0f25`, author instant 2026-12-14T03:00:40Z; the census at `d37dce2d308c` | agrees |
| "aevov/opensi (Dec 15, 2026)" | GitHub `created_at` for `aevov/opensi` is 2026-12-14T06:16:08Z, `pushed_at` 2026-12-19T00:08:51Z | diverges by one day: the repository was created on the 14th |
| "arXiv:2612.49146v1 (Dec 30, 2026)" | Atom `<published>2026-12-30T18:57:32Z`, abs `citation_date` 2026/12/30 | agrees |

Every estate anchor in that list predates the artefact. `PRIORITY.md` §1.1 carries the day counts, and cell
`PRIORITY` recomputes each one from the two date strings rather than from the notice's arithmetic.

The timeline omits the routes that date the estate's own anyon claim, which is the one the notice's matrix asserts
as live at autotqft.txt:72-73. Read 2026-12-31 against the artefact's publication date, the earliest public estate
route that names anyonic braiding is `aevov/afolabi-unified-framework` at `8a7e38f78b44`, 2026-05-17T01:23:55Z,
227 days before the artefact; `aevov/Afolabi-LBM-170B-Lattice` follows at its initial commit of 2026-05-19 with
"AFT-Q (Anyonic Field Theory)" at `README.md:26`. The earliest route that prints the construction the notice names
— 3-strand Fibonacci π/5 braid tokens with τ_D at 7 rounds and τ_E at 11 — is `aevov/neuronance` at its initial
commit `a946444d5987`, 2026-09-14T03:40:28Z, 107 days before the artefact and the same calendar date the notice's
own §6 timeline prints for that repository. The committed Rust is `wave4-wasm/src/token.rs`, 7,482 bytes at blob
`3eb47ce594947e0f`, whose `const BRAID_PHASE: f64 = PI / 5.0;` at line 10 and round counts at lines 160 and 183 are
the same bytes this record quotes from `aace12ba246b`. `PRIORITY.md` §1.1 carries the table and
`VERIFICATION.md` §10 the reads behind it.

Two omissions cut the other way and are recorded as such. The notice's earliest row, the Quantum Mirror Theory
deposit of 2026-01-28, cannot carry the anyon claim: the deposit's file `QUANTUM_MIRROR_THEORY.md` (67,809 bytes,
SHA-256 prefix `0507542c0f8fd5c9`, read 2026-12-31) prints `anyon` 0 times. And the estate's own web surface,
which is where the construction is deployed, is dated after the artefact: the root document read at
2026-12-31T13:07:43Z is 2,218,373 bytes at SHA-256 prefix `83a0c3afce4e24e5`, it titles itself "Aevov Network ·
Human/AI Social Mesh Desktop", and it prints `anyon` 95 times with `window.AnyonicVFS` at page line 569. Its
`_computeBraidToken` at page lines 469-477 hashes `meshId + ':anyonic-braid:' + Math.floor(Date.now() / 60000)`
into 32 bits, so the served page is a minute-rolled mesh key and not the π/5 braid in the Rust file; `Math.PI / 5`
occurs 0 times there. No third-party capture of the site predating the artefact was obtainable, two requests to
`web.archive.org/cdx` returning HTTP 429, so this record claims no site date earlier than its own read. The
hostname's certificate log reaches 2020-03-02 across 158 entries, which dates the name and not the content.

## 11. The register, kept apart

The notice prints four verdict words the census does not publish (`Fails`, `Absent`) and one legend label the estate
does not print anywhere (`Wave 4 Sync Gate`). This record quotes them as the notice's words and states its own
verdicts in the census's register plus `not met`, the same handling `NOTICE.md` §5 applies to the Uspace notice.
`STATUS.md` §6 records that amending the estate's published PDFs is the owner's decision, not this record's.

## 12. What this notice does not say, and what this record adds

- The notice does not claim the estate's substrate satisfies the eight conditions in operation. Its matrix prints
  "8 of 8 conditions specified", which is a statement about a file, and the estate's own status lines put four of
  the eight at `declared, not graded`.
- The notice does not name a hardware operation as performed by anyone. Its SEC-4 row says the mirror relation is
  not the artefact's execution mode; it does not state that the estate executes one, and neither does this record.
- The notice verifies none of the paper's numbers, and neither does this record: the 26 and 52 anyon counts, the
  5.3 % and 7.5 % gaps and the 60 GiB job limit are the paper's figures, read from its text layer.
- The notice does not supersede `aevov/opensi`'s designation record or the C-06 census, and neither cites it yet.
- What this record adds is the measurement the notice does not carry: the stem census over the paper's bytes (§3),
  the vocabulary table in `PRIORITY.md` §3, the divisibility recomputation (§7), the figure-bar comparison against
  the estate's two published number sets (§6), the six date reads in §10, and the five anyon routes with their day
  counts in `PRIORITY.md` §1.1, which put the estate's anyonic naming 227 days and its π/5 Rust implementation 107
  days before the artefact. The same section carries the two reads that cut against the estate: the Zenodo deposit
  the notice puts first names no anyon, and the estate's web surface is dated one day after the artefact.
