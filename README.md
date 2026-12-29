# Uspace vs. Open SI: the delineation notice, audited

The estate's delineation notice of 2026-12-28 sets a third-party paper, arXiv:2612.41456 ("Uspace"), against the
estate's own definition of Spatial Intelligence, its eight physical conditions, and the lattice cascade its Wave
ladder is set on. This repository is the record of that notice at its current revision: the document at its own
digest, the estate documents whose words it quotes, a fresh run of the estate's condition census over the paper it
audits, a count of the substrate vocabulary in that paper's full text, the estate's dated priority against the
paper's single public date, and the arithmetic behind the density column. Author: Babatope Afolabi · WPWakanda LLC
d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.

The conclusion is stated here rather than left to a reader: the artefact meets 0 of the 8 conditions, it carries no
lattice, packing, phase-order or substrate claim anywhere in its published text, and every estate anchor that
defines those requirements predates the artefact. This record does not verify the artefact's benchmark numbers. It
prints them only to say what they measure, which is task accuracy on a visual regression, not coherence of a
substrate.

The instrument is [`check_delineations.py`](check_delineations.py). It has 18 cells, runs offline over the files
committed here, and every figure in this README is one of its reads rather than a typed value. The mutation run is
`python3 -I check_delineations.py --selftest`; the recorded result is in [STATUS.md](STATUS.md) §2.

## 1. The six things this record measures

| # | What was checked | Read | Where |
|---|---|---|---|
| 1 | The notice's eight condition rows against the estate's own conditions file | the estate's status label reproduces in all 8 rows, 3 are shortened, and C-4 prints a Wave 4 attribution the estate's own C-4 line does not | [NOTICE.md](NOTICE.md) §5 |
| 2 | The subject paper against the census's stem lists and against the substrate vocabulary | 0 of 8 conditions carry any stem occurrence, and 18 of the 19 counted strings occur 0 times, over 100,123 bytes | [NOTICE.md](NOTICE.md) §4, [PRIORITY.md](PRIORITY.md) §3 |
| 3 | The estate's priority, by date | the earliest estate anchor reads 341 days before the artefact's arXiv publication, and the four-layer definition commit 203 days | [PRIORITY.md](PRIORITY.md) §1 |
| 4 | The density column the estate's ladder prints, against the closed forms | 4 of 6 rows match the theorem to the printed 4 decimals, 1 row does not, 1 row states no closed form | [README.md](README.md) §7 |
| 5 | The notice's audit register against the register the estate's census publishes | the notice prints `None` on 4 rows and `Absent` on 4; the census publishes `none`, `present`, `stated` | [NOTICE.md](NOTICE.md) §5 |
| 6 | The four-layer list against the two documents the notice cites for it | the field names are the declaration's, the model letters are the tier document's, and the notice's own cited paper prints a different four | [README.md](README.md) §8 |

Finding 4 and finding 6 are corrections to the estate's own surfaces, and they are recorded here rather than
silently applied, which is rule 4 of `aevov/physics-of-intelligence` `delineations/README.md`: a variant in the
estate's surfaces is recorded, not reconciled without saying so.

## 2. The designated document

| | |
|---|---|
| file | `docs/uspace-arxiv-2612-41456-vs-opensi-delineation-v2.pdf` |
| title as printed | "Formal Architectural Delineation: Uspace (arXiv:2612.41456) vs. Open SI (opensi.q)" |
| header line | "WPWAKANDA LLC D/B/A AEVOV CORPORATION · TECHNICAL DELINEATION & PRIORITY DOSSIER"; footer "USPACE (ARXIV:2612.41456) VS. OPEN SI (OPENSI.Q) DELINEATION — WPWAKANDA LLC D/B/A AEVOV CORPORATION" |
| dateline as printed | none; the document carries a figure caption dated 2026-12-14 and a timeline row dated 2026-12-23 / 28 for the artefact |
| bytes | 239,867 |
| SHA-256 | `3f84e4b8f3c478efb5901a3bed70b5c956f217c5da7f75de4a70efbfcc0a36aa` |
| pages | 4, 612 × 792 pt (US letter) |
| PDF metadata | Producer `ReportLab PDF Library - (opensource)`, version 1.4, `CreationDate` and `ModDate` both `Mon Dec 28 20:01:12 2026 PST` = 2026-12-29T04:01:12Z, Title `(anonymous)`, Author `(anonymous)`, no form fields, no JavaScript, not encrypted |
| committed text layer | `docs/uspace-v2.txt`, 12,188 bytes, SHA-256 `e0309d7e283419635f4ec3e41b354c890673ebbe5ce9725e7d115e50667e9d52`, produced with `pdftotext -layout` |
| text-layer field count | 204 `\n`-delimited fields, 203 newlines, the final byte a form feed |
| committed line counts | `docs/uspace-v2.txt` 203 lines, `docs/estate-quotes.txt` 163 lines, 19 stored quotations; cell `FILES` compares every line count in section 11 to the newline count of the file on disk |
| read from | the file the owner placed in the Downloads directory of their machine on 2026-12-29; the absolute path is not carried in this public record |
| superseded revision | the notice's first revision, 184,882 bytes, SHA-256 `2f61ff1a91541ba390ed56c5beb02971076eeabbcdb9e56facde7453de3ab227`, `CreationDate` 2026-12-29T03:55:01Z, is not committed here. It printed a lattice-cascade table this revision moves to `aevov/neuronance`, and it carried the dating line quoted in section 9. Section 7 keeps its density column because the estate's own ladder prints the same six figures |

Cell `DOCS` re-runs `pdftotext -layout` on the committed PDF and compares the bytes to the committed text layer, so
a text layer that drifts from its own document fails the gate instead of quietly supporting the prose.

## 3. Priority, and the requirement the artefact does not reach

The estate defined four-layer Spatial Intelligence at `aevov/auf-papers` commit `bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c`
on 2026-06-04, 203 days before the artefact's arXiv record was published. Its Quantum Mirror Theory deposit carries
the registrar's `publication_date` 2026-01-28 with the creator `Afolabi, Babatope`, 330 days before. Its `qns-specification`
repository was created 2026-01-17, 341 days before. [PRIORITY.md](PRIORITY.md) §1 gives each anchor with the route
the date was read from and the arithmetic, and cell `PRIORITY` recomputes every day count from those two strings.

The requirement side is in [PRIORITY.md](PRIORITY.md) §2 and §3. The estate's Wave floors are set on the lattice
cascade `P48 → Λ24 → E8 → D4 → A2 → S1`, which `aevov/neuronance` `README.md:128` at `aace12ba246b` states as "the
provably optimal sphere packings in their respective dimensions". The artefact's text carries `lattice` 0 times,
`packing` 0 times, `sphere packing` 0 times, `substrate` 0 times, `Kuramoto` 0 times, `mirror` 0 times, `Chern` 0
times, `entropy` 0 times and `D3Q19` 0 times in 100,123 bytes, against 8, 5, 4, 25, 16, 8, 3, 7 and 1 occurrences in
the estate's 33,232-byte conditions file. The word `dimension` occurs once, at line 2185 of the text layer, where a
camera head projects an output to 2048 dimensions. An artefact with no packing claim in any dimension has no route
to a rung above the two-dimensional case, so the estate's Wave 4 and higher floors are not reached by it.

## 4. The eight conditions, as this record states them

| | `CONDITIONS.md` at `4b1de42b0f25` prints | this record's verdict for the artefact | what the verdict rests on |
|---|---|---|---|
| C-1 | `Status. declared.` (line 135) | not met | depth and pose are decoded by prediction heads from hidden states; `substrate` 0 occurrences, `lattice` 0 |
| C-2 | `Status. implemented in the Wave 4 runner ...; declared as the substrate's native dynamics` (lines 154-155) | not met | the temporal link is made by transformer blocks; `kuramoto` 0, `coheren` 0, `order parameter` 0, `phase lock` 0 |
| C-3 | `Status. declared; the energy-conversion side carries a published bound` (lines 173-174) | not met | per-frame wall-clock time is reported as an efficiency figure; `dissipat` 0, `metabolic` 0, `free energy` 0 |
| C-4 | `Status. implemented in the runner, where thermal load sets temperature, entropy sets difficulty and density sets the category` (lines 190-191) | not met | behaviour is set by the training objective and the data mixture; `entropy` 0, `thermal` 0, `temperature` 0 |
| SEC-1 | `declared, not graded` (line 202) | not met | `mirror` 0, `quantum mirror` 0, `mirror ratio` 0 |
| SEC-2 | `declared, not graded` (line 203) | not met | `chern` 0, `fixed point` 0, `topological` 0 |
| SEC-3 | `declared, not graded; measurement path external-declared` (line 204) | not met | the inputs are video frames and text; `eeg` 0, `meg` 0, `fmri` 0, `neural oscillat` 0 |
| SEC-4 | `declared, not graded` (line 205) | not met | the artefact is a model running on commodity accelerators; `hardware primitive` 0, `quantum hardware` 0, `qpu` 0 |

`not met` in this table is a verdict on the description the artefact publishes, which is the only thing a reader of
a page can check, and each row names the count it was read from. Nothing in the notice or this record promotes an
estate condition to `graded`: four of the eight are labelled `declared, not graded` in the estate's own file, and
this record repeats that label rather than rounding it up. Cell `AUDIT` re-reads the estate's status strings from the
committed quotations and refuses the tree if a row stops matching. Cell `REGISTER` grades the census's words, the
estate rows' nonzero counts and this record's `not met` column together, refuses the tree if any row of this record
carries a verification mark against one of the artefact's scores, and refuses a row that asserts an internal
property the artefact's text does not describe.

## 5. The register the verdicts use

The census the notice cites, `aevov/physics-of-intelligence` `comparisons/C-06-si-condition-census.md` at commit
`d37dce2d308c`, publishes three verdicts — `none`, `present`, `stated` — and its §9 states the limit of that read:

> It does not claim any party's system fails the conditions. It grades descriptions. A `none` cell says the
> artefact does not state the condition, which is the only thing a reader of a page can check.

That limit is about what a description can show, and this record stays inside it: every verdict above names a count
in the artefact's published text. Inside that limit the result is not close. The census's own estate rows return 4
`stated` and 12 `present` cells over 16, and its 184 third-party cells return 0 `stated` and 57 `present`. The
artefact returns 0 `stated`, 0 `present` and 8 `none`. Cell `REGISTER` grades the census's words, the estate rows'
nonzero counts and this record's `not met` column together, and refuses a row that asserts an internal property the
artefact does not describe.

## 6. The census read, run on this artefact

C-06 grades 23 third-party artefacts and the estate's two own-record rows. Uspace is not among them. The paper was
read with the stem lists the census's own rows publish and this record's whole-word set, both committed in
`check_delineations.py`; the derived block is in [NOTICE.md](NOTICE.md) §4 and reproduces as
`python3 -I check_delineations.py --census`.

| | read |
|---|---|
| cells graded | 8 |
| cells with any stem occurrence | 0 |
| verdicts | `none` × 8 |
| stems counted | 36 across the 8 conditions, of which 15 match as whole words |
| packing and substrate strings counted | 19, of which 18 read 0 occurrences; the single nonzero is `dimension` at 1 |
| third-party artefacts in C-06 | 23, over 184 third-party cells dividing into 127 `none`, 57 `present`, 0 `stated` |
| estate rows in C-06 | 2, returning 4 `stated` and 12 `present` |
| Uspace's place | a 24th third-party artefact, joining the 23 that state no condition |

The word `phase` occurs 0 times in the paper's text, so this result does not depend on the choice of stems.

## 7. The lattice cascade, recomputed

`aevov/neuronance` `README.md:130-137` at `aace12ba246b` prints six densities, and the notice's first revision
printed the same six against the Wave levels. Against the closed forms the named theorems give:

| rung | dim | printed | closed form | re-derived | verdict |
|---|---|---|---|---|---|
| S1 | 1 | 1.0000 | trivial | 1.0000000000 | equal |
| A2 | 2 | 0.9069 | π / √12 | 0.9068996821 | equal to the printed precision |
| D4 | 4 | 0.6169 | π² / 16 | 0.6168502751 | equal to the printed precision |
| E8 | 8 | 0.2537 | π⁴ / 384 | 0.2536695079 | equal to the printed precision |
| Λ24 | 24 | 0.00216 | π¹² / 12! | 0.0019295743 | printed value is 11.94 % above the theorem |
| P48 | 48 | < 0.00001 | none printed | not re-derived | ungraded: no closed form or bound is named |

The Λ24 row is not a defect of this notice alone. `0.00216` is printed once each in 3 of the 64 PDFs at the tip
of `aevov/auf-papers`, once at `aevov/neuronance` `README.md:136`, and once in the notice's superseded revision. The
value `0.00192` is printed in none of them. Whether to correct the estate's own surfaces belongs to the owner;
[STATUS.md](STATUS.md) §5 states it as an open decision with its reach counted.

## 8. The four-layer naming, and which document says what

The notice attributes a four-layer list to two documents at once. The two documents do not print the same list.

| layer | the notice's §1 | `Embodied_Thermodynamic_Organism.pdf` §4.3 | `LBM_Definition_Declaration.pdf` | tier document §4 |
|---|---|---|---|---|
| 1 | cranial neural field (LBM) | Neural layer (LBM-170B substrate) | the cranial neural field | Tier 1 Basic Mode (LBM) |
| 2 | enteric neural field (LMM) | not a layer of §4.3 | the enteric neural field | Tier 2 Enhanced Mode (LMM) |
| 3 | somatic interoceptive field (LSM) | Somatic layer | the somatic interoceptive field | Tier 3 Spatial Mode (LSM) |
| 4 | full-body electromagnetic field (LCM) | Electromagnetic layer | the full-body electromagnetic field | Tier 4 Consciousness Mode (LCM) |
| 5 | — | Metabolic layer | — | — |
| lock | — | — | SEC Extended layer, when all four phase-lock | — |

The field names are the declaration's, verbatim. The four model letters are the tier document's §4, which the
notice does not cite. ETO §4.3's four are Neural, Somatic, Electromagnetic and Metabolic: it has no enteric layer,
and where the notice's list has an enteric field the paper has a metabolic one. The notice's one quoted sentence
from ETO, "No current robotic or software system implements all four sovereign spatial layers as described", is the
bound the estate carries and is quoted in [VERIFICATION.md](VERIFICATION.md) §4 beside both spellings.
`aevov/opensi` `README.md:20-21` already keeps the two documents apart, one row each; this record follows that file
rather than the notice's combined sentence.

## 9. The dating line

The notice's subject-artefact paragraph reads "Uspace-4B / Uspace-9B, Yiran Guan et al., submitted December 28,
2026". The arXiv record prints one date, `<published>2026-12-24T18:59:56Z</published>`, with a single version, v1.
The notice's timeline row prints "2026-12-23 / 28" for the same artefact. This record prints the notice's dating as
it stands and the arXiv read beside it, and dates neither one for the other. Cell `DATES` refuses the tree if the
arXiv stamp stops appearing beside the notice's line.

## 10. What this record does not claim

- It grades a published description. Every verdict names a count in the artefact's own text layer or a field the
  artefact's own paper prints, and this record does not state what its implementation does beyond that text.
- It does not verify the artefact's benchmark numbers. It repeats none of them as an estate figure; the notice's
  own §2 table prints them as "External task accuracy" and "External geometric loss", and section 3 of
  [VERIFICATION.md](VERIFICATION.md) records that the estate publishes no threshold for either benchmark.
- It does not grade any of the estate's eight conditions in operation. Four of them are labelled `declared, not
  graded` in the estate's file, and this record repeats that label rather than rounding it up.
- It does not assert that any substrate executes a mirror relation in hardware, holds a topological fixed point, or
  phase-locks to a biological rhythm. No instrument committed here grades such an operation, so none is claimed
  here, in either direction.
- It does not supersede the notice, the census, or `aevov/opensi`'s designation record. It is a dated audit of the
  notice and the estate documents it quotes, and it places the estate's priority on measured routes.

## 11. Files in this record

| file | what it is | lines |
|---|---|---|
| `docs/uspace-arxiv-2612-41456-vs-opensi-delineation-v2.pdf` | the designated notice, 4 pages | — |
| `docs/uspace-v2.txt` | its committed text layer, 204 fields | 203 |
| `docs/estate-quotes.txt` | estate quotations with their repository, commit and span | 163 |
| [README.md](README.md) | this file | 210 |
| [PRIORITY.md](PRIORITY.md) | the dated estate anchors, the dimension requirement, the vocabulary count, the naming table | 128 |
| [NOTICE.md](NOTICE.md) | the notice read row by row: header strip, §1 to §5, the audit table, the derived census block | 263 |
| [VERIFICATION.md](VERIFICATION.md) | the dated external reads: arXiv abs, API, the paper PDF, the Zenodo registrar, the repository creation dates, the estate documents, the density arithmetic | 242 |
| [CONNECTIONS.md](CONNECTIONS.md) | the estate records this notice sits among, with their pins | 80 |
| [REFERENCES.md](REFERENCES.md) | routes, quotes with locators, the grading rules this record inherits, licence position | 113 |
| [STATUS.md](STATUS.md) | read stamps, gate results, the Space that renders this record, what is not done here | 133 |
| `check_delineations.py` | the instrument: 18 cells, the committed reads, the mutation selftest | 2405 |
| `LICENSE` | CC BY 4.0 | 69 |
| `CITATION.bib` | 9 entries for the notice, the paper, and the estate documents it quotes | 146 |
