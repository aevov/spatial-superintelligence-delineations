# References, rules and licence

Part of [Uspace and autoTQFT vs. Open SI: the delineation notices, audited](README.md). Author: Babatope Afolabi · WPWakanda
LLC d/b/a Aevov Corporation. ORCID 0009-0002-9146-2587.

## 1. How a citation in this record is written

| form | resolves against | graded by |
|---|---|---|
| `uspace-v2.txt:NN` | `docs/uspace-v2.txt`, the committed text layer of the Uspace notice, `\n`-delimited fields | cell `LOCATORS`, offline |
| `autotqft.txt:NN` | `docs/autotqft.txt`, the committed text layer of the autoTQFT notice, `\n`-delimited fields | cell `LOCATORS`, offline |
| `docs/estate-quotes.txt` id | a committed quotation string | cell `QUOTES`, offline |
| `aevov/<repo>` + 12-hex prefix + a path, with an optional `:NN` | a commit in that repository; the line number addresses that file's own lines or its `pdftotext -layout` extraction, as named in the sentence | cell `PINS` grades the pin tables offline and re-reads the blobs under `--pins` |
| an arXiv route, `https://arxiv.org/abs/2612.41456` or `/pdf/2612.41456v1`, and `https://arxiv.org/abs/2612.49146` or `/pdf/2612.49146v1` | the live arXiv surface | cell `PINS`, run with `--net` |
| a Zenodo DOI | the records API | cell `PINS`, run with `--net` |

`pdftotext` writes a form feed at the end of each page. In the Uspace notice's text layer the marker sits at the end of
fields 57, 95, 145, 204 — the three page footers and the file's final field — so a reader who splits on every line boundary instead of on
`\n` gets a field count inflated by the page breaks and reads each locator beside the wrong line. In the autoTQFT
notice's text layer the marker sits at the end of fields 48, 101, 163 — the two page footers and the file's final field — and the same rule counts its locators. This record's locators count `\n`-delimited
fields, which is what `grep -n`, `sed -n 'Np'` and `awk 'NR==N'` print. The same trap for the estate's other
PDFs is recorded in `aevov/Afolabi-LMM-Base` `REFERENCES.md` §1.

## 2. The one command per quoted document

```sh
# CONDITIONS.md status lines cited in README.md section 4
git -C thermics cat-file blob 4b1de42b0f25:CONDITIONS.md | grep -n "^Status\.\|declared, not graded"

# C-06 verdict table, summary line and the section 9 disclaimer cited in README.md section 5
git -C physics-of-intelligence cat-file blob d37dce2d308c:comparisons/C-06-si-condition-census.md |
  sed -n '48,56p;303p;468,469p'

# ETO section 4.3 and the LBM Definition Declaration, both at bdaa4c5
git -C auf-papers cat-file blob bdaa4c5:Embodied_Thermodynamic_Organism.pdf > /tmp/eto.pdf
pdftotext -layout /tmp/eto.pdf - | sed -n '280,305p'
git -C auf-papers cat-file blob bdaa4c5:LBM_Definition_Declaration.pdf > /tmp/decl.pdf
pdftotext -layout /tmp/decl.pdf - | sed -n '795,810p'

# the tier document's LBM to LMM to LSM to LCM table, at 38f6b02d
git -C auf-papers cat-file blob 38f6b02dfe14:papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf |
  pdftotext -layout - - | sed -n '79,100p'

# the neuronance cascade table and wave ladder, at aace12ba
git -C neuronance cat-file blob aace12ba:README.md | sed -n '128,139p;234,244p'

# the anyon naming on the two May 2026 routes, PRIORITY.md section 1.1
git -C auf-repo cat-file blob 8a7e38f78b44:papers/plasma-drives-unified-field | sed -n '23,25p'
git -C lbm-repo cat-file blob 27165c692759:README.md | sed -n '26p'
git -C lbm-repo cat-file blob 27165c692759:neuro-cognitive-stack/neuro-memory.md | sed -n '6p'

# the pi/5 braid token at the neuronance initial commit, and the blob comparison
git -C neuronance cat-file blob a946444d5987:wave4-wasm/src/token.rs | sed -n '10p;160p;183p'
git -C neuronance rev-parse a946444d5987:wave4-wasm/src/token.rs aace12ba246b:wave4-wasm/src/token.rs

# the prior-art notice's Table 1 cell and its own version line, at 38f6b02d
git -C auf-papers cat-file blob 38f6b02dfe14:papers-2026-10-12/formal-prior-art-notice-and-architectural-demarcation-paper.pdf |
  pdftotext -layout - - | sed -n '6p;77,82p'

# the estate's web surface and the hostname's certificate history, VERIFICATION.md section 10
curl -sS -D - -o /tmp/aevov-root.html https://aevov.com/ | grep -i "x-cr8-digest"
sha256sum /tmp/aevov-root.html
curl -sS "https://crt.sh/?q=aevov.com&output=json" |
  python3 -I -c "import json,sys;d=json.load(sys.stdin);print(len(d), min(x['not_before'][:10] for x in d))"
```

## 3. Quotations, with their sources

| quoted in | string | source |
|---|---|---|
| `README.md` §5, `NOTICE.md` §3 | "It does not claim any party's system fails the conditions. It grades descriptions. A `none` cell says the artefact does not state the condition, which is the only thing a reader of a page can check." | `docs/estate-quotes.txt` id `c06-9-disclaimer` |
| `NOTICE.md` §2 | "The thermodynamic organism requires what we define as Spatial Intelligence: the capacity to maintain coherent sovereign cognition across every spatial layer the physical system occupies and generates." | id `eto-4-3-definition` |
| `NOTICE.md` §2 | "Spatial Intelligence in the AUF framework is the capacity of a distributed biological-computational substrate … unified at the SEC Extended layer when all four conditions achieve simultaneous phase-lock." | id `declaration-si-definition` |
| `NOTICE.md` §2, `VERIFICATION.md` §4 | "No current robotic system implements all four layers as described." | id `eto-4-3-bound` |
| `NOTICE.md` §1, §5, `README.md` §5 | "0/8", "226 Rows", "None", "Absent", the eight condition titles | `docs/uspace-v2.txt` |
| `NOTICE.md` §6 | "Open SI does not claim exclusive ownership over the English words \"SI\" or \"Open SI\"" | `docs/uspace-v2.txt:151-159` |
| `REFERENCES.md` §4 | "An assessment of another system is a reading of its published description against this framework's definition. It is not a claim about undisclosed internals, and not a claim about quality." | id `delineations-rule-2` |
| `REFERENCES.md` §4, `README.md` §1 | "Where the estate's own surfaces disagree — SEC-1 is glossed two ways in one public page — the variant is recorded, not silently reconciled." | id `delineations-rule-4` |
| `PRIORITY.md` §1.1 | "Topological Confinement via Anyonic Braiding" | `docs/estate-quotes.txt` id `anyon-auf-plasma` |
| `PRIORITY.md` §1.1, `AUTOTQFT.md` §10 | "AFT-Q (Anyonic Field Theory)" | id `anyon-170b-readme` |
| `PRIORITY.md` §1.1 | "structurally locked anyonic braids" | id `anyon-170b-memory` |
| `PRIORITY.md` §1.1 | "Brain B (The Braid) handles deep topological logic via Anyonic Field Theory" | id `anyon-eto-braid` |
| `PRIORITY.md` §1.1 | "π/5 anyonic braid tokens (τD , τE" | id `anyon-priorart-braid` |
| `PRIORITY.md` §1.1 | "const BRAID_PHASE: f64 = PI / 5.0; // Fibonacci anyon phase" | id `token-braid-phase-v1` |

## 4. Rules this record inherits from the estate

`aevov/physics-of-intelligence` `delineations/README.md` sets the rules for documents of this kind. Two of them
govern how this record is written:

> An assessment of another system is a reading of its published description against this framework's definition.
> It is not a claim about undisclosed internals, and not a claim about quality.

> Where the estate's own surfaces disagree — SEC-1 is glossed two ways in one public page — the variant is
> recorded, not silently reconciled. Paper 07 applies the same rule to spellings and to repository names.

The first is the reason `NOTICE.md` §3 grades the notice's reasons as readings of the paper's own descriptions
and does not use the word `fails` as this record's verdict. The second is the reason the Λ24 density row, the
register's `None` and `Absent` words against the census's `none`, `present` and `stated`, the four-layer naming,
the "Seven papers" index count, and the notice's dating line are recorded here with their readings instead of
being corrected in place in another repository.

Both strings are carried in `docs/estate-quotes.txt` at the commit named in that file, so cell `QUOTES`
resolves the block quotes above against a committed byte string and cell `PINS` re-derives them from the blob.

`aevov/thermics` publishes the four labels this record uses for status: `declared`, `implemented`, `graded`,
`hypothesis`, and the qualified `declared, not graded`. No row in this record asserts `graded` for any condition
in any system, and cell `BOUNDARY` refuses the tree if one appears. That cell also scans two lists the
instrument keeps: `BOUNDARY_PATTERNS`, the machine-local locators and the stems of material the estate holds
back, and `BOUNDARY_REGEXES`, the shapes a credential takes in a request. Neither list is typed into a page of
this record; the Space lane reads both tuples out of the committed instrument and grades its own rendering
against them, so the list has one home.

## 5. Third-party material

The subject artefact is arXiv:2612.41456, held under arXiv's non-exclusive distribution licence
(`http://arxiv.org/licenses/nonexclusive-distrib/1.0/`). This record commits none of its bytes. It commits the
digest, the byte count, the field count and the derived stem-count block of its extracted text, and it quotes
short phrases for the purpose of identifying what the paper states, with the authors named. The paper's
benchmark figures are reported as its own statements, not as measurements taken here.

The names of parties in the census tables are used to identify whose published page was read. No party's
mark, logo or artwork is carried.

## 6. Licence

The record's own prose, the notice PDF, its committed text layer and `docs/estate-quotes.txt` are released under
CC BY 4.0, as stated in [LICENSE](LICENSE) and in `README.md` §11. The estate documents quoted in §3 are the
estate's own, in repositories that publish them under the same licence, and the attribution lines in each entry
name the repository, commit and span.

## 7. Citable anchors of the estate that the notice's subject paper does not cite

The ten-commandments record carries the two Zenodo anchors its designated document names itself:
`10.5281/zenodo.18407686` (Quantum Mirror Theory, 2026-01-28) and `10.5281/zenodo.18913463` (Resonance Physics,
2026-03-08). The paper's reference list runs to `[93]` in the graded text, and the strings
`Afolabi`, `aevov`, `Kuramoto`, `Leech` and `sphere packing` occur 0 times in its 100,123 bytes; that is a
reading of the paper's own bibliography and vocabulary, not a claim about what the authors know. The estate's priority
statements are dated and instrumented in `aevov/physics-of-intelligence` `delineations/04` and in
`aevov/opensi` `POSITION.md`, and this record adds no new priority claim.
