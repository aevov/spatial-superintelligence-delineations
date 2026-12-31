# Verification reads

Part of [Uspace and autoTQFT vs. Open SI: the delineation notices, audited](README.md). Every value in this file was read on
the date printed beside it, from the route printed in the same row. Nothing here is copied from the notice
without a second read of the document the notice cites. Author: Babatope Afolabi · WPWakanda LLC d/b/a Aevov
Corporation. ORCID 0009-0002-9146-2587.

## 1. The subject artefact, read at arXiv

| read | value | stamp |
|---|---|---|
| abstract page | HTTP 200, 43,036 bytes, SHA-256 prefix `a518f2086fcfe555` | 2026-12-29T05:19Z |
| title, as the page prints it | "One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction" | same |
| authors, in page order | Guan, Yiran; Wang, Cheng; Liu, Yuhan; Fu, Pei; Luo, Zhenbo; Luan, Jian; Liang, Dingkang; Bai, Xiang | same |
| subject | cs.CV, primary | same |
| submission line | "Submitted on 24 Dec 2026", one version `[v1]` | same |
| Atom API record | HTTP 200, 3,538 bytes, `<published>2026-12-24T18:59:56Z</published>`, `<updated>` the same, `primary_category term="cs.CV"` | 2026-12-29T05:17:33Z |
| licence field | `http://arxiv.org/licenses/nonexclusive-distrib/1.0/` | same |
| v1 PDF | HTTP 200, 5,277,589 bytes, SHA-256 prefix `d2aa58acb5012233` | same |
| v1 PDF metadata | 21 pages, 612 × 792 pt, Creator `arXiv GenPDF (tex2pdf:0c2653b)`, Producer `pikepdf 8.15.1`, PDF 1.7, no form fields, no JavaScript, not encrypted, no `/CreationDate` printed by `pdfinfo` | same |
| graded text layer | `pdftotext` of the v1 PDF: 100,123 bytes, SHA-256 `08a38e5ffb370f77869298cf934d83ef35c2eebcae0af3d6ddfe4a2f6273d9e6`, 3,697 newlines giving 3,698 `\n`-delimited fields | same |

The text layer is not committed here. The paper is under arXiv's non-exclusive distribution licence, and the
estate's own census publishes digests, byte counts and short quotations rather than the artefacts' bytes;
`NOTICE.md` §4 follows that convention and commits the derived block instead.

The notice's §2 table carries five figures from this artefact. Each was located in the paper's own text layer.
The column "what the check establishes" is the whole of what this record does with them: it confirms that the
notice transcribed the paper correctly, and it grades none of them, because none of them is a quantity the
estate's instruments measure.

| figure the notice cites | the paper's own line | what the check establishes |
|---|---|---|
| frame latency | "processes each streamed frame in about 33 ms on a single GPU" | the paper states ~33 ms; the estate grades no latency figure |
| VSI-Bench | "the same weights reach 74.2 on VSI-Bench, the best among the com-…" | the paper states 74.2; the estate publishes no VSI-Bench threshold |
| Stream3D-Bench | "an answer-timing accuracy of 96.1% on Stream3D-Bench" | the paper states 96.1 %; the estate publishes no Stream3D-Bench threshold |
| Co3Dv2 pose | "Uspace matches CUT3R in Co3Dv2 camera pose" | the paper states a comparison against CUT3R; nothing here re-runs it |
| KITTI video depth | "surpasses it in KITTI video depth" | the paper states the comparison; nothing here re-runs it |
| StreamLink | "§3.3 StreamLink … consists of L_g = 4 transformer blocks" | the paper names the encoder the notice names |
| hidden-state decoding | "geometry is decoded from its hidden states (Sec. 3.2)" | the paper describes the decoding the notice describes |
| model sizes | Uspace-4B, Uspace-9B | the paper names both sizes |
| base model | "We build Uspace on Qwen3.5 series [41]" | not cited by the notice; recorded because it is the artefact's own substrate statement |

### 1.1 The second subject artefact, read at arXiv

The autoTQFT notice's designated document demarcates a second artefact, arXiv:2612.49146v1. `AUTOTQFT.md` quotes
that paper's lines and derives its stem block from these bytes, so the reads behind it are here, not there.

| read | value | stamp |
|---|---|---|
| abstract page | HTTP 200, 42,515 bytes, SHA-256 prefix `27f888d9cf29a68c`, licence field `arxiv.org/licenses/nonexclusive-distrib/1.0/` | 2026-12-31T13:42:56Z |
| title, as the page prints it | "Agentic exploration of topological quantum matter" | same |
| authors, in page order | Tang, Qicheng; Hu, Liangdong; Guo, Naixu; Zhu, Wei; Cai, Jiaqi — five `citation_author` meta entries | same |
| subject | cond-mat.str-el, primary | same |
| submission line | "Submitted on 30 Dec 2026", one version `[v1]` | same |
| Atom API record | HTTP 200, 3,189 bytes, `<published>2026-12-30T18:57:32Z</published>`, one `<entry>`, `primary_category term="cond-mat.str-el"` | 2026-12-31T13:43:01Z |
| v1 PDF | HTTP 200, 1,172,256 bytes, SHA-256 `9e274513edffaab5628d8398b2d169bc165eb506e8ca46251145e1c43e9f8446`, fetched twice with the same digest | 2026-12-31T13:43:18Z |
| v1 PDF metadata | 46 pages, per `pdfinfo` | same |
| graded text layer | `pdftotext` of the v1 PDF: 208,883 bytes, SHA-256 `540fa27c0945605dac36502b9efec3f476bae3decd2b43dbf75e40ff19ef604d`, 6,235 `\n`-delimited fields | same |

The text layer is not committed here, for the same reason §1 states. The derived reads over these bytes — the
eight-condition stem block totaling 698 occurrences (`AUTOTQFT.md` §3), the 19-string vocabulary read (`PRIORITY.md`
§3's fourth column), and the three line positions `AUTOTQFT.md` §2 cites — are re-run by cell `STEMS` and by
`--census`, so no figure in that notice rests on a typed value.

## 2. What the audit rows rest on in the paper's text

The notice's four `None` rows and four `Absent` rows are readings of the architecture the paper describes, and the
vocabulary counts in [PRIORITY.md](PRIORITY.md) §3 are readings of its text. For each, the paper's own wording:

| the notice's reason | the paper's description it reads against | the count this record adds |
|---|---|---|
| prediction heads on GPU matrices | dense depth and camera pose are decoded from the MLLM's hidden states by heads, in one causal pass per frame | `substrate` 0, `lattice` 0 in 100,123 bytes |
| no Kuramoto R variable | the temporal link is made by transformer blocks and online fast-weight updates | `kuramoto` 0, `coheren` 0, `order parameter` 0, `phase lock` 0, `phase-lock` 0 |
| latency is external cost | per-frame wall-clock time on a single GPU is reported as an efficiency figure | `dissipat` 0, `metabolic` 0, `free energy` 0 |
| regime from a training loss mixture | behaviour is set by the training objective and the data mixture, not by a measured field quantity | `entropy` 0, `thermal` 0, `temperature` 0 |
| no Quantum Mirror Operator | the paper defines no mirror relation between a state and a dual | `mirror` 0, `quantum mirror` 0, `mirror ratio` 0 |
| no topological fixed point | the paper reports no fixed point, Chern number or bond-dimension claim | `chern` 0, `fixed point` 0, `topolog` 0 |
| no biological coupling lane | the inputs are video frames and text; no biological signal is among them | `eeg` 0, `meg` 0, `fmri` 0, `neural oscillat` 0 |
| binary GPU software | the artefact is a model running on commodity accelerators | `hardware primitive` 0, `quantum hardware` 0, `qpu` 0 |

The paper does not state any Open SI condition, and nothing in the reads above requires it to. The counts come
from the same run as `NOTICE.md` §4, re-derived by `--census`.

Two independent reads of the estate column agree. The C-06 census publishes per-stem counts for the same
`thermics CONDITIONS.md` file, and 12 of the strings PRIORITY.md §3 counts appear among its eight estate rows:
`substrate` 25, `lattice` 8, `isomorphic` 7, `topolog` 4, `coheren` 15, `kuramoto` 16, `phase-lock` 7,
`phase lock` 3, `entropy` 7, `thermal` 4, `mirror` 8, `chern` 3. Cell `PACK` compares the published column against
those 12 rows, and under `--pins` re-counts all 19 strings from the blob at `4b1de42b0f25` and from
`aevov/neuronance` `README.md` at `aace12ba246b`.

## 3. The estate documents the notice cites, at their pins

| document | route | commit date | bytes | SHA-256 |
|---|---|---|---|---|
| `Embodied_Thermodynamic_Organism.pdf` | `aevov/auf-papers` at `bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c` | 2026-06-04T13:43:04-07:00 | 173,298 | `7a99fe0a2f4c07078a1349320335f03d7ef6f28560c0437978412f12d58b8540` |
| `LBM_Definition_Declaration.pdf` | same commit | same | 679,941 | `47cb7ba790351a1abb244a0de0b08b53510c7a13c825cea5af964a3f6157f694` |
| `laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf` | `aevov/auf-papers` at `38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb`, `papers-2026-10-12/` | 2026-12-09T10:53:19-08:00 | 8,506 | prefix `f35800fb1e8408b2` |
| `CONDITIONS.md` | `aevov/thermics` at `4b1de42b0f25e265120229e603f317a8c26749d5` | 2026-12-14T03:00:40Z | 33,232 | `ba9b2f199aa7ac6a99da774489ab844aaae98ff256b4306ccb2d171e851ccff7` |
| `comparisons/C-06-si-condition-census.md` | `aevov/physics-of-intelligence` at `d37dce2d308c3df119fa7cf6f75f2d7107ad790c` | 2026-12-14T12:58:40Z | 56,796 | `effd74faf1c84a538888ea75b2b06589a62a91963c4a498c920ff24acbadc54b` |
| `README.md` | `aevov/neuronance-the-worlds-only-neurological-resonance-framework` at `aace12ba246bc9ec9235181f2c250d979a0dfbcb` | 2026-12-18T20:07:29Z | 74,242 | prefix `3b78f85342a9df06` |
| `DESIGNATION.md` | `aevov/opensi` at `aa7a1563f2d8d1ef77b25a49697bbaef4a5813d5` | 2026-12-14T12:53:55Z | 8,681 | `4729526054c47d4c81049bf98a242c8a1951a60fdf3ca863ce7be3954190a7d7` |
| `README.md` (name inventory) | `aevov/qns-specification` at `18092e5be12b76438c80e42cee19c284a7df25c2` | 2026-12-20T21:49:07Z | — | `README.md:107` names `opensi.q` and `opensi.quantum` |

The `commit date` column is each commit's author instant: two rows print it with the offset the repository
records, the rest normalized to `Z`. The notice states two of these byte counts and two digest prefixes in its §1
(uspace-v2.txt:26-28) and a third byte count in its §3 (uspace-v2.txt:101-102); all four match the read above. The `README.md` row for `aevov/neuronance` is the instrument README the notice's §2 table draws on;
the spans of it that the notice's numbers come from are `:509-512`, `:686-689` and `:107`, and they are carried in
`docs/estate-quotes.txt` as `neuronance-typical`, `neuronance-floors` and `neuronance-lbm`.

Cell `PINS` has two halves. Offline it grades the two tables below and the counts in §3.1 against the constants
in the instrument, so a figure in this file cannot go stale without a finding. Under `--pins ESTATE_ROOT` it
also re-reads the local clones at these commits, compares each blob's byte count and SHA-256, compares each
printed author instant to `git show -s --format=%aI`, re-counts the two estate columns of `PRIORITY.md` §3 from
the same blobs, and re-derives every quotation in `docs/estate-quotes.txt` from its span. `--net` re-reads §1 and
the routes in §8, and `--census` re-derives §4 of NOTICE.md.

### 3.1 Counts derived from the table above

| count | value | how it is read |
|---|---|---|
| documents in the table | 8 | rows of the table |
| distinct commits named | 7 | 40-hex strings in the route column, one row reading "same commit" |
| distinct repositories named | 6 | `aevov/` segments in the route column |
| byte counts printed | 7 | the qns row prints an em dash for a document read by line, not by size |
| sum of those bytes | 1,034,696 | the 7 printed byte counts |
| digests printed in full | 5 | 64-hex strings in the SHA-256 column |
| digests printed as prefixes | 2 | 16-hex strings, the two the notice itself prints |
| author instants compared under `--pins` | 8 | every row's date cell against `git show -s --format=%aI` |

Cell `PINS` recomputes all eight values from the table each run; a row added or removed, or a figure edited
without the arithmetic following it, fails the gate.

## 4. The bound the notice preserves, the wording it changes, and the marker it drops

ETO §4.3 closes its four-layer requirement with a paragraph the source page prints under a `[THEORETICAL]` marker,
at extraction lines 303-305 of the blob at `bdaa4c5`:

> [THEORETICAL] Spatial Intelligence as defined here is a theoretical requirement derived from the biological
> template and the AUF framework. No current robotic system implements all four layers as described.

The notice's §1 boundary statement (uspace-v2.txt:34-38) carries the same bound in one sentence, attributed to the
designation rather than to the paper, with two words added and the marker not carried:

> no current robotic or software system implements all four sovereign spatial layers as described

Both strings are in `docs/estate-quotes.txt` and the notice's text layer respectively, so a reader can compare
them without either of the source repositories. `aevov/opensi` `README.md:23` carries the bound and names it as
the papers' own. This record quotes the bound with its marker attached, in `REFERENCES.md` §3.

The change is toward the artefact's class: "or software" extends the estate's bound from robots to the class a
multimodal language model belongs to. It is the estate's own sentence to extend, and the estate's own documents
carry both spellings. The same ETO page prints three further `[THEORETICAL]` markers in the sections around §4.3,
at extraction lines 144, 179 and 273, and a fourth at line 341 for somatic integration hardware. Those line
numbers address the extraction of the blob at `bdaa4c5`, not a file committed here; the command that re-produces
them is in §7.

## 5. The density arithmetic

The six printed values come from the estate's own ladder, `aevov/neuronance` `README.md:130-137` at `aace12ba`,
committed in `docs/estate-quotes.txt` as `neuronance-cascade-table`. The notice's first revision reproduced the
same six against its Wave rows; the current revision moves that table to the estate's repository and this record
grades the estate's copy.

| rung | closed form | value to 10 dp | printed | match |
|---|---|---|---|---|
| S1 | trivial, one sphere per unit length | 1.0000000000 | 1.0000 | yes |
| A2 | π / √12 | 0.9068996821 | 0.9069 | yes, to 4 dp |
| D4 | π² / 16 | 0.6168502751 | 0.6169 | yes, to 4 dp |
| E8 | π⁴ / 384 | 0.2536695079 | 0.2537 | yes, to 4 dp |
| Λ24 | π¹² / 12! | 0.0019295743 | 0.00216 | no: the printed value is 11.94 % higher |
| P48 | no closed form printed | not derived | < 0.00001 | not graded by this record |

The re-derivation is `python3 -I check_delineations.py --cascade`, which prints the six values from `math.pi` and
`math.factorial`, compares them to the strings in `README.md` §7 and to the committed `neuronance-cascade-table`
span, and refuses the tree if the estate's table stops carrying the six. The optimality of the A2, D4, E8 and Λ24
packings is what the estate's documents assert, at `README.md:139` and `:1013-1014`; the numbers above are their
values, not a proof of optimality, and this record grades only the arithmetic.

## 6. Dates

| date | event | source |
|---|---|---|
| 2026-01-17T02:13:55Z | `aevov/qns-specification` repository created | the GitHub repository API, read 2026-12-29T09:48:48Z |
| 2026-01-28 | the Quantum Mirror Theory deposit's `publication_date` | the Zenodo record API, same stamp |
| 2026-04-11T23:13:06Z | `aevov/auf-papers` repository created | the GitHub repository API, same stamp |
| 2026-05-19T09:11:30Z | `aevov/Afolabi-LBM-170B-Lattice` repository created | the GitHub repository API, same stamp |
| 2026-06-04 | ETO and the LBM Definition Declaration written into `aevov/auf-papers` at `bdaa4c5` | the commit's author date, `2026-06-04T13:43:04-07:00` |
| 2026-09-14T03:18:49Z | `aevov/neuronance-…` repository created | the GitHub repository API, same stamp |
| 2026-12-09 | the tier document written into `aevov/auf-papers` at `38f6b02d` | the commit's committer date |
| 2026-12-14 | the conditions file, the C-06 census and the Open SI designation record all written | three commit dates, plus `aevov/thermics` created `2026-12-14T03:00:52Z` and `aevov/opensi` created `2026-12-14T06:16:08Z` |
| 2026-12-24T18:59:56Z | arXiv:2612.41456v1 published | the Atom API `<published>` field |
| 2026-12-28 | the date the notice's §1 places the artefact's submission on, and the day in the notice's timeline row "2026-12-23 / 28" | the document's own text (uspace-v2.txt:22, uspace-v2.txt:188) |
| 2026-12-29T04:01:12Z | the notice PDF's `/CreationDate` and `/ModDate` | `pdfinfo` on the committed PDF |
| 2026-12-29 | every read in this file, and the build of this record | the stamps above |

The one disagreement is the notice's "submitted December 28, 2026" against the arXiv record's single stamp of 24
December 2026, and the notice's own timeline row printing two dates for one version. `README.md` §9 states it; this
record does not correct the notice's sentence in place.

## 7. Reproduction

```sh
# the notice and its text layer, from this repository
git clone https://github.com/aevov/spatial-superintelligence-delineations
cd spatial-superintelligence-delineations
python3 -I check_delineations.py             # 18 cells, offline
python3 -I check_delineations.py --selftest  # mutation run over the same cells

# the subject artefact
curl -sS -o abs.html https://arxiv.org/abs/2612.41456
curl -sS -o uspace-v1.pdf https://arxiv.org/pdf/2612.41456v1
sha256sum uspace-v1.pdf                      # expect prefix d2aa58ac
pdftotext uspace-v1.pdf uspace-v1.txt
python3 -I check_delineations.py --census    # re-derives NOTICE.md section 4 from those bytes

# the vocabulary read behind PRIORITY.md section 3, one command per corpus
grep -o -i -e substrate -e lattice -e packing -e kuramoto -e mirror -e chern uspace-v1.txt | sort | uniq -c

# the estate documents
git clone https://github.com/aevov/auf-papers && git -C auf-papers cat-file blob \
  bdaa4c5:Embodied_Thermodynamic_Organism.pdf > eto.pdf
pdftotext -layout eto.pdf - | grep -n "Neural layer\|Metabolic layer\|No current robotic"
```

With the estate clones present beside a checkout of this record, `--pins` re-reads each commit named in §3, every
span in `docs/estate-quotes.txt`, and both estate columns of `PRIORITY.md` §3. `--net` re-reads the arXiv surfaces,
the GitHub repository API and the Zenodo record behind §8, and the anchors carried by
[CONNECTIONS.md](CONNECTIONS.md).

## 8. The registry reads that place the estate first

Each row is the response this record read, not a restatement of the notice's timeline. Routes and field names are
given so the read can be repeated; none of them requires a credential, and the record carries no token.

| route | field read | value | stamp |
|---|---|---|---|
| `https://doi.org/10.5281/zenodo.18407686` → the Zenodo record API for 18407686 | `metadata.publication_date` | 2026-01-28 | 2026-12-29T09:48:48Z |
| same record | `created` | 2026-01-28T22:54:28.567896+00:00 | same |
| same record | `metadata.creators[0].name` | `Afolabi, Babatope` | same |
| same record | `metadata.title` prefix | "Quantum Mirror Theory: A Unified Framework for Observer, Observation," | same |
| `https://api.github.com/repos/aevov/qns-specification` | `created_at` | 2026-01-17T02:13:55Z | same |
| `https://api.github.com/repos/aevov/auf-papers` | `created_at` | 2026-04-11T23:13:06Z | same |
| `https://api.github.com/repos/aevov/Afolabi-LBM-170B-Lattice` | `created_at` | 2026-05-19T09:11:30Z | same |
| `https://api.github.com/repos/aevov/neuronance` | `created_at` | 2026-09-14T03:18:49Z | same |
| `https://api.github.com/repos/aevov/thermics` | `created_at` | 2026-12-14T03:00:52Z | same |
| `https://api.github.com/repos/aevov/opensi` | `created_at` | 2026-12-14T06:16:08Z | same |
| `git show -s --format=%aI bdaa4c5` in `aevov/auf-papers` | author instant | 2026-06-04T13:43:04-07:00 | same |
| `https://export.arxiv.org/api/query?id_list=2612.41456` | `entry[0].published` | 2026-12-24T18:59:56Z | 2026-12-29T05:17:33Z |

Cell `PRIORITY` recomputes the day margin of every row of `PRIORITY.md` §1 from the two dates in that row and the
artefact's publication date above, and cell `DATES` requires the earliest anchor, the definition commit and the
artefact's stamp to appear in the record. The margins are 341, 330, 257, 219, 203, 101 and 10 days; the arithmetic
is `(2026-12-24 − anchor)`, so a row whose anchor moves fails the gate instead of shortening the claim.

## 9. What these reads do not establish

- They do not grade the artefact's benchmarks. §1 confirms the notice transcribed the paper's own figures
  correctly and stops there.
- They do not grade any estate condition in operation. The estate's own file labels four of the eight
  `declared, not graded`, and §3 pins that file rather than a result computed from it.
- They do not date an idea earlier than the route in the same row. §8 gives the registry dates; the notice's
  October 2023 and 2024 rows are the notice's assertion and this record prints them as such.
- They do not assert a hardware operation by any party. No instrument committed here grades one.

## 10. The anyon construction, at its routes

The autoTQFT notice prints "Live 3-strand Fibonacci π/5 braid tokens (τ_D, τ_E) in Rust/WASM" at
docs/autotqft.txt:72-73 and dates none of it. Each row below is a route, the field that carries the date, and what
the file at that commit prints. The reference date is the artefact's publication instant,
`2026-12-30T18:57:32Z` (`AUTOTQFT.md` §10), not the 2026-12-24 date §8 uses for the Uspace artefact. Every read
below was taken 2026-12-31.

| route | the date field read | value | what the file at that commit prints | days before the artefact |
|---|---|---|---|---|
| `aevov/afolabi-unified-framework` `papers/plasma-drives-unified-field` at `8a7e38f78b44` | the commit's author instant | 2026-05-17T01:23:55Z | line 23 prints "Topological Confinement via Anyonic Braiding", line 25 prints "Anyonic Field Theory (AFT)" and "Merkle-Braid topology" | 227 |
| `aevov/Afolabi-LBM-170B-Lattice` at `27165c692759`, its initial commit | the commit's author instant; the repository's GitHub `created_at` is 2026-05-19T09:11:30Z (§8) | 2026-05-19T09:11:28Z | `README.md:26` names "AFT-Q (Anyonic Field Theory)", `neuro-cognitive-stack/neuro-memory.md:6` prints "structurally locked anyonic braids" | 225 |
| `aevov/auf-papers` `Embodied_Thermodynamic_Organism.pdf` at `bdaa4c54e6b3`, the pin in §3 | the commit's author instant | 2026-06-04T20:43:04Z | extraction lines 244-248 print "Brain B (The Braid) handles deep topological logic via Anyonic Field Theory" | 209 |
| `aevov/neuronance` at `a946444d5987`, its initial commit | the commit's author instant; GitHub `created_at` 2026-09-14T03:18:49Z (§8) | 2026-09-14T03:40:28Z | `README.md:134` prints τ_D (7 braid rounds) and τ_E (11) as "Fibonacci π/5 anyonic braiding"; `wave4-wasm/src/token.rs` is blob `3eb47ce594947e0f`, 7,482 bytes, the same blob §3 pins at `aace12ba246b` | 107 |
| `aevov/auf-papers` `papers-2026-10-12/formal-prior-art-notice-and-architectural-demarcation-paper.pdf` at `38f6b02dfe14` | the PDF's own `CreationDate` field | 2026-11-03T17:11:13Z | 216,185 bytes, blob `55881630c734f442099f69f6279074aca813d341`, 3 pages, Producer `pdfTeX-1.40.24`, SHA-256 prefix `7da47b9d663cb10f`; Table 1 occupies extraction lines 77-82 and prints "π/5 anyonic braid tokens (τD , τE"; line 6 prints "March 2026 / November 2026 — Version 2.4" | 57 |
| the same file at the same commit | the carrying commit's author instant | 2026-12-09T18:53:19Z | a `CreationDate` is a field inside the document; the commit is the date the route can corroborate | 21 |

Three further reads bear on the same construction and none of them is a priority date.

| surface | what was read | what it shows |
|---|---|---|
| `https://aevov.com/` | HTTP 200, response `date` 2026-12-31T13:07:43Z, 2,218,373 bytes, SHA-256 `83a0c3afce4e24e531f7361916941a239d98b752c40e44972f872640d53b3b71`, which the server also prints in its own `x-cr8-digest` header next to `x-cr8-site: aevov` and `via: 1.1 Caddy` | the document's `<title>` is "Aevov Network · Human/AI Social Mesh Desktop"; the served script prints `AnyonicVFS` 7 times, `anyonKeys` 6 times, `:anyonic-braid:` once, and `_computeBraidToken` at page line 469, whose body hashes `meshId + ':anyonic-braid:' + Math.floor(Date.now() / 60000)` into 32 bits at page lines 469-477; `Math.PI / 5` and `meshwork` occur 0 times, and `Fibonacci` once, at page line 29217 in a passage naming "braids of Fibonacci anyons" |
| `https://crt.sh/?q=aevov.com&output=json` | 158 log entries read 2026-12-31: earliest `not_before` 2020-03-02 issued by Let's Encrypt, latest `not_before` 2026-09-09 expiring 2026-12-08, distribution 6 in 2020, none in 2021 through 2023, 25 in 2024, 62 in 2025, 65 in 2026 | the hostname has held a public certificate since 2020-03-02, 2,494 days before the artefact; a certificate logs the name, not the bytes served under it |
| `https://web.archive.org/cdx/search/cdx?url=aevov.com` | HTTP 429 on two attempts, 2026-12-31 | no third-party capture date was obtainable, so this record states no date for the site's contents earlier than the read above |

The table's counts: 6 route rows, 5 distinct commits, 4 distinct repositories, 6 day counts before the artefact
ranging 21 to 227, and one file read byte-for-byte identical at two commits. Cell `PRIORITY` recomputes each day
count from the date string in its own row against 2026-12-30, and cell `PINS` re-reads each blob under `--pins`.

What these routes establish: an anyonic naming on a public estate route since 2026-05-17, the same naming on the
two routes already pinned in §3 by 2026-06-04, and the π/5 construction with its two round counts in committed
Rust since 2026-09-14, 107 days before the artefact. The naming label moves with the route: at `aevov/afolabi-unified-framework`'s
initial commit, 2026-02-02T07:17:43Z, `MANIFESTATION_PIPELINE.md:12` and `VISUAL_ATLAS.md:12` expand AFT as
"Afolabi Field Theory"; the expansion "Anyonic Field Theory" appears at `8a7e38f78b44`, 104 days later. What they
do not establish: no route dates the construction to October 2023, which `PRIORITY.md` §5 records as the estate's
assertion, and the braid token served on aevov.com is a minute-rolled hash over a mesh identifier, not the
3-strand π/5 braid in `wave4-wasm/src/token.rs`, so this record does not quote the site as the construction
running. `anyon` occurs 0 times, `Fibonacci` 0 times and `π/5` 0 times in the Zenodo deposit the notice's own
timeline puts first: that record's file `QUANTUM_MIRROR_THEORY.md` is 67,809 bytes at SHA-256 prefix
`0507542c0f8fd5c9`, read 2026-12-31 from the record API for 18407686, whose `publication_date` is 2026-01-28,
`created` 2026-01-28T22:54:28Z and `modified` 2026-03-08T21:20:49Z.
