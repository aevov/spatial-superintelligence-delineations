# Status of this record

Part of [Uspace and autoTQFT vs. Open SI: the delineation notices, audited](README.md). This file carries the stamps, the gate
results, the reproduction commands, and the work this record leaves undone. Author: Babatope Afolabi · WPWakanda
LLC d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.

## 1. The record

| | |
|---|---|
| repository | `aevov/spatial-superintelligence-delineations` |
| version | 1.1 |
| designated documents | the Uspace notice at its second revision, `docs/uspace-arxiv-2612-41456-vs-opensi-delineation-v2.pdf`, and the autoTQFT notice at its first, `docs/autotqft-arxiv-2612-49146-vs-opensi-delineation.pdf`, both in `README.md` §2 |
| notice reference dates | 2026-12-28, the date the Uspace notice's §1 places the artefact's submission on, and 2026-12-31, the autoTQFT notice's printed dateline |
| built | 2026-12-29, from the reads in §4; extended 2026-12-31 with the autoTQFT notice, its artefact reads, and the anyon priority routes |
| rendering | `https://huggingface.co/spaces/wpwakanda/spatial-delineations` |
| licence | CC BY 4.0 for the documents and the checker, `LICENSE` §1 and §2 |

## 2. Gate

The instrument is `check_delineations.py`, committed in this repository.

| run | what it does |
|---|---|
| `python3 -I check_delineations.py` | 21 cells, offline, 0 findings, 6 named skips |
| `python3 -I check_delineations.py --selftest` | 33 edits over all 21 cells — `STEMS`, `LOCATORS` (3), `QUOTES`, `CITATION`, `LICENSE`, `BOUNDARY` (3), `FILES` and `PINS` carried more than once — each refused by the cell that grades it |
| `python3 -I check_delineations.py --pins ..` | re-reads the nine estate commits in `VERIFICATION.md` §3, the blob behind every span in `docs/estate-quotes.txt`, both estate columns of `PRIORITY.md` §3, and the anyon route blobs and instants of `VERIFICATION.md` §10 |
| `python3 -I check_delineations.py --net` | re-reads the arXiv surfaces, the GitHub repository API and the Zenodo record behind `VERIFICATION.md` §1, §1.1 and §8, the certificate history and the served bytes of `VERIFICATION.md` §10, and re-derives the text layers of both notices |
| `python3 -I check_delineations.py --census` | re-derives the blocks in `NOTICE.md` §4 and `AUTOTQFT.md` §3 from the papers' bytes and re-counts both artefact columns of `PRIORITY.md` §3 |
| `python3 -I check_delineations.py --cascade` | prints the six rungs recomputed from `math.pi` and `math.factorial` against `README.md` §7 and the estate's own ladder table |
| `python3 -I check_delineations.py --manifest` | prints the cell list, the file inventory and the pinned counts |

The recorded outputs, with their stamps, are in §5. A reader who wants to see a cell fail runs `--selftest`;
the cell names in that output are the cell names in this record's prose.

## 3. What a reviewer runs

```sh
git clone https://github.com/aevov/spatial-superintelligence-delineations
cd spatial-superintelligence-delineations
python3 -I check_delineations.py --manifest
python3 -I check_delineations.py
python3 -I check_delineations.py --selftest
```

No credential, no network and no other repository is needed for those three. The flags in §2 that do reach
outside take the local clone roots as arguments, so the reviewer's own paths never enter the record.

## 4. Read stamps

| what was read | value | when |
|---|---|---|
| the designated notice and its text layer | 239,867 and 12,188 bytes, 4 pages, digests in `README.md` §2 | 2026-12-29T10:29:40Z |
| the second designated notice and its text layer | 292,426 and 9,201 bytes, 3 pages, digests in `README.md` §2 | 2026-12-31T14:33:52Z |
| arXiv abstract page | HTTP 200, 43,036 bytes, prefix `a518f2086fcfe555` | 2026-12-29T05:19Z |
| arXiv Atom API | HTTP 200, 3,538 bytes, `<published>2026-12-24T18:59:56Z` | 2026-12-29T05:17:33Z |
| arXiv v1 PDF | HTTP 200, 5,277,589 bytes, prefix `d2aa58acb5012233`, 21 pages | 2026-12-29T05:17Z |
| the graded text of the paper | 100,123 bytes, 3,698 `\n`-delimited fields, prefix `08a38e5ffb370f77` | same |
| arXiv:2612.49146 abs page and Atom API | 42,515 bytes prefix `27f888d9cf29a68c`; 3,189 bytes `<published>2026-12-30T18:57:32Z`, five authors, one version | 2026-12-31T13:42:56Z and 13:43:01Z |
| arXiv:2612.49146 v1 PDF and graded text | 1,172,256 bytes, 46 pages; text 208,883 bytes, 6,235 fields, prefix `540fa27c0945605d` | 2026-12-31T13:43:18Z |
| `https://aevov.com/` served document | HTTP 200, 2,218,373 bytes, prefix `83a0c3afce4e24e5`, `anyon` 95 times case-insensitively | 2026-12-31T13:07:43Z |
| `crt.sh` history for `aevov.com` | 158 log entries, earliest `not_before` 2020-03-02 | 2026-12-31 |
| `aevov/thermics` `CONDITIONS.md` | 33,232 bytes at `4b1de42b0f25`, author instant 2026-12-14T03:00:40Z | 2026-12-29T05:55:31Z |
| `aevov/physics-of-intelligence` `comparisons/C-06-si-condition-census.md` | 56,796 bytes at `d37dce2d308c`, 226 published lines | same |
| `aevov/auf-papers` ETO and declaration | 173,298 and 679,941 bytes at `bdaa4c54e6b3` | same |
| `aevov/auf-papers` tier document | 8,506 bytes at `38f6b02dfe14` | same |
| `aevov/neuronance-…` `README.md` | 74,242 bytes at `aace12ba246b` | same |
| `aevov/opensi` `DESIGNATION.md` | 8,681 bytes at `aa7a1563f2d8` | same |
| `aevov/qns-specification` `README.md:107` | names `opensi.q` and `opensi.quantum`, at `18092e5be12b` | same |
| `aevov/physics-of-intelligence` `delineations/` | 8 files and `README.md`, tip `5bd1efcb801d`, index line 3 | same |
| `aevov/neuronance-…` repository creation | 2026-09-14T03:18:49Z | 2026-12-29T05:14Z |

The notice's first revision, 184,882 bytes at `CreationDate` 2026-12-29T03:55:01Z, is not committed here and is
graded by no cell; `README.md` §2 records it as superseded, and the estate-verification marks this record drew
against it are not carried forward.

## 5. Recorded instrument output

Every line below is the last line of that run's stdout, copied rather than retyped. Python 3.12.3, `python3 -I`.

| run | last stdout line | stamp |
|---|---|---|
| `python3 -I check_delineations.py` | `PASS 0 findings, 6 named skip(s)` | 2026-12-31T14:37:34Z |
| `python3 -I check_delineations.py --selftest` | `SELFTEST PASS: 33 of 33 edits refused, 21 cells exercised, 0 failures` | 2026-12-31T14:37:34Z |
| `python3 -I check_delineations.py --manifest` | `cells=21 …`, `mutants=33`, `pinned=9 arxiv_fields=3698 stems=36 word=15`, 16 `file` lines | 2026-12-31T14:37:40Z |
| `python3 -I check_delineations.py --pins ..` | `PASS 0 findings, 2 named skip(s)` | 2026-12-31T14:37:40Z |
| `... --pins .. --net` | `PASS 0 findings, 3 named skip(s)`, one being `SKIP PINS: crt.sh could not be read (HTTP Error 502: Bad Gateway), so the certificate history was not re-derived` | 2026-12-31T14:37:42Z |
| `... --pins .. --net --census` | `PASS 0 findings, 0 named skip(s)` | 2026-12-31T14:38:25Z |
| `... --pins .. --net --census --cascade` | `PASS 0 findings, 1 named skip(s)`, after the six-rung readout whose Λ24 line reads `+11.94 % from the theorem` | 2026-12-31T14:38:41Z |

The estate root in those runs is the directory holding the eight clones named in `CONNECTIONS.md`; the flags take
it as an argument, so no absolute path enters this record. Two of the added edits fall on [LICENSE](LICENSE): one replaces the committed text-layer path with the superseded
revision's, which the `LOCATORS` cell refuses because that file is not in the record, and one drops `PRIORITY.md` from
the licence's section 1 list, which the `LICENSE` cell refuses because the record commits that document. The offline
run's six named skips are
`PINS: the estate, arXiv and paper reads are not run` and five `PACK` skips, one for each artefact or estate
column the `--census` and `--pins` reads re-count. `--pins` alone clears three of the five, `--census` clears the
last two. The `--net` runs reach `crt.sh` for the certificate history of `VERIFICATION.md` §10. That service
moves and rate-limits: one run at 2026-12-31T14:36:33Z read 160 log entries against the 158 the record states,
which the gate names as a skip because the earliest `not_before` still matches, and the runs above met
`HTTP Error 502: Bad Gateway`, recorded as the skip printed there rather than as a finding, because the log is a
moving surface and the record's own read of it is dated in `VERIFICATION.md` §10.

### 5.1 The Space that renders this record

`spaces/wpwakanda/spatial-delineations` is a static Space whose 14 pages carry the nine documents of §1, built by
that lane's `make_space.py` out of the record read at one commit of this repository, and graded by that lane's
`check_space.py` over the built tree. The Hub card is uploaded there under the name `README.md`, so the lane keeps
its local copy as `hub-card.md`. Each publish writes two Hub commits, one for the card and one for the tree, and the
card names the record commit its build took, so the pin a reader needs is printed on the Space rather than copied
into this table. Three earlier commits of this repository, built from the notice's first revision, were replaced and
are not published; a bundle of that history is held on the build host. The 2026-12-29 build of 13 pages over eight
documents was superseded on 2026-12-31 by the current build, which adds `AUTOTQFT.md`.

| read | last stdout line | stamp |
|---|---|---|
| `python3 -I check_space.py` | `SPATIAL-DELINEATIONS SPACE PASS: 0 findings over 18 files` | 2026-12-31T14:50:49Z |
| `python3 -I check_space.py --selftest` | `SPATIAL-DELINEATIONS SPACE selftest PASS: 9 cells graded, 15 mutants, 0 failures` | 2026-12-31T14:50:56Z |
| `python3 -I check_space.py --served` | `SPATIAL-DELINEATIONS SPACE served PASS: 19 routes, 0 unread, 0 drift` | 2026-12-31T14:50:45Z |

The served run is the byte comparison against the published Space: 19 routes, 18 of them the paths that build plans
and one the root document, with 0 paths unread and 0 differing from the tree. The build takes the record at a commit
of its working tree and refuses a dirty tree, so the figures on the pages are the figures in the commit the card
names, and `README.md` §11 counts the lines those pages render.

## 6. Work not done here

- No sibling estate repository cites this record. `aevov/opensi`'s holder inventory, `aevov/thermics`,
  `aevov/physics-of-intelligence` `comparisons/C-06` and `aevov/ten-commandments-of-intelligence` do not name
  it, and this record does not edit them.
- The notice's register words `None` and `Absent` are recorded against the census's own vocabulary
  (`none`, `present`, `stated`), not corrected in the notice. Amending the estate's published PDF is the owner's
  call.
- The Λ24 density is not corrected anywhere. `README.md` §7 counts the reach: one occurrence each in 3 of the
  64 PDFs at `aevov/auf-papers` tip, one at `aevov/neuronance` `README.md:136`, one in the notice. The value
  `0.00192` is printed in none of them. Correcting four published surfaces, and the Space renderings of two of
  them, is a decision for the owner.
- `aevov/physics-of-intelligence` `delineations/README.md:3` prints "Seven papers" while the directory holds
  eight. Recorded in `CONNECTIONS.md` §2, not amended.
- C-06's instrument is not in its repository. `CONNECTIONS.md` and `NOTICE.md` §4 carry the stem lists this
  record uses so this artefact's read is reproducible; the other 23 remain reproducible only from the rows
  C-06 publishes.
- The `--census` read needs the paper's bytes, which are not committed here for licence reasons
  (`REFERENCES.md` §5). A reviewer fetches them with the command in `VERIFICATION.md` §7.
