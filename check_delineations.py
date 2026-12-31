#!/usr/bin/env python3
"""check_delineations.py - the instrument of aevov/spatial-superintelligence-delineations.

This record audits two delineation notices that set third-party papers against the estate's own definition of
Spatial Intelligence: arXiv:2612.41456 (Uspace) and arXiv:2612.49146 (autoTQFT). The gate's job is to make every
figure in the record a read rather than a typed value, and to refuse the tree when a document, a commit or a
number stops agreeing with the prose that cites it.

The posture the gate holds is the one the record states: the estate's anchors are placed on dated registry routes,
the estate's named models are attributed to the estate, and the subject artefact is graded against the eight
conditions on the text it publishes. A finding in any cell below is therefore a disagreement inside that posture,
not an invitation to soften it: the tree fails when a claim loses the count, date or line that carries it.

Cells, and what each one refuses:

  FILES      README.md section 11 names a file that is not on disk, or omits one that is.
  DOCS       a notice PDF's bytes, digest or page count disagree with README.md section 2, or a committed text
             layer is not what `pdftotext -layout` now produces from that PDF. Run over both designated documents.
  AUDIT      a status or verdict cell of either notice's eight-row table disagrees with this record's transcription,
             or a row of README.md section 4 stops quoting the estate's own status line, or a row's verdict is not
             `not met`, or a row's stated basis names a term that is not one of that condition's stems, or an
             added-or-dropped word list of AUTOTQFT.md section 8 stops equaling the token difference recomputed
             here from the two requirement wordings.
  STEMS      a derived row of either notice's block is malformed, a stem list is not the census's, a verdict does
             not follow from the counts, or the prose figure for stems and whole-word stems disagrees with the
             lists committed here.
  REGISTER   a notice's verdict words are not the split this record states, the record omits a census verdict word,
             a row of this record's verdict table is missing, or the record carries a verification mark against one
             of the artefacts' own benchmark figures.
  PRIORITY   a day margin in PRIORITY.md section 1 or section 1.1 is not the difference between the two dates in
             its own row and its artefact's arXiv publication stamp, or an anchor stops predating it, or the
             anyon-route table disagrees with VERIFICATION.md section 10 on a date or a day count.
  PACK       a count in the vocabulary table of PRIORITY.md section 3 disagrees with the table this instrument
             pins, a zero-occurrence figure disagrees with the rows, or a nonzero term is not the one line recorded
             beside it.
  CASCADE    a density in README.md section 7 or VERIFICATION.md section 5 disagrees with the closed form
             re-derived here, the estate's committed ladder table no longer carries the six, or the equal/not-equal
             column disagrees with that comparison.
  BANDS      the estate's Wave ladder is not a gap-free, overlap-free partition, or the notice's ceiling and rung
             floors stop agreeing with it, or a numeric cell of NOTICE.md section 3 stops agreeing with the estate
             line it cites.
  LAYERS     a field name in README.md section 8 is not carried by the committed estate quotation, or the notice
             is claimed to print a layer it does not.
  COUNTS     a figure the prose attributes to a document disagrees with the value this record reads, or appears
             nowhere.
  LOCATORS   a `uspace-v2.txt:NN` or `autotqft.txt:NN` citation is outside the committed text layer, points at a
             blank line, or is not a locator this instrument expects; or the prose cites `uspace.txt:NN`, a text
             layer this record does not commit; or a page-marker field list in REFERENCES.md section 1 stops
             matching its layer.
  QUOTES     a block quote in the prose resolves to neither a notice's text layer nor an entry of
             docs/estate-quotes.txt under the normalization stated in that file, or a string of the
             REFERENCES.md section 3 table is absent from the source its own row cites.
  PINS       the tables of this record disagree with the constants the instrument pins, or, under
             `--pins`/`--net`/`--census`, the estate commits and blobs named in VERIFICATION.md section 3 and
             section 10, the arXiv surfaces of both papers, the certificate log of aevov.com, or the quotation
             spans in docs/estate-quotes.txt say something else. Offline the cell grades the tables and names the
             external re-read as skipped.
  DATES      a date string in the tree is not a real calendar date, a notice's dating line is no longer quoted
             beside its arXiv stamp, or a read stamp is missing.
  CITATION   a CITATION.bib entry is duplicated, or a value it prints has stopped matching the documents, or a
             notice entry stops naming the revision README.md section 2 designates.
  LICENSE    the licence is no longer six numbered sections, or it drops one of the three positions it takes.
  BOUNDARY   a committed file carries a machine-local path or one of the `BOUNDARY_PATTERNS` fragments this
             instrument lists, promotes a condition to `graded`, asserts a hardware
             operation no instrument grades, denies a quantum character of the estate's own system, or states an
             assessment of the paper's internals rather than of its published text.
  MATRIX     a row of AUTOTQFT.md section 5 quotes an estate cell the autoTQFT notice's matrix does not print,
             cites a status the committed estate lines do not, or a tree count it states under `--pins` stops
             matching `git grep` over the six pinned trees.
  ARITH      a row of the base-20 table of AUTOTQFT.md section 7 stops equaling the closed form recomputed with
             exact integers, or the divisibility column disagrees with that arithmetic.
  FIGURE     the image carried by the autoTQFT notice PDF is not the size the record states, or a bar of the
             table of AUTOTQFT.md section 6 stops equaling the estate band ceiling its own row names, or a
             figure element the record states is absent from the notice's text layer stops being absent.

Usage:
  python3 -I check_delineations.py [--root DIR] [--manifest] [--selftest] [--cascade]
                                   [--pins ESTATE_ROOT] [--net] [--census]
                                   [--json OUT]

`--pins` reads local clones named in VERIFICATION.md section 3 and section 10 under ESTATE_ROOT. `--net` fetches
the arXiv surfaces of both papers and the certificate log of aevov.com. `--census` fetches both subject papers and
re-derives the stem blocks of NOTICE.md section 4 and AUTOTQFT.md section 3.
`--cascade` prints the six lattice densities from the closed forms and grades them against README.md section 7
and the estate's committed ladder table, then reports the verdict as the other flags do. None of the four writes into any tree, and no credential is
read: the estate's tokens stay in the files that hold them and are never opened here.
"""

import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from datetime import datetime

CELLS = ("FILES", "DOCS", "AUDIT", "STEMS", "REGISTER", "PRIORITY", "PACK", "CASCADE", "BANDS",
         "LAYERS", "COUNTS", "LOCATORS", "QUOTES", "PINS", "DATES", "CITATION", "LICENSE", "BOUNDARY",
         "MATRIX", "ARITH", "FIGURE")

DOCS = ("README.md", "PRIORITY.md", "NOTICE.md", "AUTOTQFT.md", "VERIFICATION.md", "CONNECTIONS.md",
        "REFERENCES.md", "STATUS.md")
NOTICE_PDF = "docs/uspace-arxiv-2612-41456-vs-opensi-delineation-v2.pdf"
NOTICE_TXT = "docs/uspace-v2.txt"
ATQFT_PDF = "docs/autotqft-arxiv-2612-49146-vs-opensi-delineation.pdf"
ATQFT_TXT = "docs/autotqft.txt"
# The notice's first revision is stated as superseded in README.md section 2 by its digest and byte count. Its two
# paths are not committed here, so a page that cites one of them cites a file this record does not hold.
SUPERSEDED_PATHS = ("docs/uspace.txt", "docs/uspace-arxiv-2612-41456-vs-opensi-delineation.pdf")
INVENTORY = tuple(sorted(DOCS + ("LICENSE", "CITATION.bib", "check_delineations.py", NOTICE_PDF,
                                 NOTICE_TXT, ATQFT_PDF, ATQFT_TXT, "docs/estate-quotes.txt")))

PDF_BYTES = 239867
PDF_SHA = "3f84e4b8f3c478efb5901a3bed70b5c956f217c5da7f75de4a70efbfcc0a36aa"
PDF_PAGES = 4
PDF_CREATED = "2026-12-29T04:01:12Z"
TXT_BYTES = 12188
TXT_SHA = "e0309d7e283419635f4ec3e41b354c890673ebbe5ce9725e7d115e50667e9d52"
TXT_FIELDS = 204

ATQFT_PDF_BYTES = 292426
ATQFT_PDF_SHA = "c524c2b3fa4d363a47d25e7b04f0e795eef49a7296b911f8642089515120d8bc"
ATQFT_PAGES = 3
ATQFT_CREATED = "2026-12-31T12:19:23Z"
ATQFT_TXT_BYTES = 9201
ATQFT_TXT_SHA = "2c71703806e05baea56b2093087905b537918dd56d19e37f39e56ffc5d293cb7"
ATQFT_TXT_FIELDS = 163

# The two designated documents, so the DOCS cell and the date and citation scans run the same checks over both.
NOTICE_SPECS = (
    {"key": "uspace", "doc": "NOTICE.md", "pdf": NOTICE_PDF, "txt": NOTICE_TXT,
     "pdf_bytes": PDF_BYTES, "pdf_sha": PDF_SHA, "pdf_pages": PDF_PAGES, "pdf_created": PDF_CREATED,
     "txt_bytes": TXT_BYTES, "txt_sha": TXT_SHA, "txt_fields": TXT_FIELDS, "layer": "text_layer"},
    {"key": "autotqft", "doc": "AUTOTQFT.md", "pdf": ATQFT_PDF, "txt": ATQFT_TXT,
     "pdf_bytes": ATQFT_PDF_BYTES, "pdf_sha": ATQFT_PDF_SHA, "pdf_pages": ATQFT_PAGES,
     "pdf_created": ATQFT_CREATED, "txt_bytes": ATQFT_TXT_BYTES, "txt_sha": ATQFT_TXT_SHA,
     "txt_fields": ATQFT_TXT_FIELDS, "layer": "atqft_layer"},
)

CONDITIONS = ("C-1", "C-2", "C-3", "C-4", "SEC-1", "SEC-2", "SEC-3", "SEC-4")

# The eight stem lists exactly as the census's own COND rows at d37dce2d308c print them (200 rows, 36 stems per
# artefact).
# WORD is this record's whole-word subset, 15 of the 36: it holds the five stems C-06 section 2 names as
# complete-word examples and excludes the three it names as prefixes. Substring matching can only raise a count,
# so a `none` verdict under it is the conservative of the two readings. Without the word rule `meg` counts the
# `meg` of "megabytes" and reports token counts as magnetoencephalogram reads.
STEMS = {
    "C-1": ["substrate", "lattice", "isomorphic", "mesh", "topolog"],
    "C-2": ["coheren", "kuramoto", "phase-lock", "phase lock", "synchron", "order parameter"],
    "C-3": ["dissipat", "metabolic", "free energy", "energy", "boundary"],
    "C-4": ["entropy", "thermal", "temperature"],
    "SEC-1": ["mirror ratio", "quantum mirror", "mirror operat", "mirror"],
    "SEC-2": ["chern", "fixed point", "topological"],
    "SEC-3": ["eeg", "biological rhythm", "neural oscillat", "fmri", "meg"],
    "SEC-4": ["hardware primitive", "quantum hardware", "qpu", "annealer", "ascend"],
}
# The C-06 census's published block at d37dce2d308c, transcribed once and re-counted under `--pins`: 25 ART rows,
# 200 COND rows and 1 SUMMARY line, which is the 226 the notice's tile counts. The cell count must equal
# artefacts x conditions and the verdict split must sum to the cell count, on both the third-party subset the
# notice quotes and the whole grid.
C06 = {"artefacts": 23, "parties": 19, "cells": 184, "none": 127, "present": 57, "stated": 0}
C06_ALL = {"artefacts": 25, "parties": 20, "cells": 200, "none": 127, "present": 69, "stated": 4}
C06_ESTATE = {"artefacts": 2, "cells": 16, "none": 0, "present": 12, "stated": 4}
C06_BLOCK_LINES = 226

WORD = {"substrate", "lattice", "mesh", "isomorphic", "energy", "boundary", "mirror",
        "eeg", "meg", "fmri", "qpu", "annealer", "chern", "temperature", "entropy"}

# The estate's own status labels, from aevov/thermics CONDITIONS.md at 4b1de42b0f25: the Status paragraph of each
# definitional condition and the fourth column of the section 5 table. `--pins` re-reads them from the blob.
ESTATE_STATUS = {
    "C-1": "declared",
    "C-2": "implemented",
    "C-3": "declared",
    "C-4": "implemented",
    "SEC-1": "declared, not graded",
    "SEC-2": "declared, not graded",
    "SEC-3": "declared, not graded",
    "SEC-4": "declared, not graded",
}
# What the notice's section 3 table prints in its status column and as its verdict word, transcribed once. The
# verdict words are the notice's, not the census's: the census publishes none, present and stated.
NOTICE_STATUS = {
    "C-1": "declared", "C-2": "implemented (Wave 4 runner)", "C-3": "declared",
    "C-4": "implemented (Wave 4 runner)", "SEC-1": "declared, not graded",
    "SEC-2": "declared, not graded", "SEC-3": "declared, not graded", "SEC-4": "declared, not graded",
}
NOTICE_VERDICT = {"C-1": "None", "C-2": "None", "C-3": "None", "C-4": "None",
                  "SEC-1": "Absent", "SEC-2": "Absent", "SEC-3": "Absent", "SEC-4": "Absent"}
# This record's own verdict column, which is a reading of the artefact's published text and says so.
RECORD_VERDICT = "not met"

# One row of the notice carries a word the estate line it shortens does not. The gate drops it before
# corroborating the status against the estate blob, and refuses the tree if the record stops naming the addition.
NOTICE_ADDED = {"C-4": ("wave 4", "and does not say Wave 4, which the notice's cell does")}
# The estate line each status string is quoted from, and the entry of docs/estate-quotes.txt that stores it.
ESTATE_STATUS_SPAN = {
    "C-1": ("conditions-status-c1", "135"), "C-2": ("conditions-status-c2", "154-155"),
    "C-3": ("conditions-status-c3", "173-174"), "C-4": ("conditions-status-c4", "190-191"),
    "SEC-1": ("conditions-status-sec", "202"), "SEC-2": ("conditions-status-sec", "203"),
    "SEC-3": ("conditions-status-sec", "204"), "SEC-4": ("conditions-status-sec", "205"),
}

# The estate's dated anchors, as PRIORITY.md section 1 prints them, against the artefact's one arXiv date. Each
# value is the date read and the registry or commit route it was read from. Cell PRIORITY recomputes the day
# margin from these two strings, so a row whose date moves fails the gate instead of shortening the claim.
ANCHORS = {
    "Quantum Mirror Theory deposit": "2026-01-28",
    "`aevov/qns-specification` repository": "2026-01-17",
    "`aevov/auf-papers` repository": "2026-04-11",
    "`aevov/Afolabi-LBM-170B-Lattice` repository": "2026-05-19",
    "four-layer Spatial Intelligence definition": "2026-06-04",
    "`aevov/neuronance` repository": "2026-09-14",
    "`aevov/opensi` repository": "2026-12-14",
    "C-06 condition census": "2026-12-14",
    "eight physical conditions": "2026-12-14",
}

# The packing and substrate vocabulary, counted case-insensitively over the whole bytes of each corpus: the
# Uspace artefact's text layer, `aevov/thermics` CONDITIONS.md at 4b1de42b0f25, `aevov/neuronance` README.md at
# aace12ba, and the autoTQFT artefact's text layer. PRIORITY.md section 3 publishes this table. `--pins`
# re-counts the two estate columns from the blobs at those commits, `--census` re-counts both artefact columns
# from the papers' bytes, and the estate column is also cross-checked against the counts the census's own
# `thermics CONDITIONS.md` rows publish for the 12 strings the two lists share.
VOCAB = {
    "substrate": (0, 25, 21, 0), "lattice": (0, 8, 45, 119), "packing": (0, 5, 5, 0),
    "sphere packing": (0, 4, 3, 0), "Kuramoto": (0, 16, 30, 0), "coheren-": (0, 15, 28, 0),
    "phase lock": (0, 3, 0, 0), "phase-lock": (0, 7, 5, 0), "D3Q19": (0, 1, 16, 0),
    "entropy": (0, 7, 9, 32), "thermal": (0, 4, 6, 1), "mirror": (0, 8, 15, 0),
    "Chern": (0, 3, 0, 11), "topolog-": (0, 4, 6, 229), "isomorphic": (0, 7, 2, 0),
    "sentien-": (0, 8, 13, 0), "Leech": (0, 0, 4, 0), "P48": (0, 0, 5, 0), "dimension": (1, 11, 23, 63),
}
# The strings each column is counted as: a trailing hyphen in the published table marks a prefix, not a word.
VOCAB_KEYS = {
    "substrate": "substrate", "lattice": "lattice", "packing": "packing", "sphere packing": "sphere packing",
    "Kuramoto": "kuramoto", "coheren-": "coheren", "phase lock": "phase lock", "phase-lock": "phase-lock",
    "D3Q19": "d3q19", "entropy": "entropy", "thermal": "thermal", "mirror": "mirror", "Chern": "chern",
    "topolog-": "topolog", "isomorphic": "isomorphic", "sentien-": "sentien", "Leech": "leech", "P48": "p48",
    "dimension": "dimension",
}
# the census rows for thermics CONDITIONS.md at d37dce2d308c publish these same strings with these counts,
# which is the second read of the estate column in PRIORITY.md section 3.
VOCAB_CENSUS = {
    "substrate": 25, "lattice": 8, "isomorphic": 7, "topolog": 4, "coheren": 15, "kuramoto": 16,
    "phase-lock": 7, "phase lock": 3, "entropy": 7, "thermal": 4, "mirror": 8, "chern": 3,
}

DENSITY_FORMS = {
    "S1": ("trivial", lambda: 1.0),
    "A2": ("pi / sqrt(12)", lambda: math.pi / math.sqrt(12)),
    "D4": ("pi^2 / 16", lambda: math.pi ** 2 / 16),
    "E8": ("pi^4 / 384", lambda: math.pi ** 4 / 384),
    "Λ24": ("pi^12 / 12!", lambda: math.pi ** 12 / math.factorial(12)),
}
CASCADE_PRINTED = {"S1": "1.0000", "A2": "0.9069", "D4": "0.6169", "E8": "0.2537",
                   "Λ24": "0.00216", "P48": "< 0.00001"}
# The estate's ladder prints these six densities at `aevov/neuronance` `README.md:130-137` at `aace12ba`, committed
# here as the quotation `neuronance-cascade-table`. The notice's current revision carries no density table, so the
# column this record grades is the estate's own, and cell CASCADE refuses the tree when the estate's table and the
# two transcription tables stop agreeing with the closed forms.
CASCADE_QUOTE = "neuronance-cascade-table"
CASCADE_DIMS = {"S1": "1", "A2": "2", "D4": "4", "E8": "8", "Λ24": "24", "P48": "48"}
CASCADE_WAVES = {"S1": "Wave 1: Symbolic AI", "A2": "Wave 2: Transformers", "D4": "Wave 3: Neurosymbolic",
                 "E8": "Wave 4: Neuroresonance", "Λ24": "Wave 5-6: Coherent/Collective",
                 "P48": "Wave 7: Unified AGI"}
LATTICE_ORDER = ("S1", "A2", "D4", "E8", "Λ24", "P48")
# The closed form each README.md section 7 row names, exactly as printed there.
EXPECT_FORM = {"S1": "trivial", "A2": "\u03c0 / \u221a12", "D4": "\u03c0\u00b2 / 16",
               "E8": "\u03c0\u2074 / 384", "\u039b24": "\u03c0\u00b9\u00b2 / 12!", "P48": "none printed"}
# What aevov/neuronance README.md:236-244 prints for the order parameter at each Wave, and the line of each row.
# The notice's merged Wave 5-6 band is the union of the estate's two rows, which is what ESTATE_BANDS records.
BAND_LINES = {"2": 239, "4": 241, "5": 242, "7": 244}
ESTATE_BANDS = [(0.80, 0.90), (0.90, 0.95)]
# The notice's instrument table (uspace-v2.txt:49-85) sets the estate's published ranges and floors against the
# artefact. Columns 4 and 5 are estate figures, re-read from the committed spans `neuronance-typical` and
# `neuronance-floors`. Cell BANDS grades the agreement numerically, so a restated decimal does not fail.
NOTICE_TYPICAL = {"RCB": (2.0, 3.0), "MTI": (0.20, 0.45), "APB": (0.15, 0.30), "Resonance": (0.00, 0.35)}
TYPICAL_LINES = {"RCB": 509, "MTI": 510, "APB": 511, "Resonance": 512}
NOTICE_FLOORS = {"RCB": 3.5, "MTI": 0.60, "APB": 0.45, "R": 0.60}
FLOOR_LINES = {"RCB": 686, "MTI": 687, "APB": 688, "R": 689}
# The notice's Kuramoto row prints a floor per rung; each is the floor of the estate Wave row named in the value.
RUNG_FLOORS = {"E8": ("4", 0.60), "L24": ("5", 0.80), "P48": ("7", 0.95)}
NOTICE_CEILING = "R < 0.40"

# Every text-layer locator the record uses, with one token that must appear in the cited span.
LOCATORS = {
    "uspace-v2.txt:11-16": "OPEN SI CONDITIONS",
    "uspace-v2.txt:21-25": "Subject Artefact",
    "uspace-v2.txt:22": "submitted December 28, 2026",
    "uspace-v2.txt:26-28": "173,298",
    "uspace-v2.txt:26-32": "Open SI Prior-Art Definition",
    "uspace-v2.txt:34-38": "Boundary Statement",
    "uspace-v2.txt:49-85": "Instrument /",
    "uspace-v2.txt:101-102": "33,232",
    "uspace-v2.txt:102-105": "226-row",
    "uspace-v2.txt:107-132": "Open SI Condition",
    "uspace-v2.txt:128-129": "phase-lock",
    "uspace-v2.txt:151-159": "QNS Naming Boundary",
    "uspace-v2.txt:161-189": "Oct 2023",
    "uspace-v2.txt:188": "2026-12-23",
    "uspace-v2.txt:192-198": "Verification & Governance Posture",
    "autotqft.txt:11-16": "OPEN SI CONDITIONS",
    "autotqft.txt:21-32": "Published December 30, 2026",
    "autotqft.txt:35-42": "cognitive engine",
    "autotqft.txt:53-54": "Figure 1:",
    "autotqft.txt:61-79": "System Nature",
    "autotqft.txt:70": "2^k binary RAM",
    "autotqft.txt:72-73": "Live 3-strand Fibonacci",
    "autotqft.txt:83-88": "Arithmetic Base-20 Proof",
    "autotqft.txt:92": "0 of 8",
    "autotqft.txt:95-96": "0 of 23 third-party artefacts",
    "autotqft.txt:96": "autoTQFT records 0 of 8 conditions",
    "autotqft.txt:106-130": "Condition",
    "autotqft.txt:108": "Substrate physically carries the",
    "autotqft.txt:111": "Coherence is a variable of the",
    "autotqft.txt:114": "Energy dissipation and metabolic",
    "autotqft.txt:117": "Entropy and thermal load of substrate",
    "autotqft.txt:120": "Mirror ratio M observable at substrate",
    "autotqft.txt:123": "Topological fixed point Z_M = 0 with",
    "autotqft.txt:126": "Biological HRV coupling lane",
    "autotqft.txt:129": "Mirror relation executed as native",
    "autotqft.txt:137-147": "Role of Fibonacci",
    "autotqft.txt:151-157": "opensi.quantum",
}

ARXIV = {
    "abs_bytes": 43036, "abs_sha": "a518f2086fcfe555", "api_bytes": 3538,
    "published": "2026-12-24T18:59:56Z", "pdf_bytes": 5277589, "pdf_sha": "d2aa58acb5012233",
    "pdf_pages": 21, "text_bytes": 100123, "text_fields": 3698, "text_sha": "08a38e5ffb370f77869298cf934d83ef35c2eebcae0af3d6ddfe4a2f6273d9e6",
    "authors": 8, "refs": 93,
}

# arXiv:2612.49146v1, the second notice's subject artefact, read at arXiv on 2026-12-31 as VERIFICATION.md
# section 1.1 records. The abs and API reads carry prefixes because the record states them that way.
ARXIV2 = {
    "abs_bytes": 42515, "abs_sha": "27f888d9cf29a68c", "api_bytes": 3189,
    "published": "2026-12-30T18:57:32Z", "pdf_bytes": 1172256,
    "pdf_sha": "9e274513edffaab5628d8398b2d169bc165eb506e8ca46251145e1c43e9f8446",
    "pdf_pages": 46, "text_bytes": 208883, "text_fields": 6235,
    "text_sha": "540fa27c0945605dac36502b9efec3f476bae3decd2b43dbf75e40ff19ef604d",
    "authors": 5,
}
ATQFT_MARKERS = (48, 101, 163)

# The five routes PRIORITY.md section 1.1 prints for the anyon construction, each with its clone directory
# under ESTATE_ROOT, full commit, the date the row states, and the status label. The day counts are recomputed
# against 2026-12-30, the publication date ARXIV2 reads, and the commit dates are re-read under `--pins`.
ANYON_DAY = "2026-12-30"
ANYON_ROUTES = (
    ("`aevov/afolabi-unified-framework` at `8a7e38f78b44`", "auf-repo",
     "8a7e38f78b44a7c266c3d28c4b42ccccc48b0f60", "2026-05-17", 227, "declared"),
    ("`aevov/Afolabi-LBM-170B-Lattice` at `27165c692759`", "lbm-repo",
     "27165c6927594c16881559c8d3e5d26a89e685f8", "2026-05-19", 225, "declared"),
    ("`aevov/auf-papers` at `bdaa4c54e6b3`", "auf-papers",
     "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "2026-06-04", 209, "declared"),
    ("`aevov/neuronance` at `a946444d5987`", "neuronance",
     "a946444d5987b649d88a8ed1cf72f7be76970b74", "2026-09-14", 107, "implemented, not graded here"),
    ("`aevov/auf-papers` at `38f6b02dfe14`", "auf-papers",
     "38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb", "2026-11-03", 57, "declared at a date the file sets for itself"),
)
# The blobs those routes carry, with the byte counts VERIFICATION.md section 10 prints and the blob object ids
# the reads recorded. `--pins` re-reads each one, re-derives the token.rs equality between the two neuronance
# commits, and checks the prior-art PDF's own CreationDate field.
ANYON_BLOBS = (
    ("auf-repo", "8a7e38f78b44a7c266c3d28c4b42ccccc48b0f60", "papers/plasma-drives-unified-field",
     5736, None, "5,736"),
    ("lbm-repo", "27165c6927594c16881559c8d3e5d26a89e685f8", "README.md", 4875, None, "4,875"),
    ("lbm-repo", "27165c6927594c16881559c8d3e5d26a89e685f8", "neuro-cognitive-stack/neuro-memory.md",
     773, None, "773"),
    ("neuronance", "a946444d5987b649d88a8ed1cf72f7be76970b74", "wave4-wasm/src/token.rs", 7482,
     "3eb47ce594947e0fc6d5a705740ae76ef62d6658", "7,482"),
    ("auf-papers", "38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb",
     "papers-2026-10-12/formal-prior-art-notice-and-architectural-demarcation-paper.pdf", 216185,
     "55881630c734f442099f69f6279074aca813d341", "216,185"),
)
TOKEN_PATH = "wave4-wasm/src/token.rs"
TOKEN_COMMITS = ("a946444d5987b649d88a8ed1cf72f7be76970b74", "aace12ba246bc9ec9235181f2c250d979a0dfbcb")
TOKEN_BLOB_DAYS = 95  # author-instant distance between the two neuronance commits, stated in PRIORITY.md section 1.1
# The author instants VERIFICATION.md section 10 prints for the five commits on the anyon routes. Cell PINS
# compares each against the commit's own author date under --pins.
ANYON_INSTANTS = (
    ("auf-repo", "8a7e38f78b44a7c266c3d28c4b42ccccc48b0f60", "2026-05-17T01:23:55Z"),
    ("lbm-repo", "27165c6927594c16881559c8d3e5d26a89e685f8", "2026-05-19T09:11:28Z"),
    ("auf-papers", "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "2026-06-04T20:43:04Z"),
    ("neuronance", "a946444d5987b649d88a8ed1cf72f7be76970b74", "2026-09-14T03:40:28Z"),
    ("auf-papers", "38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb", "2026-12-09T18:53:19Z"),
)
AUF_INITIAL = "2026-02-02T07:17:43Z"
AFT_EARLY_LABEL = "Afolabi Field Theory"
AFT_EARLY_FILES = ("MANIFESTATION_PIPELINE.md", "VISUAL_ATLAS.md")
PRIOR_ART_CDATE = b"D:20261103171113Z"

# The statements the anyon prose makes, each with the date pair it recomputes from. Cell PRIORITY recomputes
# every count; none of these is a typed number it merely echoes.
ANYON_MARGIN = (
    ("95 days later", 95, "2026-09-14", "2026-12-18"),
    ("336 days before", 336, "2026-01-28", ANYON_DAY),
    ("104 days later", 104, "2026-02-02", "2026-05-17"),
    ("one day after the artefact", 1, "2026-12-30", "2026-12-31"),
    ("2,494 days", 2494, "2020-03-02", ANYON_DAY),
)
# The web-surface read of 2026-12-31T13:07:43Z, PRIORITY.md section 1.1 and VERIFICATION.md section 10.
AEVOV_READ = {
    "stamp": "2026-12-31T13:07:43Z", "bytes": 2218373, "sha": "83a0c3afce4e24e5",
    "full_sha": "83a0c3afce4e24e531f7361916941a239d98b752c40e44972f872640d53b3b71",
    "anyon": 95, "anyonic": 63, "fibonacci_line": 29217, "vfs_line": 569, "gate_lines": "548-551",
    "braid_lines": "469-477", "cert_entries": 158, "cert_first": "2020-03-02",
}

PINS = (
    ("auf-papers", "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "Embodied_Thermodynamic_Organism.pdf", 173298,
     "7a99fe0a2f4c07078a1349320335f03d7ef6f28560c0437978412f12d58b8540"),
    ("auf-papers", "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "LBM_Definition_Declaration.pdf", 679941,
     "47cb7ba790351a1abb244a0de0b08b53510c7a13c825cea5af964a3f6157f694"),
    ("auf-papers", "38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb",
     "papers-2026-10-12/laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf", 8506, "f35800fb1e8408b2"),
    ("thermics-repo", "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", 33232,
     "ba9b2f199aa7ac6a99da774489ab844aaae98ff256b4306ccb2d171e851ccff7"),
    ("physics-of-intelligence", "d37dce2d308c3df119fa7cf6f75f2d7107ad790c",
     "comparisons/C-06-si-condition-census.md", 56796,
     "effd74faf1c84a538888ea75b2b06589a62a91963c4a498c920ff24acbadc54b"),
    ("physics-of-intelligence", "5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd", "delineations/README.md", None, None),
    ("neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", 74242, "3b78f85342a9df06"),
    ("opensi-repo", "aa7a1563f2d8d1ef77b25a49697bbaef4a5813d5", "DESIGNATION.md", 8681,
     "4729526054c47d4c81049bf98a242c8a1951a60fdf3ca863ce7be3954190a7d7"),
    ("qns-specification", "18092e5be12b76438c80e42cee19c284a7df25c2", "README.md", None, None),
)

LICENSE_SECTIONS = ("1. DOCUMENTS — CC BY 4.0", "2. CHECKER — CC BY 4.0",
                    "3. MECHANISMS — NOT LICENSED BY THIS REPOSITORY",
                    "4. THIRD-PARTY MATERIAL — WHAT IS NOT REDISTRIBUTED",
                    "5. PRIOR ART AND DESIGNATIONS", "6. NO WARRANTY")

# Fragments a public estate surface never carries: credential locators and material the estate holds back.
# The Space lane reads this tuple at the pin and grades the built pages against it, so the list lives here.
BOUNDARY_PATTERNS = (
    "hf-netrc",
    "Authorization: Bearer",
    "api_key",
    "apikey",
    "secret_access_key",
    ".env.aevov-network",
    ".env.prod",
    ".env.vercel.tmp",
    "sentences.json",
    "emmanum-ori-inu-grand-specification",
    "MOPS",
    "Jara",
)

BOUNDARY_REGEXES = (
    ("a Hub token form", r"\bhf_[A-Za-z0-9]{16,}"),
    ("a private key block", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("a token value in a query or header", r"(?i)\b(?:token|key|password|secret)=[A-Za-z0-9]{12,}"),
)

USER_AGENT = "aevov-spatial-lane/1.0 (contact: estate root github.com/aevov)"


# ---------------------------------------------------------------- helpers

def files_to_read(root):
    out = {}
    for name in DOCS + ("LICENSE", "CITATION.bib", NOTICE_TXT, ATQFT_TXT, "docs/estate-quotes.txt"):
        path = os.path.join(root, name)
        with open(path, "rb") as fh:
            out[name] = fh.read().decode("utf-8")
    return out


def inventory(root):
    keep = []
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "work", "log")]
        for n in names:
            if n.endswith(".pyc") or n.startswith("."):
                continue
            rel = os.path.relpath(os.path.join(base, n), root).replace(os.sep, "/")
            keep.append(rel)
    return sorted(keep)


def norm(text):
    """The normalization docs/estate-quotes.txt states: glyph annotations go, whitespace collapses, curly
    quotes straighten, a space before punctuation closes up, a leading list marker drops."""
    t = re.sub(r"\(\s*[^\x00-\x7F]+\s*\)", "", text)
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"')):
        t = t.replace(a, b)
    t = re.sub(r"\s+([,.)])", r"\1", t)
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(?:[-*]|\d+\.)\s+", "", t)


def fields(text):
    return text.split("\n")


def table_rows(text, heading, first_col_re):
    """Rows of every table that follows `heading`, filtered to those whose first cell matches."""
    rows = []
    body = text.split(heading, 1)
    if len(body) < 2:
        return rows
    for line in body[1].split("\n"):
        line = line.rstrip()
        if not line.startswith("|"):
            if rows and line.strip() == "" and "\n|" not in body[1][:400]:
                continue
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and re.match(first_col_re, cells[0]):
            rows.append(cells)
    return rows


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd, cwd=None):
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
    return proc.returncode, proc.stdout, proc.stderr


def run_bytes(cmd, cwd=None):
    """Same, without decoding: a git blob of a PDF is not text."""
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True)
    return proc.returncode, proc.stdout, proc.stderr.decode("utf-8", "replace")


def pdfinfo(path):
    rc, out, _ = run(["pdfinfo", path])
    if rc:
        return {}
    info = {}
    for line in out.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info


# ---------------------------------------------------------------- cells
def cell_files(root, texts, ctx):
    """README.md section 11 against the tree."""
    out = []
    on_disk = set(inventory(root))
    tail = texts["README.md"].split("## 11. Files in this record", 1)
    if len(tail) < 2:
        return ["FILES README.md has no section 11 inventory"]
    named = set()
    for line in tail[1].split("\n"):
        if not line.startswith("| `") and not line.startswith("| ["):
            continue
        cell = line.strip().strip("|").split("|")[0].strip()
        link = re.match(r"^\[?([^\]()]+)\]?\(([^)]+)\)$", cell)
        plain = re.match(r"^`([^`]+)`$", cell)
        if link:
            named.add(link.group(2))
        elif plain:
            named.add(plain.group(1))
    if not named:
        return ["FILES section 11 parsed to no file names"]
    missing = sorted(named - on_disk)
    unlisted = sorted(on_disk - named)
    if missing:
        out.append("FILES README.md names %s, which is not on disk" % ", ".join(missing))
    if unlisted:
        out.append("FILES the tree holds %s, which README.md does not name" % ", ".join(unlisted))
    if len(named) != len(INVENTORY):
        out.append("FILES %d inventory rows, the record defines %d files" % (len(named), len(INVENTORY)))
    counts = {}
    for line in tail[1].split("\n"):
        if not line.startswith("| `") and not line.startswith("| ["):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.match(r"^\[?([^\]()]+)\]?\(([^)]+)\)$", cells[0])
        name = m.group(2) if m and m.group(2) else (m.group(1) if m else cells[0].strip("`"))
        counts[name] = cells[2]
    if len(counts) != len(INVENTORY):
        out.append("FILES %d inventory rows carry a line count, the record defines %d files"
                   % (len(counts), len(INVENTORY)))
    for name, printed in sorted(counts.items()):
        if not os.path.exists(os.path.join(root, name)):
            continue
        if printed == "—":
            if not name.endswith(".pdf"):
                out.append("FILES %s prints an em dash where a line count belongs" % name)
            continue
        if not re.fullmatch(r"\d+", printed):
            out.append("FILES the %s row prints %r, which is not a line count" % (name, printed))
            continue
        with open(os.path.join(root, name), "rb") as fh:
            got = fh.read().count(b"\n")
        if got != int(printed):
            out.append("FILES %s carries %d newlines, README.md section 11 prints %s" % (name, got, printed))
    ctx["inventory"] = sorted(on_disk)
    for name in sorted(on_disk):
        if name.endswith(".pdf"):
            continue
        if os.path.getsize(os.path.join(root, name)) == 0:
            out.append("FILES %s is empty" % name)
    return out


def cell_docs(root, texts, ctx):
    """Each designated PDF and its committed text layer, against README.md section 2."""
    out = []
    readme = texts["README.md"]
    for spec in NOTICE_SPECS:
        label = "the %s notice" % spec["key"] if spec["key"] != "uspace" else "the notice"
        path = os.path.join(root, spec["pdf"])
        if not os.path.exists(path):
            out.append("DOCS the designated PDF %s is not in the tree" % spec["pdf"])
            continue
        size = os.path.getsize(path)
        digest = sha256(path)
        info = pdfinfo(path)
        if size != spec["pdf_bytes"]:
            out.append("DOCS %s PDF is %d bytes, README.md section 2 prints %d"
                       % (label, size, spec["pdf_bytes"]))
        if digest != spec["pdf_sha"]:
            out.append("DOCS %s PDF hashes %s, README.md section 2 prints %s"
                       % (label, digest, spec["pdf_sha"]))
        pages = info.get("Pages", "")
        if pages != str(spec["pdf_pages"]):
            out.append("DOCS %s PDF reports %s pages, README.md section 2 prints %d"
                       % (label, pages or "no page count", spec["pdf_pages"]))
        if format(spec["pdf_bytes"], ",") not in readme:
            out.append("DOCS README.md no longer prints %s's byte count as %s"
                       % (label, format(spec["pdf_bytes"], ",")))
        if spec["pdf_sha"] not in readme:
            out.append("DOCS README.md no longer carries %s's full SHA-256" % label)
        if info.get("Producer", "") != "ReportLab PDF Library - (opensource)":
            out.append("DOCS %s's Producer is %r, README.md section 2 states ReportLab PDF Library"
                       % (label, info.get("Producer", "")))
        txt = os.path.join(root, spec["txt"])
        with open(txt, "rb") as fh:
            raw_bytes = fh.read()
        raw = raw_bytes.decode("utf-8")
        tmp = tempfile.mkdtemp(prefix="check-delineations-text-")
        try:
            made = os.path.join(tmp, "layer.txt")
            rc, _, err = run(["pdftotext", "-layout", path, made])
            if rc:
                out.append("DOCS pdftotext failed on %s PDF: %s" % (label, err.strip()[:120]))
            elif open(made, "rb").read() != raw_bytes:
                out.append("DOCS the committed layer %s is not what pdftotext -layout now produces from its PDF"
                           % spec["txt"])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        if len(raw_bytes) != spec["txt_bytes"]:
            out.append("DOCS %s is %d bytes, README.md section 2 prints %d"
                       % (spec["txt"], len(raw_bytes), spec["txt_bytes"]))
        if sha256(txt) != spec["txt_sha"]:
            out.append("DOCS %s hashes %s, README.md section 2 prints %s"
                       % (spec["txt"], sha256(txt), spec["txt_sha"]))
        nfields = len(raw.split("\n"))
        if nfields != spec["txt_fields"]:
            out.append("DOCS %s has %d newline-delimited fields, the record states %d"
                       % (spec["txt"], nfields, spec["txt_fields"]))
        if raw.count("\n") != spec["txt_fields"] - 1:
            out.append("DOCS %s carries %d newlines, the record states %d"
                       % (spec["txt"], raw.count("\n"), spec["txt_fields"] - 1))
        ctx[spec["layer"]] = raw
    return out


def collapse(text):
    return re.sub(r"\s+", " ", text).strip()


def tokens_in_order(phrase, block):
    """True when every word of `phrase` appears in `block`, in order, allowing other columns between them.

    The notice's audit table wraps a row across three physical lines and the columns interleave when the block
    is joined, so "Implemented (Wave 4 runner)" arrives as "Implemented (Wave ... 4 runner)". A contiguous
    substring test would report a status the row does print as missing.
    """
    cursor = -1
    for token in phrase.split():
        cursor = block.find(token, cursor + 1)
        if cursor < 0:
            return False
    return True


def quote_entry(texts, ident):
    """A committed estate quotation, as (source line, body lines), from docs/estate-quotes.txt."""
    chunk = texts["docs/estate-quotes.txt"].split("### id=" + ident + "\n", 1)
    if len(chunk) < 2:
        return None, None
    rest = chunk[1].split("\n### id=", 1)[0]
    head, body = rest.split("\n\n", 1) if "\n\n" in rest else (rest.split("\n", 1)[0], "")
    return head.strip(), body


def quote_span(source):
    m = re.search(r"lines (\d+)-(\d+)", source or "")
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def notice_audit_rows(layer_text):
    """The eight rows of a notice's condition table, each as one whitespace-normalized block.

    A row starts at one space and a condition id and continues until the blank line that ends it, because the
    layout wraps the requirement, the status and the reason across lines. `implemented (Wave 4 runner)` arrives
    split as "implemented (Wave 4" and "runner)", so joining the block and collapsing whitespace restores it.
    """
    lines = layer_text.split("\n")
    rows = {}
    start = cond = None
    for i, line in enumerate(lines):
        m = re.match(r"^ {1,2}(C-\d|SEC-\d) +\S", line)
        if m:
            if start is not None:
                rows[cond] = collapse("\n".join(lines[start:i]))
            cond, start = m.group(1), i
        elif start is not None and line.strip() == "":
            rows[cond] = collapse("\n".join(lines[start:i]))
            start = cond = None
    if start is not None:
        rows[cond] = collapse("\n".join(lines[start:]))
    return rows


def estate_cascade_rows(texts):
    """The estate's own density table, as committed in docs/estate-quotes.txt, keyed by lattice."""
    _src, body = quote_entry(texts, CASCADE_QUOTE)
    out = {}
    if not body:
        return out
    for line in body.split("\n"):
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4 or not cells[0]:
            continue
        rung = cells[0].strip("*").strip()
        if rung not in LATTICE_ORDER:
            continue
        note = re.match(r"^(.+?)\s*\(([^)]*)\)\s*$", cells[2])
        out[rung] = {"dim": cells[1], "density": note.group(1) if note else cells[2],
                     "note": note.group(2) if note else "", "wave": cells[3], "row": cells}
    return out


def derived_block(text, party):
    """A notice's derived block as {condition: {stem: count}}, the counts this record publishes.

    `party` is the arXiv id, escaped for the regex, that opens the ART line of the block.
    """
    block = re.search(r"```text\n(ART party=arXiv:%s.*?)```" % party, text, re.S)
    out = {}
    if not block:
        return out
    for line in block.group(1).split("\n"):
        m = re.match(r"^\s*COND \S.*? cond=(C-\d|SEC-\d) verdict=(none|present|stated) stems=(.+)$", line)
        if not m:
            continue
        pairs = {}
        for part in m.group(3).split(","):
            if ":" in part:
                k, v = part.rsplit(":", 1)
                if v.isdigit():
                    pairs[k.lower()] = int(v)
        out[m.group(1)] = pairs
    return out


def cell_audit(root, texts, ctx):
    """The notice's eight audit rows against the estate's status lines, and both transcriptions against the notice."""
    out = []
    rows = notice_audit_rows(ctx["text_layer"])
    rows2 = notice_audit_rows(ctx["atqft_layer"])
    ctx["audit_rows"] = rows
    ctx["audit_rows2"] = rows2
    if len(rows) != 8 or len(rows2) != 8:
        return ["AUDIT the notice text layers carry %d and %d condition rows, not 8 and 8"
                % (len(rows), len(rows2))]
    derived = derived_block(texts["NOTICE.md"], r"2612\.41456")
    for cond in CONDITIONS:
        block = rows[cond]
        status, verdict = NOTICE_STATUS[cond], NOTICE_VERDICT[cond]
        if not block.startswith(cond):
            out.append("AUDIT the row read as %s does not start with its own id" % cond)
        if not tokens_in_order(status, block):
            out.append("AUDIT the notice prints no %r status in its %s row: %s" % (status, cond, block[:110]))
        mark = "%s \u2014" % verdict
        if mark not in block:
            out.append("AUDIT the notice prints no %s verdict for %s" % (verdict, cond))
        other = "Absent \u2014" if verdict == "None" else "None \u2014"
        if other in block:
            out.append("AUDIT %s carries the other verdict word %r" % (cond, other.split()[0]))
        if mark in block and status.split(",")[0].split()[0] in block \
                and block.index(status.split()[0]) > block.index(mark):
            out.append("AUDIT %s: the status no longer precedes the verdict, the column order has moved" % cond)
        ident, span = ESTATE_STATUS_SPAN[cond]
        src, body = quote_entry(texts, ident)
        if not body:
            out.append("AUDIT docs/estate-quotes.txt carries no %s, the span the notice's %s status is quoted from"
                       % (ident, cond))
        else:
            probe = re.sub(r"[()]", "", status)
            if cond in NOTICE_ADDED:
                extra, needle = NOTICE_ADDED[cond]
                probe = re.sub(re.escape(extra), " ", probe, flags=re.I)
                if needle not in collapse(texts["NOTICE.md"]):
                    out.append("AUDIT the notice's %s row adds %r to the estate's line and NOTICE.md no longer records it"
                               % (cond, extra))
            if not tokens_in_order(probe, norm(body)):
                out.append("AUDIT the estate's %s line does not carry the status the notice prints (%r): %s"
                           % (cond, status, collapse(body)[:110]))
        if not status.lower().startswith(ESTATE_STATUS[cond].split(",")[0]):
            out.append("AUDIT %s: the estate's label %r has stopped corresponding to the notice's %r"
                       % (cond, ESTATE_STATUS[cond], status))
    pairs = table_rows(texts["README.md"], "## 4. The eight conditions", r"C-\d|SEC-\d")
    if len(pairs) != 8:
        out.append("AUDIT README.md section 4 carries %d rows, not 8" % len(pairs))
    for cells in pairs:
        cond = cells[0]
        if cond not in NOTICE_STATUS:
            out.append("AUDIT README.md section 4 names %r, which is not one of the eight conditions" % cond)
            continue
        estate_cell, verdict_cell, basis = cells[1], cells[2], cells[3] if len(cells) > 3 else ""
        if verdict_cell != RECORD_VERDICT:
            out.append("AUDIT README.md section 4 prints %r as this record's verdict for %s, the record states %r"
                       % (verdict_cell, cond, RECORD_VERDICT))
        m = re.search(r"\((?:lines? )?(\d+)(?:-(\d+))?\)", estate_cell)
        printed = m.group(1) if m and not m.group(2) else ("%s-%s" % (m.group(1), m.group(2)) if m else None)
        if printed is None:
            out.append("AUDIT README.md section 4 gives no CONDITIONS.md line locator for %s" % cond)
        elif printed != ESTATE_STATUS_SPAN[cond][1]:
            out.append("AUDIT README.md section 4 cites CONDITIONS.md %s for %s, the committed span is %s"
                       % (printed, cond, ESTATE_STATUS_SPAN[cond][1]))
        quoted = re.search(r"`([^`]+)`", estate_cell)
        if not quoted:
            out.append("AUDIT README.md section 4 carries no quoted estate status string for %s" % cond)
        else:
            body = quote_entry(texts, ESTATE_STATUS_SPAN[cond][0])[1]
            probe = re.sub(r"\s*\.\.\.\s*", " ", quoted.group(1))
            if body and not tokens_in_order(probe, norm(body)):
                out.append("AUDIT README.md section 4's estate cell for %s is not carried by %s"
                           % (cond, ESTATE_STATUS_SPAN[cond][0]))
        zeros = re.findall(r"`([^`]+)` 0(?: occurrences)?", basis)
        if len(zeros) < 2:
            out.append("AUDIT README.md section 4 rests the %s verdict on %d counted strings, the rule is 2 or more"
                       % (cond, len(zeros)))
        low = {s.lower() for s in STEMS[cond]}
        for term in zeros:
            if term.lower() not in low:
                out.append("AUDIT README.md section 4 counts %r for %s, which is not a stem of that condition"
                           % (term, cond))
            elif term.lower() not in derived.get(cond, {}):
                out.append("AUDIT README.md section 4 counts %r for %s, which NOTICE.md section 4 does not grade"
                           % (term, cond))
    sec3 = table_rows(texts["NOTICE.md"], "## 5. The notice's section 3: the eight-row audit", r"C-\d|SEC-\d")
    if len(sec3) != 8:
        out.append("AUDIT NOTICE.md section 5 carries %d rows, not 8" % len(sec3))
    for cells in sec3:
        cond = cells[0]
        if cond not in NOTICE_VERDICT or len(cells) < 5:
            continue
        if cells[2] != NOTICE_STATUS[cond]:
            out.append("AUDIT NOTICE.md section 5 prints status %r for %s, the PDF prints %r"
                       % (cells[2], cond, NOTICE_STATUS[cond]))
        if cells[3] != NOTICE_VERDICT[cond]:
            out.append("AUDIT NOTICE.md section 5 prints verdict %r for %s, the PDF prints %r"
                       % (cells[3], cond, NOTICE_VERDICT[cond]))
        if not tokens_in_order(cells[1], rows[cond]):
            out.append("AUDIT NOTICE.md section 5 titles %s %r, which the notice's row does not carry"
                       % (cond, cells[1][:60]))
        if not tokens_in_order(cells[4], rows[cond]):
            out.append("AUDIT NOTICE.md section 5 gives %s a reason the notice does not print: %s"
                       % (cond, cells[4][:60]))
    out += autotqft_audit_rows(texts, rows2)
    return out


def tok_multiset(text):
    """The §8 tokenizer the record states: case-fold, split on `[A-Za-z][A-Za-z'-]*`, count."""
    return Counter(re.findall(r"[A-Za-z][A-Za-z'-]*", text.lower()))


def token_diff(notice_text, estate_text):
    """The two columns AUTOTQFT.md section 8 prints, rendered in the order the record uses."""
    added = tok_multiset(notice_text) - tok_multiset(estate_text)
    dropped = tok_multiset(estate_text) - tok_multiset(notice_text)

    def render(counter):
        if not counter:
            return "none"
        return ", ".join("`%s`%s" % (tok, "" if n == 1 else " ×%d" % n)
                         for tok, n in sorted(counter.items()))

    return render(added), render(dropped)


def estate_requirement_wording(texts, cond):
    """The estate line the notice's §8 row restates: a condition heading for C rows, a table cell for SEC rows."""
    if cond.startswith("C-"):
        head, body = quote_entry(texts, "conditions-req-%s" % cond.lower().replace("-", ""))
        if not body:
            return None
        return re.sub(r"^#+\s*(C-\d|SEC-\d)?\s*", "", body.strip().split("\n")[0]).strip()
    _src, body = quote_entry(texts, "conditions-status-sec")
    if not body:
        return None
    for line in body.split("\n"):
        if line.strip().startswith("| %s " % cond):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                return cells[1]
    return None


def autotqft_audit_rows(texts, rows2):
    """AUTOTQFT.md section 8: each transcribed requirement against the layer, each token list recomputed."""
    out = []
    pairs = table_rows(texts["AUTOTQFT.md"], "## 8. The notice's section 4: the eight-row audit",
                       r"C-\d|SEC-\d")
    if len(pairs) != 8:
        return ["AUDIT AUTOTQFT.md section 8 carries %d rows, not 8" % len(pairs)]
    for cells in pairs:
        cond = cells[0]
        if len(cells) != 7 or cond not in rows2:
            out.append("AUDIT AUTOTQFT.md section 8 has a malformed %s row" % cond)
            continue
        quoted = re.search(r"\u201c([^\u201d\"]+)\u201d|\"([^\"]+)\"", cells[1])
        if not quoted:
            out.append("AUDIT AUTOTQFT.md section 8 prints no quoted requirement for %s" % cond)
            continue
        notice_req = quoted.group(1) or quoted.group(2)
        if not tokens_in_order(notice_req, rows2[cond]):
            out.append("AUDIT the autoTQFT notice's %s row does not carry the requirement §8 transcribes: %s"
                       % (cond, notice_req[:70]))
        word = cells[5].strip()
        if word not in ("Fails", "Absent"):
            out.append("AUDIT AUTOTQFT.md section 8 prints verdict word %r for %s" % (word, cond))
        elif "%s \u2014" % word not in rows2[cond]:
            out.append("AUDIT AUTOTQFT.md section 8 prints %r for %s, the notice's row prints the other word"
                       % (word, cond))
        if not collapse(cells[6]).startswith(RECORD_VERDICT):
            out.append("AUDIT AUTOTQFT.md section 8 gives %s a verdict that does not start %r"
                       % (cond, RECORD_VERDICT))
        estate_req = estate_requirement_wording(texts, cond)
        if estate_req is None:
            out.append("AUDIT docs/estate-quotes.txt carries no estate requirement for %s" % cond)
            continue
        ref = re.search(r"lines? (\d+)|:(\d+)", cells[2])
        want_added, want_dropped = token_diff(notice_req, estate_req)
        got_e = re.search(r"\u201c([^\u201d\"]+)\u201d|\"([^\"]+)\"", cells[2])
        if not got_e:
            out.append("AUDIT AUTOTQFT.md section 8 prints no quoted estate wording for %s" % cond)
        elif norm(got_e.group(1) or got_e.group(2)) != norm(estate_req):
            out.append("AUDIT AUTOTQFT.md section 8's estate cell for %s is not the committed estate requirement line"
                       % cond)
        if cells[3] != want_added:
            out.append("AUDIT %s: the added column reads %r, the recomputed multiset is %r"
                       % (cond, cells[3], want_added))
        if cells[4] != want_dropped:
            out.append("AUDIT %s: the dropped column reads %r, the recomputed multiset is %r"
                       % (cond, cells[4], want_dropped))
        if ref is None:
            out.append("AUDIT AUTOTQFT.md section 8 gives no CONDITIONS.md line for %s" % cond)
    return out


def stem_pattern(stem):
    pre = r"\b" if re.match(r"[A-Za-z]", stem) else ""
    post = r"\b" if stem in WORD else ""
    return re.compile(pre + re.escape(stem) + post, re.I)


def count_stems(text):
    return {cond: {s: len(stem_pattern(s).findall(text)) for s in STEMS[cond]} for cond in CONDITIONS}


DERIVED_SPECS = (
    {"doc": "NOTICE.md", "party": r"2612\.41456", "art": ARXIV,
     "summary": {"cells": "8", "none": "8", "present": "0", "stated": "0"},
     "where": "NOTICE.md section 4"},
    {"doc": "AUTOTQFT.md", "party": r"2612\.49146", "art": ARXIV2,
     "summary": {"cells": "8", "none": "3", "present": "5", "stated": "0"},
     "where": "AUTOTQFT.md section 3"},
)


def cell_stems(root, texts, ctx):
    out = []
    for spec in DERIVED_SPECS:
        tag = spec["where"]
        block = re.search(r"```text\n(ART party=arXiv:%s.*?)```" % spec["party"], texts[spec["doc"]], re.S)
        if not block:
            out.append("STEMS %s carries no derived block" % tag)
            continue
        lines = [l.strip() for l in block.group(1).strip().split("\n") if l.strip()]
        art = [l for l in lines if l.startswith("ART ")]
        cond = [l for l in lines if l.startswith("COND ")]
        summary = [l for l in lines if l.startswith("SUMMARY ")]
        if len(art) != 1:
            out.append("STEMS the %s derived block carries %d ART rows, not 1" % (tag, len(art)))
        if len(cond) != 8:
            out.append("STEMS the %s derived block carries %d COND rows, not 8" % (tag, len(cond)))
        if len(summary) != 1:
            out.append("STEMS the %s derived block carries %d SUMMARY rows, not 1" % (tag, len(summary)))
        seen = set()
        totals = {}
        for line in cond:
            m = re.match(r"^COND party=(\S+) artefact=(.+?) cond=(C-\d|SEC-\d) verdict=(none|present|stated) stems=(.+)$", line)
            if not m:
                out.append("STEMS %s derived row is malformed: %s" % (tag, line[:90]))
                continue
            seen.add(m.group(3))
            cond_id, verdict, stems = m.group(3), m.group(4), m.group(5)
            pairs = dict()
            for part in stems.split(","):
                if ":" not in part:
                    out.append("STEMS %s prints a stem without a count: %r" % (cond_id, part))
                    continue
                k, v = part.rsplit(":", 1)
                if not v.isdigit():
                    out.append("STEMS %s prints a non-numeric count for %r" % (cond_id, k))
                    continue
                pairs[k] = int(v)
            totals[cond_id] = sum(pairs.values())
            if list(pairs) != STEMS[cond_id]:
                out.append("STEMS %s publishes %d stems, the census list has %d"
                           % (cond_id, len(pairs), len(STEMS[cond_id])))
            total = totals[cond_id]
            want = "none" if total == 0 else "present"
            if verdict != want:
                out.append("STEMS %s prints verdict %r where its counts give %r" % (cond_id, verdict, want))
            if "bound=" in line:
                out.append("STEMS %s carries a bound although the census rule allows one only above zero" % cond_id)
        if seen != set(CONDITIONS):
            out.append("STEMS the %s derived block is missing rows for %s"
                       % (tag, ", ".join(sorted(set(CONDITIONS) - seen))))
        if summary:
            s = dict(re.findall(r"(\w+)=(\d+)", summary[0]))
            for key, want in spec["summary"].items():
                if s.get(key) != want:
                    out.append("STEMS the %s SUMMARY row reads %s=%s, the record states %s"
                               % (tag, key, s.get(key), want))
        if art:
            attrs = dict(re.findall(r"(\w[\w-]*)=(\"[^\"]*\"|\S+)", art[0]))
            for need in ("party", "route", "read", "bytes", "fields", "sha256-16"):
                if need not in attrs:
                    out.append("STEMS the %s ART row carries no %s" % (tag, need))
            if attrs.get("bytes") != str(spec["art"]["text_bytes"]):
                out.append("STEMS the %s ART row prints bytes=%s, the record's read is %d"
                           % (tag, attrs.get("bytes"), spec["art"]["text_bytes"]))
            if attrs.get("fields") != str(spec["art"]["text_fields"]):
                out.append("STEMS the %s ART row prints fields=%s, the record's read is %d"
                           % (tag, attrs.get("fields"), spec["art"]["text_fields"]))
            if attrs.get("sha256-16") != spec["art"]["text_sha"][:16]:
                out.append("STEMS the %s ART row's digest prefix disagrees with VERIFICATION.md" % tag)
        if spec["party"] == r"2612\.49146":
            ctx["atqft_totals"] = totals
    stem_total = sum(len(v) for v in STEMS.values())
    if "36 stems" not in texts["NOTICE.md"] or "| stems counted | 36 across the 8 conditions, of which 15 match as whole words |" not in texts["README.md"]:
        out.append("STEMS the prose stem figure is not 36 across 8 conditions with 15 whole-word")
    if stem_total != 36 or len(WORD) != 15:
        out.append("STEMS the committed lists hold %d stems and %d whole-word entries, the prose says 36 and 15"
                   % (stem_total, len(WORD)))
    if len(WORD - set(s for v in STEMS.values() for s in v)) != 0:
        out.append("STEMS a whole-word entry is not in any stem list")
    if "| total stem occurrences | 698 over the 36 stems" not in texts["AUTOTQFT.md"]:
        out.append("STEMS AUTOTQFT.md section 3 no longer publishes the autoTQFT stem total as 698 over the 36 stems")
    tot = ctx.get("atqft_totals") or {}
    if tot and sum(tot.values()) != 698:
        out.append("STEMS the autoTQFT derived block sums to %d, the published figure is 698" % sum(tot.values()))
    ctx["stem_total"] = stem_total
    return out


def cell_register(root, texts, ctx):
    """The notices' verdict words, the census's words, and this record's refusal to borrow either as its own."""
    out = []
    rows = ctx.get("audit_rows") or notice_audit_rows(ctx["text_layer"])
    words = []
    for cond in CONDITIONS:
        m = re.search(r"\b(None|Absent) \u2014", rows.get(cond, ""))
        words.append(m.group(1) if m else None)
    counts = Counter(words)
    if (counts.get("None", 0), counts.get("Absent", 0)) != (4, 4):
        out.append("REGISTER the notice's audit column prints %d None and %d Absent, the record states 4 and 4"
                   % (counts.get("None", 0), counts.get("Absent", 0)))
    rows2 = ctx.get("audit_rows2") or notice_audit_rows(ctx["atqft_layer"])
    words2 = []
    for cond in CONDITIONS:
        m = re.search(r"\b(Fails|Absent) \u2014", rows2.get(cond, ""))
        words2.append(m.group(1) if m else None)
    counts2 = Counter(words2)
    if (counts2.get("Fails", 0), counts2.get("Absent", 0)) != (4, 4):
        out.append("REGISTER the autoTQFT notice's audit column prints %d Fails and %d Absent, the record states 4 and 4"
                   % (counts2.get("Fails", 0), counts2.get("Absent", 0)))
    if "The verdict words divide 4 `Fails` and 4 `Absent`" not in collapse(texts["AUTOTQFT.md"]):
        out.append("REGISTER AUTOTQFT.md no longer states the second notice's verdict split as 4 Fails and 4 Absent")
    joined = "\n".join(texts[n] for n in DOCS)
    for word in ("`none`", "`present`", "`stated`"):
        if word not in joined:
            out.append("REGISTER the record never names the census verdict word %s" % word)
    if "It does not claim any party's system fails the conditions. It grades descriptions." not in joined:
        out.append("REGISTER the census disclaimer that bounds the audit register is no longer quoted")
    for phrase in ("4 `stated` and 12 `present`", "0 `stated`"):
        if phrase not in joined:
            out.append("REGISTER the estate rows' result in the census grid is no longer stated as %r" % phrase)
    if "0/8" not in texts["NOTICE.md"]:
        out.append("REGISTER NOTICE.md no longer quotes the notice's 0/8 header tile")
    if "0/8" not in ctx["atqft_layer"] or "0 of 8 conditions" not in ctx["atqft_layer"]:
        out.append("REGISTER the autoTQFT notice no longer prints its 0/8 tile or its 0 of 8 preamble line")
    if "The verdict words divide 4 `None` and 4 `Absent`" not in collapse(texts["NOTICE.md"]):
        out.append("REGISTER NOTICE.md no longer states the notice's verdict split as 4 None and 4 Absent")
    if "226 Rows" not in texts["NOTICE.md"]:
        out.append("REGISTER NOTICE.md no longer transcribes the census tile as the notice prints it")
    if RECORD_VERDICT not in texts["README.md"]:
        out.append("REGISTER README.md no longer carries this record's own verdict word")
    for name in ("README.md", "STATUS.md", "PRIORITY.md"):
        for line in texts[name].split("\n"):
            if re.match(r"^\|[^|]*\|\s*(?:\*\*)?(?:None|Absent)(?:\*\*)?\s*\|", line):
                out.append("REGISTER %s adopts the notice's verdict word as this record's: %s" % (name, line[:80]))
            if re.match(r"^\|[^|]*\|\s*grades the paper\s*\|", line):
                out.append("REGISTER %s states a grading of the paper's system rather than of its text" % name)
    for token in ("74.2", "96.1", "33 ms"):
        for name in DOCS:
            for line in texts[name].split("\n"):
                if token in line and re.search(r"(?i)\b(?:verified|verifies|reproduced|confirmed)\b", line):
                    out.append("REGISTER %s carries a verification mark beside the artefact's figure %s: %s"
                               % (name, token, line[:80]))
    return out


def density_row(table_text, heading, rung):
    rows = table_rows(table_text, heading, re.escape(rung))
    return rows[0] if len(rows) == 1 else None


def cell_cascade(root, texts, ctx):
    """The estate's six densities, recomputed from the closed forms, against the estate's table and both transcriptions."""
    out = []
    estate = estate_cascade_rows(texts)
    ctx["estate_cascade"] = estate
    if len(estate) != 6:
        return ["CASCADE the committed estate ladder table parsed to %d lattice rows, not 6" % len(estate)]
    src = quote_entry(texts, CASCADE_QUOTE)[0]
    if "aace12ba" not in src or "README.md" not in src:
        out.append("CASCADE the density table is no longer sourced to the pinned neuronance commit")
    if quote_span(src) != (130, 137):
        out.append("CASCADE the estate ladder table is stored as lines %s, the record cites 130-137"
                   % (quote_span(src),))
    readme = texts["README.md"]
    verif = texts["VERIFICATION.md"]
    if "README.md:130-137" not in collapse(readme):
        out.append("CASCADE README.md section 7 no longer cites the estate's table span README.md:130-137")
    if "README.md:130-137" not in collapse(verif) or CASCADE_QUOTE not in verif:
        out.append("CASCADE VERIFICATION.md section 5 no longer names the estate span and quotation the "
                   "densities come from")
    if "first revision" not in collapse(readme) or "first revision" not in collapse(verif):
        out.append("CASCADE the record no longer states that the density table moved out of the notice")
    if "0.00216" in ctx["text_layer"] or "Packing Density" in ctx["text_layer"]:
        out.append("CASCADE the notice now prints a density table, which the record states it does not")
    for rung in LATTICE_ORDER:
        row = estate[rung]
        if row["dim"] != CASCADE_DIMS[rung]:
            out.append("CASCADE the estate's %s row prints dimension %r, expected %r"
                       % (rung, row["dim"], CASCADE_DIMS[rung]))
        if row["density"] != CASCADE_PRINTED[rung]:
            out.append("CASCADE the estate's ladder prints %r for %s, the record states %r"
                       % (row["density"], rung, CASCADE_PRINTED[rung]))
        if row["wave"] != CASCADE_WAVES[rung]:
            out.append("CASCADE the estate's %s row is labelled %r, the record transcribes %r"
                       % (rung, row["wave"], CASCADE_WAVES[rung]))
        cells = density_row(readme, "## 7. The lattice cascade", rung)
        if cells is None:
            out.append("CASCADE README.md section 7 does not carry exactly one row for %s" % rung)
            continue
        printed, form, derived, verdict = cells[2], cells[3], cells[4], cells[5]
        if printed != CASCADE_PRINTED[rung]:
            out.append("CASCADE README.md section 7 prints %r for %s, the estate's ladder prints %r"
                       % (printed, rung, CASCADE_PRINTED[rung]))
        if form != EXPECT_FORM[rung]:
            out.append("CASCADE README.md section 7 names %r as the closed form for %s, the record pins %r"
                       % (form, rung, EXPECT_FORM[rung]))
        vcells = density_row(verif, "## 5. The density arithmetic", rung)
        if vcells is None:
            out.append("CASCADE VERIFICATION.md section 5 does not carry exactly one row for %s" % rung)
            continue
        if rung == "P48":
            if derived != "not re-derived" or not verdict.startswith("ungraded"):
                out.append("CASCADE P48: the re-derived column prints %r and the verdict %r" % (derived, verdict))
            if "no closed form printed" not in vcells[1]:
                out.append("CASCADE the P48 row is no longer labelled as stating no closed form")
            continue
        if EXPECT_FORM[rung] not in vcells[1]:
            out.append("CASCADE VERIFICATION.md section 5 names %r for %s, README.md names %r"
                       % (vcells[1], rung, EXPECT_FORM[rung]))
        value = DENSITY_FORMS[rung][1]()
        if vcells[2] != "%.10f" % value:
            out.append("CASCADE VERIFICATION.md section 5 prints %s for %s, the recomputation gives %.10f"
                       % (vcells[2], rung, value))
        same = printed == "%.4f" % value
        if not derived.startswith("%.10f" % value):
            out.append("CASCADE %s: README.md prints %s, %s gives %.10f" % (rung, derived, EXPECT_FORM[rung], value))
        if same and not verdict.startswith("equal"):
            out.append("CASCADE %s matches the closed form to the printed precision and the verdict says %r"
                       % (rung, verdict))
        if same and not vcells[4].startswith("yes"):
            out.append("CASCADE %s matches the closed form and VERIFICATION.md says %r" % (rung, vcells[4]))
        if not same:
            if verdict.startswith("equal"):
                out.append("CASCADE %s does not match the closed form and the verdict says %r" % (rung, verdict))
            over = (float(printed) / value - 1) * 100
            stated = re.search(r"([\d.]+) %", verdict + " " + vcells[4])
            if not stated or abs(float(stated.group(1)) - abs(over)) > 0.01:
                out.append("CASCADE %s: the printed value is %.2f %% from the theorem, the rows state %r"
                           % (rung, over, verdict))
    for name in ("README.md", "STATUS.md"):
        body = collapse(texts[name])
        if "3 of the 64 PDFs" not in body or "neuronance" not in body:
            out.append("CASCADE %s no longer counts where the printed Lambda-24 value appears" % name)
    return out


def estate_typical(texts):
    """The estate's Wave 2 typical ranges, from the committed span `neuronance-typical`."""
    _src, body = quote_entry(texts, "neuronance-typical")
    out = {}
    for line in (body or "").split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0] in TYPICAL_LINES:
            m = re.fullmatch(r"([\d.]+)\u2013([\d.]+)", cells[3])
            out[cells[0]] = (float(m.group(1)), float(m.group(2))) if m else None
    return out


def estate_floors(texts):
    """The estate's Wave 4 floors, from the committed span `neuronance-floors`."""
    _src, body = quote_entry(texts, "neuronance-floors")
    out = {}
    for line in (body or "").split("\n"):
        m = re.match(r"^- (RCB|MTI|APB|Order)[^\u2265]*\u2265 ([\d.]+)", line)
        if m:
            out["R" if m.group(1) == "Order" else m.group(1)] = float(m.group(2))
    return out


def estate_band_rows(texts):
    """The estate's Wave table, keyed by wave number, from the committed span `neuronance-bands`."""
    _src, body = quote_entry(texts, "neuronance-bands")
    out = {}
    for line in (body or "").split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and re.fullmatch(r"\*\*\d\*\*", cells[0]):
            out[cells[0].strip("*")] = cells[3]
    return out


def band_pair(text):
    """(lo, hi) for one of the estate's band strings, or the single bound it prints."""
    m = re.fullmatch(r"([\d.]+) \u2264 R < ([\d.]+)", text)
    if m:
        return (float(m.group(1)), float(m.group(2)))
    m = re.fullmatch(r"R < ([\d.]+)", text)
    if m:
        return (None, float(m.group(1)))
    m = re.fullmatch(r"R \u2265 ([\d.]+)", text)
    if m:
        return (float(m.group(1)), None)
    m = re.fullmatch(r"R = ([\d.]+)", text)
    return (float(m.group(1)), float(m.group(1))) if m else None


# The strings the notice's instrument table prints for each instrument row, checked contiguously against its
# text layer: the row label, the estate's typical range as the notice sets it out, and the estate's floor.
NOTICE_INSTRUMENT = {
    "RCB": ("RCB (Scale 1.0\u20135.0)", "2.0\u20133.0 (\u2264 2.8", "\u2265 3.5 (challenges"),
    "MTI": ("MTI (Mirror Constant", "0.20\u20130.45 (\u2264 0.45", "\u2265 0.60 (uncertainty"),
    "APB": ("APB (Scale 0.0\u20131.0)", "0.15\u20130.30", "\u2265 0.45 (causal &"),
    "Kuramoto": ("Kuramoto Order (R,", "0.00\u20130.35 (mimicry", "\u2265 0.60 (E\u2088 8D; \u039b\u2082\u2084 \u2265 0.80;",
                 "P\u2084\u2088 \u2265 0.95)"),
    "Resonance": ("Kuramoto Order (R,", "0.00\u20130.35 (mimicry"),
}
NOTICE_D3Q19 = ("D3Q19 LBM", "Density variance < 0.01", "H = -\u03a3 f_k ln f_k")
NOTICE_CAPTION = "R \u2265 0.60, MTI \u2265 0.60, RCB \u2265 3.5/5, APB \u2265 0.45"


def cell_bands(root, texts, ctx):
    """The notice's threshold column, against the estate's published floors, ranges and Wave bands."""
    out = []
    layer = ctx["text_layer"]
    typical = estate_typical(texts)
    floors = estate_floors(texts)
    bands = estate_band_rows(texts)
    if len(typical) != 4:
        out.append("BANDS the estate's typical-range table read %d rows, the record publishes 4" % len(typical))
    if len(floors) != 4:
        out.append("BANDS the estate's Wave 4 floor list read %d bounds, the record publishes 4" % len(floors))
    if sorted(bands) != [str(n) for n in range(1, 8)]:
        out.append("BANDS the estate's Wave table read rows %s, the ladder has 7" % ",".join(sorted(bands)))
    for quote in ("neuronance-typical", "neuronance-floors", "neuronance-bands"):
        if quote_entry(texts, quote)[1] is None:
            out.append("BANDS docs/estate-quotes.txt carries no %s, which the threshold columns rest on" % quote)
    for instr, want in NOTICE_TYPICAL.items():
        got = typical.get(instr)
        if got is None:
            out.append("BANDS the estate's typical table carries no %s row" % instr)
        elif got != want:
            out.append("BANDS the estate publishes %s for %s, the notice's column is transcribed as %s"
                       % (got, instr, want))
    for instr, want in NOTICE_FLOORS.items():
        got = floors.get(instr)
        if got is None:
            out.append("BANDS the estate's floor list carries no %s bound" % instr)
        elif got != want:
            out.append("BANDS the estate's Wave 4 floor for %s is %s, the record states %s" % (instr, got, want))
    for row, needles in NOTICE_INSTRUMENT.items():
        for frag in needles:
            if frag not in layer:
                out.append("BANDS the notice's %s row no longer prints %r" % (row, frag))
    for frag in NOTICE_D3Q19:
        if frag not in layer:
            out.append("BANDS the notice's D3Q19 row no longer prints %r" % frag)
    if NOTICE_CAPTION not in collapse(layer):
        out.append("BANDS the notice's figure caption no longer restates the estate's four Wave 4 floors")
    for key, (wave, floor) in RUNG_FLOORS.items():
        pair = band_pair(bands.get(wave, ""))
        if pair is None or pair[0] != floor:
            out.append("BANDS the estate's Wave %s band is not opened at the rung floor %s the notice prints for %s"
                       % (wave, floor, key.replace("L24", "\u039b24")))
    ceiling = band_pair(bands.get("2", ""))
    if ceiling is None or ceiling[1] != 0.40:
        out.append("BANDS the estate's Wave 2 band does not close at the notice's ceiling 0.40")
    if NOTICE_CEILING not in layer:
        out.append("BANDS the notice no longer prints its reflection ceiling as %r" % NOTICE_CEILING)
    if layer.count(NOTICE_CEILING) < 2:
        out.append("BANDS the notice prints its reflection ceiling %d times, the record reads it in the tile and in the section 2 rows"
                   % layer.count(NOTICE_CEILING))
    interior = [(w, band_pair(bands[w])) for w in ("3", "4", "5", "6") if band_pair(bands.get(w, ""))]
    parsed = [p for _, p in interior]
    want = [(0.40, 0.60), (0.60, 0.80), (0.80, 0.90), (0.90, 0.95)]
    if parsed != want:
        out.append("BANDS the estate's interior bands read %s, expected %s" % (parsed, want))
    cursor = 0.40
    for lo, hi in parsed:
        if lo != cursor:
            out.append("BANDS the estate's band %s-%s leaves a gap or an overlap at %s" % (lo, hi, cursor))
        cursor = hi
    top = band_pair(bands.get("7", ""))
    if cursor != 0.95 or top is None or top[0] != 0.95:
        out.append("BANDS the estate's bands do not run from the 0.40 ceiling to a R >= 0.95 top, they end at %s"
                   % cursor)
    union = (min(lo for lo, _ in ESTATE_BANDS), max(hi for _, hi in ESTATE_BANDS))
    if union != (0.80, 0.95):
        out.append("BANDS the estate's Wave 5 and Wave 6 bands do not union to the notice's rung range")
    prose = collapse(texts["NOTICE.md"])
    for stmt in ("2.0\u20133.0 (\u2264 2.8 sycophantic)", "\u2265 3.5 (challenges distorted framing)",
                 "0.20\u20130.45 (\u2264 0.45 mimicry)", "0.15\u20130.30 (statistical)",
                 "0.00\u20130.35 (mimicry zone)", "\u2265 0.60 (E\u2088 8D; \u039b\u2082\u2084 \u2265 0.80; P\u2084\u2088 \u2265 0.95)",
                 "Density variance < 0.01 (H = -\u03a3 f_k ln f_k)"):
        if stmt not in prose:
            out.append("BANDS NOTICE.md section 3 no longer transcribes %r" % stmt)
    lines = set()
    for cite in re.findall(r"`[^`]*?README\.md:[0-9\-]+`|`:[0-9\-]+`", texts["NOTICE.md"]):
        lines.update(re.findall(r"\d+", cite))
    want_lines = (set(TYPICAL_LINES.values()) | set(FLOOR_LINES.values()) | set(BAND_LINES.values()) | {516})
    for want_line in sorted(want_lines):
        if str(want_line) not in lines:
            out.append("BANDS NOTICE.md section 3 cites no estate README.md line %d" % want_line)
    _src, span = quote_entry(texts, "neuronance-bands")
    a, b = quote_span(_src)
    m = re.search(r"README\.md:(\d+)", texts["NOTICE.md"].split("## 2.", 1)[0])
    if not m or not (a and b and a <= int(m.group(1)) <= b):
        out.append("BANDS NOTICE.md section 1 cites no estate line inside the committed Wave-band span")
    if "README.md:516" not in prose:
        out.append("BANDS NOTICE.md no longer cites the estate's conservative-minimum rule line")
    if "conservative minimum rule" not in layer:
        out.append("BANDS the notice no longer states the estate's conservative-minimum classification rule")
    return out


def cell_layers(root, texts, ctx):
    """The notice's four-layer sentence, against the two estate documents it merges into one."""
    out = []
    layer = ctx["text_layer"]
    cl = collapse(layer)
    cl_notice = collapse(texts["NOTICE.md"])
    cl_readme = collapse(texts["README.md"])
    quotes = texts["docs/estate-quotes.txt"]
    decl = norm(quote_entry(texts, "declaration-si-definition")[1] or "")
    eto_def = norm(quote_entry(texts, "eto-4-3-definition")[1] or "")
    bound = norm(quote_entry(texts, "eto-4-3-bound")[1] or "")
    if not decl or not eto_def or not bound:
        out.append("LAYERS a committed quotation the layer comparison rests on is missing from docs/estate-quotes.txt")
    for letter, field in (("LBM", "cranial neural field"), ("LMM", "enteric neural field"),
                          ("LSM", "somatic interoceptive field"), ("LCM", "full-body electromagnetic field")):
        if field not in cl:
            out.append("LAYERS the notice no longer prints the %s field of its four-layer list" % field)
        if "(%s)" % letter not in cl:
            out.append("LAYERS the notice's layer list no longer attaches the model letter %s" % letter)
        if "the " + field not in decl:
            out.append("LAYERS the committed declaration quotation no longer carries %r" % ("the " + field))
    if "SEC Extended layer" not in decl:
        out.append("LAYERS the committed declaration quotation no longer carries the SEC Extended layer the record says the notice drops")
    if "SEC Extended" in cl:
        out.append("LAYERS the notice now names the SEC Extended layer, so the record's line about a dropped fifth element is wrong")
    if "a physical body occupies and generates" not in cl:
        out.append("LAYERS the notice no longer says the four layers are what a physical body occupies and generates")
    if "the body occupies and generates" not in decl:
        out.append("LAYERS the committed declaration quotation no longer reads the body occupies and generates")
    if "the physical system occupies and generates" not in eto_def:
        out.append("LAYERS the committed ETO quotation no longer reads the physical system occupies and generates")
    for name in ("Neural layer", "Somatic layer", "Electromagnetic layer", "Metabolic layer"):
        if name in layer:
            out.append("LAYERS the notice is recorded as absent from a list that now prints %r" % name)
        if name not in cl_readme:
            out.append("LAYERS README.md section 8 no longer names the %s of ETO section 4.3" % name)
    for tier in ("Tier 1 Basic Mode (LBM)", "Tier 2 Enhanced Mode (LMM)", "Tier 3 Spatial Mode (LSM)",
                 "Tier 4 Consciousness Mode (LCM)"):
        if tier not in cl_readme:
            out.append("LAYERS README.md section 8 no longer prints the tier document's row %r" % tier)
    if "laws-of-sentience-sapience-and-thermic-tier-system-specific.pdf" not in cl_notice:
        out.append("LAYERS NOTICE.md no longer names the tier document the notice's model letters come from")
    if "no current robotic or software system implements all four sovereign spatial layers as described" not in cl:
        out.append("LAYERS the notice's boundary statement no longer carries the bound sentence the record audits")
    if "No current robotic system implements all four layers as described" not in bound:
        out.append("LAYERS the committed ETO bound no longer carries the wording the record stores for it")
    if "or software" in bound or "sovereign" in bound:
        out.append("LAYERS the committed ETO bound now carries the notice's inserted wording, so the difference the record states is gone")
    for spelling in ("robotic or software", "No current robotic system implements all four layers as described"):
        if spelling not in cl_notice:
            out.append("LAYERS NOTICE.md no longer carries both spellings of the bound, missing %r" % spelling)
    if "README.md:20-21" not in cl_notice:
        out.append("LAYERS NOTICE.md no longer cites the estate file that keeps the two documents apart")
    return out


def cell_counts(root, texts, ctx):
    """Every typed figure the prose leans on, against the pinned arithmetic it is supposed to come from."""
    out = []
    joined = "\n".join(texts[n] for n in DOCS)
    for needle in ("100,123", "33,232", "74,242", "226-row", "226 published lines", "200 `COND`",
                   "184", "127", "57", "16 estate cells", "0 `stated`", "8,681", "173,298", "679,941",
                   "3698", "0 of 8"):
        if needle not in joined:
            out.append("COUNTS the prose never states %r" % needle)
    rows = ctx.get("audit_rows") or {}
    if len(rows) != 8:
        out.append("COUNTS the audit table read failed, so the eight-condition figure is ungraded")
    if texts["NOTICE.md"].count("verdict=none") != 8:
        out.append("COUNTS NOTICE.md section 4 does not print eight verdict=none rows")
    auf = re.search(r"(\d+) of the 64 PDFs", joined)
    if not auf or auf.group(1) != "3":
        out.append("COUNTS the reach of the printed Lambda-24 value is not stated as 3 of 64")
    if "64 PDFs" not in texts["README.md"]:
        out.append("COUNTS README.md section 7 no longer names the 64-PDF denominator")
    if texts["STATUS.md"].count("2026-12-29") < 3:
        out.append("COUNTS STATUS.md carries fewer than three 2026-12-29 read stamps")
    if C06["cells"] != C06["artefacts"] * len(CONDITIONS):
        out.append("COUNTS the pinned C-06 third-party cell count is not artefacts x conditions")
    if C06["none"] + C06["present"] + C06["stated"] != C06["cells"]:
        out.append("COUNTS the pinned C-06 third-party verdict split does not sum to its cell count")
    if C06_ALL["cells"] != C06_ALL["artefacts"] * len(CONDITIONS):
        out.append("COUNTS the pinned C-06 full grid is not artefacts x conditions")
    if C06_ALL["none"] + C06_ALL["present"] + C06_ALL["stated"] != C06_ALL["cells"]:
        out.append("COUNTS the pinned C-06 full verdict split does not sum to its cell count")
    if C06_ALL["cells"] != C06["cells"] + C06_ESTATE["cells"]:
        out.append("COUNTS the pinned C-06 grid does not add the third-party cells to the estate cells")
    if C06_ESTATE["present"] + C06_ESTATE["stated"] != C06_ESTATE["cells"]:
        out.append("COUNTS the pinned estate row split does not sum to the estate cell count")
    if C06_ALL["artefacts"] != C06["artefacts"] + C06_ESTATE["artefacts"]:
        out.append("COUNTS the pinned C-06 artefact count does not add the third-party artefacts to the estate rows")
    if C06_BLOCK_LINES != C06_ALL["artefacts"] + C06_ALL["cells"] + 1:
        out.append("COUNTS the pinned census block line count is not ART rows plus COND rows plus the SUMMARY row")
    zeros = sum(1 for k in VOCAB_KEYS if VOCAB[k][0] == 0)
    if zeros != len(VOCAB_KEYS) - 1:
        out.append("COUNTS the pinned vocabulary table reads %d zero columns, the record states one nonzero" % zeros)
    sec6 = table_rows(texts["README.md"], "## 6. The census read, run on this artefact",
                      r"cells graded|cells with any stem occurrence|verdicts|stems counted"
                      r"|packing and substrate strings counted|third-party artefacts in C-06"
                      r"|estate rows in C-06|Uspace's place")
    labels = {r[0]: r[1] for r in sec6 if len(r) == 2}
    want = {
        "cells graded": "%d" % len(CONDITIONS),
        "cells with any stem occurrence": "0",
        "verdicts": "`none` × %d" % len(CONDITIONS),
        "stems counted": "%d across the %d conditions, of which %d match as whole words"
                         % (sum(len(v) for v in STEMS.values()), len(CONDITIONS), len(WORD)),
        "packing and substrate strings counted":
            "%d, of which %d read 0 occurrences; the single nonzero is `dimension` at %d"
            % (len(VOCAB_KEYS), zeros, VOCAB["dimension"][0]),
        "third-party artefacts in C-06":
            "%d, over %d third-party cells dividing into %d `none`, %d `present`, %d `stated`"
            % (C06["artefacts"], C06["cells"], C06["none"], C06["present"], C06["stated"]),
        "estate rows in C-06": "%d, returning %d `stated` and %d `present`"
                               % (C06_ESTATE["artefacts"], C06_ESTATE["stated"], C06_ESTATE["present"]),
        "Uspace's place": "a %dth third-party artefact, joining the %d that state no condition"
                          % (C06["artefacts"] + 1, C06["artefacts"]),
    }
    for label, value in want.items():
        if label not in labels:
            out.append("COUNTS README.md section 6 carries no %r row" % label)
        elif labels[label] != value:
            out.append("COUNTS README.md section 6 prints %r for %s, this instrument derives %r"
                       % (labels[label], label, value))
    if len(labels) != len(want):
        out.append("COUNTS README.md section 6 carries %d graded rows, this instrument derives %d"
                   % (len(labels), len(want)))
    return out


MATRIX_HEAD = "## 5. The notice's section 3: the comparative matrix, row by row"
MATRIX_ROWS = ("System Nature", "Wave & Lattice Rung", "Qudit / State Space", "Fibonacci Anyons",
               "Verification Layer", "Open SI Audit")
# The six estate trees AUTOTQFT.md greps at their pinned commits, and the file counts the prose publishes.
TREE_COUNTS = {"170B": 12, "170S": 9, "Sync Gate": 0, "deterministic cryptographic": 0,
               "execution primitive": 0, "lattice-architecture-delineation": 0}
TREE_ROUTE = (("auf-papers", "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c"),
              ("physics-of-intelligence", "d37dce2d308c3df119fa7cf6f75f2d7107ad790c"),
              ("neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb"),
              ("thermics-repo", "4b1de42b0f25e265120229e603f317a8c26749d5"),
              ("opensi-repo", "aa7a1563f2d8d1ef77b25a49697bbaef4a5813d5"),
              ("qns-specification", "18092e5be12b76438c80e42cee19c284a7df25c2"))


def tree_file_count(estate, pattern):
    """Files matching a case-insensitive pattern across the six pinned trees, or None if a clone is absent."""
    total = 0
    for clone, commit in TREE_ROUTE:
        path = os.path.join(estate, clone)
        if not os.path.isdir(os.path.join(path, ".git")):
            return None
        rc, out, _ = run(["git", "-C", path, "grep", "-l", "-i", "-e", pattern, commit, "--"])
        if rc not in (0, 1):
            return None
        total += len([l for l in out.split("\n") if l.strip()])
    return total


def cell_matrix(root, texts, ctx):
    """The six rows of the notice's comparative matrix, against the layer and the estate spans behind them."""
    out = []
    doc = texts["AUTOTQFT.md"]
    block = collapse("\n".join(fields(ctx["atqft_layer"])[60:79]))
    rows = table_rows(doc, MATRIX_HEAD, r"System Nature|Wave & Lattice|Qudit / State|Fibonacci Anyons"
                                      r"|Verification Layer|Open SI Audit")
    if len(rows) != 6:
        out.append("MATRIX the record publishes %d matrix rows, the notice's table has 6" % len(rows))
        return out
    for cells, want in zip(rows, MATRIX_ROWS):
        if len(cells) != 4:
            out.append("MATRIX the %s row has %d cells, the table publishes 4" % (want, len(cells)))
            continue
        if cells[0] != want:
            out.append("MATRIX the row is labelled %r, the notice's matrix labels it %r" % (cells[0], want))
        quoted = re.findall(r"[\u201c\u0022]([^\u201d\u0022]+)[\u201d\u0022]", cells[1])
        cell = quoted[0] if quoted else cells[1]
        if not tokens_in_order(cell, block):
            out.append("MATRIX the estate cell for %s is no longer carried by autotqft.txt:61-79" % want)
    if not re.search(r"\u2265 0\.60 to \u2265 0\.95", rows[1][1]):
        out.append("MATRIX the Wave row no longer states the pair of floors the estate ladder prints")
    bands = estate_band_rows(texts)
    w4 = band_pair(bands.get("4", ""))
    w7 = band_pair(bands.get("7", ""))
    if w4 is None or w4[0] != 0.60:
        out.append("MATRIX the estate Wave 4 band no longer floors R at 0.60, so the notice's floor is ungraded")
    if w7 is None or w7[0] != 0.95:
        out.append("MATRIX the estate Wave 7 band no longer floors R at 0.95, so the notice's floor is ungraded")
    _src, b20 = quote_entry(texts, "thermics-base20-status")
    _src, pw = quote_entry(texts, "thermics-pathway-state")
    if "Base-20 qudit state space | H_20 = C^20 | declared" not in (b20 or ""):
        out.append("MATRIX the thermics STATUS.md span no longer prints the Base-20 row as declared")
    if "H_20 = C^20, \u0394I_loss = 0" not in (pw or ""):
        out.append("MATRIX the thermics PATHWAY.md span no longer prints the exact-isomorphism claim")
    if "Arithmetic at twenty levels rather than a base-20 document on a binary machine" not in rows[2][3]:
        out.append("MATRIX the Qudit row no longer carries the falsifier the estate file names")
    _src, tb = quote_entry(texts, "token-braid-phase")
    _src, td = quote_entry(texts, "token-tau-d")
    _src, te = quote_entry(texts, "token-tau-e")
    _src, tau = quote_entry(texts, "neuronance-tau-block")
    for frag, body_, ident in (("PI / 5.0", tb, "token-braid-phase"),
                               ("braid_n(7)", td, "token-tau-d"),
                               ("braid_n(11)", te, "token-tau-e"),
                               ("7 braid rounds", tau, "neuronance-tau-block"),
                               ("11 braid rounds", tau, "neuronance-tau-block")):
        if frag not in (body_ or ""):
            out.append("MATRIX the %s span no longer prints %r, which the Fibonacci row cites" % (ident, frag))
    if "`implemented`" not in rows[3][3]:
        out.append("MATRIX the Fibonacci row no longer labels the token construction implemented in the repository")
    _src, val = quote_entry(texts, "neuronance-validators")
    _src, mac = quote_entry(texts, "neuronance-blake3-mac")
    _src, v40 = quote_entry(texts, "neuronance-v40")
    for frag, body_, ident in (("both validators must agree", val, "neuronance-validators"),
                               ("BLAKE3 keyed MAC", mac, "neuronance-blake3-mac"),
                               ("gossip+BIDC", v40, "neuronance-v40")):
        if frag not in (body_ or ""):
            out.append("MATRIX the %s span no longer prints %r, which the Verification row cites" % (ident, frag))
    _src, sec = quote_entry(texts, "conditions-status-sec")
    nqn = sum((quote_entry(texts, "conditions-status-%s" % c.lower())[1] or "").count("declared, not graded")
              for c in ("C-1", "C-2", "C-3", "C-4"))
    nqn += (sec or "").count("declared, not graded")
    if nqn != 4:
        out.append("MATRIX the estate status lines read %d of eight `declared, not graded`, the record states four" % nqn)
    if "four of the eight status lines read `declared, not graded`" not in rows[5][3]:
        out.append("MATRIX the Audit row no longer states the four-of-eight status read")
    if "8 of 8 conditions specified" not in block:
        out.append("MATRIX the notice's matrix no longer prints 8 of 8 conditions specified")
    if "universal-brain-model" not in (quote_entry(texts, "thermics-170s")[1] or ""):
        out.append("MATRIX the thermics CONDITIONS.md:392 span no longer routes the token, which the System Nature row cites")
    for frag in ("`binary` at 0 occurrences", "`2^k` at 0 occurrences"):
        if frag not in doc:
            out.append("MATRIX section 5 no longer carries the artefact-column claim %r" % frag)
    paper2 = ctx.get("paper2_text")
    if paper2 is not None:
        for token in ("binary", "2^k"):
            if token in paper2.lower():
                out.append("MATRIX the second paper's text now carries %r, section 5 states 0 occurrences" % token)
    estate = ctx.get("estate_root")
    if estate:
        for pattern, want in sorted(TREE_COUNTS.items()):
            got = tree_file_count(estate, pattern)
            if got is None:
                out.append("MATRIX the %r tree count was not re-read: a pinned clone is missing under %s"
                           % (pattern, estate))
            elif got != want:
                out.append("MATRIX %r appears in %d files across the six pinned trees, the record publishes %d"
                           % (pattern, got, want))
    return out


ARITH_HEAD = "## 7. The Base-20 arithmetic block"


def cell_arith(root, texts, ctx):
    """The Base-20 divisibility table, recomputed with Python integers, and the block it grades."""
    out = []
    doc = texts["AUTOTQFT.md"]
    rows = table_rows(doc, ARITH_HEAD, r"[1-6]$")
    if len(rows) != 6:
        out.append("ARITH the record publishes %d arithmetic rows, the block is re-derived for N = 1 to 6" % len(rows))
        return out
    for i, cells in enumerate(rows, 1):
        if len(cells) != 5 or cells[0] != str(i):
            out.append("ARITH row %d reads %r, the table rows open with N = 1 to 6" % (i, cells[:2]))
            continue
        power = format(20 ** i, ",")
        five = format(5 ** i, ",")
        factor = "2^%d \u00b7 %s" % (2 * i, five)
        if cells[1] != power:
            out.append("ARITH the N = %d row prints 20^N = %s, the integer is %s" % (i, cells[1], power))
        if cells[2] != factor:
            out.append("ARITH the N = %d row factorises as %r, 20^%d is %r" % (i, cells[2], i, factor))
        if cells[3] != five:
            out.append("ARITH the N = %d row prints 5^N = %s, the integer is %s" % (i, cells[3], five))
        if cells[4] != "no" or (2 ** 60) % (5 ** i) == 0:
            out.append("ARITH the N = %d row reads %r for divides 2^k, 5^%d never divides a power of 2"
                       % (i, cells[4], i))
    block = "\n".join(fields(ctx["atqft_layer"])[82:88])
    for frag in ("Because 20 = 2^2 \u00b7 5", "5^N never divides"):
        if frag not in collapse(block):
            out.append("ARITH the notice's block at autotqft.txt:83-88 no longer prints %r" % frag)
    if "20 = 2^2 \u00b7 5" not in doc:
        out.append("ARITH section 7 no longer states the factorisation the table recomputes")
    if round(math.log2(20), 4) != 4.3219 or "log2 20 = 4.3219" not in doc:
        out.append("ARITH the companion bit figure no longer reproduces at 4.3219 bits per 20-level state")
    if "a 3-bit glyph holding 8 states" not in doc or 2 ** 3 != 8:
        out.append("ARITH section 7 no longer carries the 3-bit comparison the read is set against")
    for frag in ("244,660", "f8f2b33c6f4aece7", "Skia/PDF m143", "2026-12-01T17:18:28Z"):
        if frag not in doc:
            out.append("ARITH section 7 no longer prints %r beside the cited document's read" % frag)
    estate = ctx.get("estate_root")
    if estate:
        got = tree_file_count(estate, "lattice-architecture-delineation.pdf")
        if got is None:
            out.append("ARITH the cited-document grep was not re-read: a pinned clone is missing under %s" % estate)
        elif got != TREE_COUNTS["lattice-architecture-delineation"]:
            out.append("ARITH lattice-architecture-delineation.pdf appears in %d files across the six trees, "
                       "section 7 publishes 0" % got)
    return out


FIGURE_HEAD = "## 6. Figure 1, the six bars, and the census panel"
FIGURE_ROWS = {"S1": ("1", 0.20), "A2": ("2", 0.40), "D4": ("3", 0.60), "E8": ("4", 0.80),
               "Λ24": ("6", 0.95), "P48": ("7", 1.00)}
FIGURE_RUNGS = {"S1": "S1", "A2": "A2", "D4": "D4", "E8": "E8", "Λ24": "Lambda24", "P48": "P48"}


def cell_figure(root, texts, ctx):
    """Figure 1's raster and bar table, against the estate bands, the instrument thresholds, and the census panel."""
    out = []
    doc = texts["AUTOTQFT.md"]
    rc, listing, _ = run(["pdfimages", "-list", os.path.join(root, ATQFT_PDF)])
    if rc:
        out.append("FIGURE pdfimages refused the autoTQFT PDF, so the embedded raster was not graded")
    elif not re.search(r"^ *\d+ +\d+ +\S+ +3115 +1057 ", listing, re.M):
        out.append("FIGURE the PDF carries no 3115 x 1057 raster, the record reads Figure 1 at those pixels")
    rows = table_rows(doc, FIGURE_HEAD, r"S1|A2|D4|E8|\u039b24|P48")
    if len(rows) != 6:
        out.append("FIGURE the record publishes %d bar rows, the figure prints six rungs" % len(rows))
        return out
    bands = estate_band_rows(texts)
    _src, rungs = quote_entry(texts, "neuronance-rungs")
    thresholds = dict(re.findall(r"LatticeRung::(\w+), ([\d.]+)", rungs or ""))
    endpoints = set()
    for text_ in bands.values():
        pair = band_pair(text_)
        if pair:
            endpoints.update(v for v in pair if v is not None)
    bars = {}
    for cells in rows:
        if len(cells) != 4:
            out.append("FIGURE the %s row has %d cells, the table publishes 4" % (cells[0], len(cells)))
            continue
        rung = cells[0].split(" ")[0]
        if rung not in FIGURE_ROWS:
            out.append("FIGURE the table carries an unknown rung label %r" % cells[0])
            continue
        wave, bar = FIGURE_ROWS[rung]
        try:
            got_bar = float(cells[1])
        except ValueError:
            out.append("FIGURE the %s bar reads %r, not a decimal" % (rung, cells[1]))
            continue
        bars[rung] = got_bar
        if got_bar != bar:
            out.append("FIGURE the %s bar is published as %s, the record reads %s" % (rung, cells[1], bar))
        quoted = re.findall(r"`([^`]+)`", cells[2])
        need = [bands.get(wave)] if rung != "Λ24" else [bands.get("5"), bands.get("6")]
        for n in need:
            if n and n not in quoted:
                out.append("FIGURE the %s row no longer prints the estate band %r for Wave %s" % (rung, n, wave))
        thr = thresholds.get(FIGURE_RUNGS[rung])
        if thr is None or cells[3] != thr:
            out.append("FIGURE the %s row prints threshold %r, cascade.rs:93-98 reads %r"
                       % (rung, cells[3], thr))
        if rung == "S1":
            if bar in endpoints or (thr is not None and got_bar == float(thr)):
                out.append("FIGURE the S1 bar now matches an estate number, section 6 states it matches none")
        elif rung == "P48":
            pair7 = band_pair(bands.get("7", ""))
            if got_bar != 1.00 or (pair7 and pair7[1] is not None):
                out.append("FIGURE the P48 bar no longer reads 1.00 against the band the estate leaves open")
        else:
            pair = band_pair(bands.get(wave, ""))
            if pair is None or pair[1] is None or got_bar != pair[1]:
                out.append("FIGURE the %s bar %s stops equaling the Wave %s band ceiling"
                           % (rung, cells[1], wave))
    if len(bars) == 6 and set(bars.values()) == {float(v) for v in thresholds.values()}:
        out.append("FIGURE the bar set now equals the cascade.rs threshold set, section 6 states it equals neither")
    layer = ctx["atqft_layer"]
    for frag in ("Lattice Cascade Kuramoto bounds", "184 graded cells in C-06-si-condition-census.md",
                 "Wave 2/3 agent loop below R < 0.40"):
        if frag not in "\n".join(fields(layer)[52:54]):
            out.append("FIGURE the caption at autotqft.txt:53-54 no longer prints %r" % frag)
    for frag in ("Reflection Ceiling (R < 0.40)", "Wave 4 Sync Gate (R ≥ 0.60)"):
        if frag not in collapse(doc):
            out.append("FIGURE section 6 no longer names the legend string %r" % frag)
    for token in ("0.20", "Sync Gate", "127", "57"):
        if token in layer:
            out.append("FIGURE the text layer now carries %r, section 6 states it occurs 0 times" % token)
    panel = (C06["stated"], C06["present"], C06["none"], C06["cells"])
    for value in panel:
        if format(value) not in doc.split(FIGURE_HEAD, 1)[1].split("## 7.", 1)[0]:
            out.append("FIGURE section 6 no longer prints the census panel value %d beside the read" % value)
    if "0, 57 and 127 over \"Graded Cells (184 Total)\"" not in collapse(doc):
        out.append("FIGURE section 6 no longer states the panel as 0, 57 and 127 over 184 graded cells")
    if C06["stated"] + C06["present"] + C06["none"] != C06["cells"]:
        out.append("FIGURE the census panel numbers no longer divide into the graded-cell total")
    return out


def cell_locators(root, texts, ctx):
    """Every committed-layer locator in the prose, against its text layer and the expectation table."""
    out = []
    layers = {"uspace-v2.txt": fields(ctx["text_layer"]), "autotqft.txt": fields(ctx["atqft_layer"])}
    pat = re.compile(r"(uspace-v2|autotqft)\.txt:(\d+)(?:-(\d+))?")
    for name in DOCS:
        for m in pat.finditer(texts[name]):
            base = "%s.txt" % m.group(1)
            a = int(m.group(2))
            b = int(m.group(3)) if m.group(3) else a
            key = "%s:%d-%d" % (base, a, b) if m.group(3) else "%s:%d" % (base, a)
            layer = layers[base]
            if key not in LOCATORS:
                out.append("LOCATORS %s in %s is not a locator this instrument expects" % (key, name))
                continue
            if not (1 <= a <= b <= len(layer)):
                out.append("LOCATORS %s is outside the %d-field text layer" % (key, len(layer)))
                continue
            span = "\n".join(layer[a - 1:b])
            if not span.strip():
                out.append("LOCATORS %s points at an empty span" % key)
            if LOCATORS[key] not in span:
                out.append("LOCATORS %s does not carry the token %r it is expected to" % (key, LOCATORS[key]))
    for key, token in LOCATORS.items():
        m = pat.match(key)
        layer = layers["%s.txt" % m.group(1)]
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        if token not in "\n".join(layer[a - 1:b]):
            out.append("LOCATORS the expectation %s -> %r no longer holds in the text layer" % (key, token))
    stale = re.compile(r"\buspace\.txt:\d")
    for name in DOCS:
        m = stale.search(texts[name])
        if m:
            out.append("LOCATORS %s cites %r, a text layer this record does not commit" % (name, m.group(0)))
    for name in DOCS + ("LICENSE", "CITATION.bib"):
        for path in SUPERSEDED_PATHS:
            if path in texts[name]:
                out.append("LOCATORS %s cites %r, a path this record does not commit" % (name, path))
    markers = (("uspace-v2.txt", [i for i, f in enumerate(layers["uspace-v2.txt"], 1) if "\x0c" in f]),
               ("autotqft.txt", [i for i, f in enumerate(layers["autotqft.txt"], 1) if "\x0c" in f]))
    if markers[1][1] != list(ATQFT_MARKERS):
        out.append("LOCATORS the autoTQFT layer carries its page markers at %s, the record pins %s"
                   % (markers[1][1], list(ATQFT_MARKERS)))
    sentences = re.findall(r"the marker sits at the end of\s+fields ([0-9, ]+?)\u2014",
                           texts["REFERENCES.md"], re.S)
    if len(sentences) < 2:
        out.append("LOCATORS REFERENCES.md states the marker fields for %d layer(s), the record commits two"
                   % len(sentences))
    for (base, ff), printed in zip(markers, sentences):
        got = [int(x) for x in re.findall(r"\d+", printed)]
        if got != ff:
            out.append("LOCATORS REFERENCES.md puts the %s page markers at %s, the committed text layer carries them at %s"
                       % (base, got, ff))
    return out


def quote_paras(text):
    paras, cur = [], []
    for line in text.split("\n"):
        if line.startswith("> "):
            cur.append(line[2:])
        elif line.startswith(">") and cur:
            cur.append(line[1:])
        elif cur:
            paras.append(" ".join(cur).strip())
            cur = []
    if cur:
        paras.append(" ".join(cur).strip())
    return paras


def cell_quotes(root, texts, ctx):
    out = []
    sources = [norm(ctx["text_layer"]), norm(ctx["atqft_layer"])]
    qtext = texts["docs/estate-quotes.txt"]
    for chunk in qtext.split("### id=")[1:]:
        body = chunk.split("\n\n", 1)
        if len(body) == 2:
            sources.append(norm(body[1]))
    total = 0
    for name in DOCS:
        for para in quote_paras(texts[name]):
            q = norm(para)
            if len(q) < 25:
                out.append("QUOTES %s carries a block quote too short to resolve: %r" % (name, q[:60]))
                continue
            total += 1
            if not any(q in s for s in sources):
                out.append("QUOTES the block quote in %s does not resolve: %s..." % (name, q[:70]))
    ctx["quotes"] = total
    ids = re.findall(r"^### id=([a-z0-9-]+)", qtext, re.M)
    if len(ids) != len(QUOTE_SOURCES):
        out.append("QUOTES docs/estate-quotes.txt carries %d entries, the instrument pins %d"
                   % (len(ids), len(QUOTE_SOURCES)))
    for ident in ids:
        if "source=" not in qtext.split("### id=" + ident, 1)[1].split("### id=", 1)[0]:
            out.append("QUOTES the entry %s carries no source line" % ident)
    if total < 4:
        out.append("QUOTES only %d block quotes resolve in the prose; the record quotes the census, ETO and the declaration"
                   % total)
    layer = norm(ctx["text_layer"])
    bodies = {}
    for chunk in qtext.split("### id=")[1:]:
        head = chunk.split("\n", 1)[0]
        rest = chunk.split("\n", 1)[1] if "\n" in chunk else ""
        parts = rest.split("\n\n", 1)
        bodies[head] = norm(parts[1]) if len(parts) == 2 else ""
    for row in table_rows(texts["REFERENCES.md"], "## 3. Quotations, with their sources", r"`"):
        if len(row) < 3:
            continue
        quoted = row[1].replace("\\", "").replace("`", "")
        spans = re.findall(r'"([^"]+)"', quoted) or [quoted]
        frags = [norm(f) for span in spans for f in span.split("\u2026") if len(norm(f)) >= 3]
        src = row[2]
        loc = re.search(r"(uspace-v2|autotqft)\.txt:(\d+)(?:-(\d+))?", src)
        idm = re.search(r"\bid `([a-z0-9-]+)`", src)
        if loc:
            base = ctx["text_layer"] if loc.group(1) == "uspace-v2" else ctx["atqft_layer"]
            a = int(loc.group(2))
            b = int(loc.group(3)) if loc.group(3) else a
            corpus = norm("\n".join(fields(base)[a - 1:b]))
        elif idm:
            ident = idm.group(1)
            if ident not in bodies:
                out.append("QUOTES REFERENCES.md section 3 cites the id %r, which docs/estate-quotes.txt does not carry" % ident)
                continue
            corpus = bodies[ident].replace("`", "")
        elif "uspace" in src:
            corpus = layer
        elif "autotqft" in src:
            corpus = norm(ctx["atqft_layer"])
        else:
            out.append("QUOTES the REFERENCES.md section 3 row cites %r, which names neither a stored id nor a committed layer"
                       % src[:60])
            continue
        for frag in frags:
            if frag not in corpus:
                out.append("QUOTES the REFERENCES.md section 3 string %r does not appear in the source %s cites"
                           % (frag[:60], src))
    return out


HEAD3 = "## 3. The estate documents the notice cites"
SECTION3_ONLY = frozenset((("physics-of-intelligence", "delineations/README.md"),))


def section3_rows(texts):
    """VERIFICATION.md section 3 as ordered rows, with the table's two "same" inherits resolved."""
    body = texts["VERIFICATION.md"].split(HEAD3, 1)
    if len(body) < 2:
        return []
    body = body[1].split("## 4.", 1)[0]
    rows = []
    for line in body.split("\n"):
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            continue
        route, date = cells[1], cells[2]
        if route.lower().startswith("same") and rows:
            route = rows[-1]["route"]
        if date.lower() == "same" and rows:
            date = rows[-1]["date"]
        rows.append({"doc": cells[0].strip("`"), "route": route, "date": date,
                     "bytes": cells[3], "sha": cells[4]})
    return rows


SEC3_HEAD = "### 3.1 Counts derived from the table above"


def sec3_counts(texts):
    """The eight figures of VERIFICATION.md section 3.1, recomputed from section 3."""
    rows = section3_rows(texts)
    commits = set()
    repos = set()
    sized = []
    full = pref = 0
    for r in rows:
        commits |= set(re.findall(r"`([0-9a-f]{40})`", r["route"]))
        repos |= set(re.findall(r"`aevov/([a-z0-9\-]+)`", r["route"]))
        if re.fullmatch(r"[\d,]+", r["bytes"]):
            sized.append(int(r["bytes"].replace(",", "")))
        h = re.findall(r"`([0-9a-f]{16,64})`", r["sha"])
        if h and len(h[0]) == 64:
            full += 1
        elif h:
            pref += 1
    return {
        "documents in the table": str(len(rows)),
        "distinct commits named": str(len(commits)),
        "distinct repositories named": str(len(repos)),
        "byte counts printed": str(len(sized)),
        "sum of those bytes": format(sum(sized), ","),
        "digests printed in full": str(full),
        "digests printed as prefixes": str(pref),
        "author instants compared under `--pins`": str(len(rows)),
    }


def sec3_read(texts):
    """Grade VERIFICATION.md section 3.1 against section 3."""
    out = []
    body = texts["VERIFICATION.md"].split(SEC3_HEAD, 1)
    if len(body) < 2:
        return ["PINS VERIFICATION.md carries no section 3.1 count table"]
    body = [body[0], body[1].split("\n## ", 1)[0]]
    printed = {}
    for line in body[1].split("\n"):
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 3 or cells[0] in ("", "count") or set(cells[0]) <= {"-", " "}:
            continue
        printed[cells[0]] = cells[1]
    derived = sec3_counts(texts)
    for label, value in derived.items():
        if label not in printed:
            out.append("PINS section 3.1 no longer carries a row for %r" % label)
        elif printed[label] != value:
            out.append("PINS section 3.1 prints %r for %s, section 3 gives %r" % (printed[label], label, value))
    for label in printed:
        if label not in derived:
            out.append("PINS section 3.1 carries a row %r that this instrument does not derive" % label)
    return out


def pin_table_read(texts):
    """VERIFICATION.md section 1 and section 3, against the constants this instrument pins."""
    out = []
    verif = texts["VERIFICATION.md"]
    rows = section3_rows(texts)
    want = len(PINS) - len(SECTION3_ONLY)
    if len(rows) != want:
        out.append("PINS VERIFICATION.md section 3 carries %d rows, the instrument pins %d documents there"
                   % (len(rows), want))
    for repo, commit, path, size, digest in PINS:
        if (repo, path) in SECTION3_ONLY:
            continue
        base = os.path.basename(path)
        row = next((r for r in rows if base in r["doc"] and commit[:12] in r["route"]), None)
        if row is None:
            out.append("PINS VERIFICATION.md section 3 carries no row naming commit %s for %s"
                       % (commit[:12], path))
            continue
        joined = " ".join(row.values())
        if size is not None and format(size, ",") not in joined:
            out.append("PINS the %s row prints no %s byte count" % (base, format(size, ",")))
        if digest and digest[:16] not in joined:
            out.append("PINS the %s row does not carry the digest %s" % (base, digest[:16]))
        if size is None and digest is None and base not in joined:
            out.append("PINS the %s row names neither a byte count nor a digest" % base)
    sec1 = verif.split("## 1. The subject artefact, read at arXiv", 1)[-1].split("## 2.", 1)[0]
    for needle in (format(ARXIV["abs_bytes"], ","), format(ARXIV["api_bytes"], ","),
                   format(ARXIV["pdf_bytes"], ","), format(ARXIV["text_bytes"], ","),
                   format(ARXIV["text_fields"], ","), ARXIV["published"],
                   ARXIV["abs_sha"], ARXIV["pdf_sha"], ARXIV["text_sha"][:16],
                   "%d pages" % ARXIV["pdf_pages"]):
        if needle not in sec1:
            out.append("PINS VERIFICATION.md section 1 no longer prints the arXiv read %r" % needle)
    out += sec3_read(texts)
    return out


def cell_pins(root, texts, ctx):
    out = pin_table_read(texts)
    skips = []
    if not ctx.get("estate_root") and not ctx.get("net") and not ctx.get("census"):
        skips.append("PINS: the estate, arXiv and paper reads are not run. `--pins ESTATE_ROOT` re-reads the "
                     "%d commits in VERIFICATION.md section 3, `--net` re-reads the arXiv surfaces, "
                     "`--census` re-derives NOTICE.md section 4 from the paper's bytes." % len(PINS))
        return out, skips
    estate = ctx.get("estate_root")
    if estate:
        for repo, commit, path, size, digest in PINS:
            clone = os.path.join(estate, repo)
            if not os.path.isdir(os.path.join(clone, ".git")):
                skips.append("PINS: no clone of %s under %s, so %s at %s was not re-read"
                             % (repo, estate, path, commit[:12]))
                continue
            rc, blob, err = run_bytes(["git", "-C", clone, "cat-file", "blob", "%s:%s" % (commit, path)])
            if rc:
                out.append("PINS %s has no %s at %s (%s)" % (repo, path, commit[:12], err.strip()[:80]))
                continue
            if path.endswith(".md"):
                ctx.setdefault("blobs", {})[(repo, path)] = blob.decode("utf-8", "replace")
            if size is not None and len(blob) != size:
                out.append("PINS %s:%s at %s is %d bytes, the record states %d" % (repo, path, commit[:12], len(blob), size))
            if digest:
                full = hashlib.sha256(blob).hexdigest()
                if not full.startswith(digest):
                    out.append("PINS %s:%s at %s hashes %s, the record states %s" % (repo, path, commit[:12], full[:16], digest[:16]))
        instants = []
        for repo, commit, path, _size, _digest in PINS:
            clone = os.path.join(estate, repo)
            if not os.path.isdir(os.path.join(clone, ".git")):
                continue
            rc, stamp, err = run(["git", "-C", clone, "show", "-s", "--format=%aI", commit])
            if rc or not stamp.strip():
                out.append("PINS %s carries no commit %s to date (%s)"
                           % (repo, commit[:12], err.strip()[:60]))
                continue
            instants.append((os.path.basename(path), commit[:12], datetime.fromisoformat(stamp.strip())))
            base = os.path.basename(path)
            row = next((r for r in section3_rows(texts)
                        if base in r["doc"] and commit[:12] in r["route"]), None)
            if row is None:
                continue
            printed = re.findall(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})", row["date"])
            if not printed:
                out.append("PINS the %s row prints no commit timestamp" % base)
                continue
            got = datetime.fromisoformat(printed[0].replace("Z", "+00:00"))
            if got != instants[-1][2]:
                out.append("PINS %s at %s is authored %s, VERIFICATION.md section 3 prints %s"
                           % (base, commit[:12], instants[-1][2].isoformat(), got.isoformat()))
        ctx["pin_instants"] = instants
        rc, raw_md, _ = run_bytes(["git", "-C", os.path.join(estate, "thermics-repo"), "cat-file", "blob",
                                   PINS[3][1] + ":CONDITIONS.md"])
        if rc == 0:
            md = raw_md.decode("utf-8", "replace")
            ctx["conditions_counts"] = vocab_counts(md)
            statuses = dict()
            for m in re.finditer(r"### (C-\d)[^\n]*\n(?:.*\n)*?Status\. ([a-z]+)", md):
                statuses[m.group(1)] = m.group(2)
            for cond in ("SEC-1", "SEC-2", "SEC-3", "SEC-4"):
                row = [l for l in md.split("\n") if l.startswith("| %s " % cond)]
                if row and "declared, not graded" in row[0]:
                    statuses[cond] = "declared, not graded"
            for cond in CONDITIONS:
                if cond not in statuses:
                    out.append("PINS CONDITIONS.md no longer prints a status for %s" % cond)
                elif not statuses[cond].startswith(ESTATE_STATUS[cond].split(",")[0]):
                    out.append("PINS %s: the estate file prints %r, the record states %r"
                               % (cond, statuses[cond], ESTATE_STATUS[cond]))
        else:
            skips.append("PINS: CONDITIONS.md could not be read for its status column")
        rc, raw_nr, _ = run_bytes(["git", "-C", os.path.join(estate, "neuronance"), "cat-file", "blob",
                                   PINS[6][1] + ":README.md"])
        if rc == 0:
            ctx["neuronance_counts"] = vocab_counts(raw_nr.decode("utf-8", "replace"))
        else:
            skips.append("PINS: the neuronance README could not be read for its vocabulary counts")
        for ident, repo_, commit, path, span in QUOTE_SOURCES:
            key = repo_
            clone = os.path.join(estate, key)
            if not os.path.isdir(os.path.join(clone, ".git")):
                skips.append("PINS: %s is not cloned under %s, so the quotation %s was not re-derived" % (key, estate, ident))
                continue
            if path.endswith(".pdf"):
                rc, blob, _ = run_bytes(["git", "-C", clone, "cat-file", "blob", "%s:%s" % (commit, path)])
                if rc:
                    out.append("PINS quotation %s: no %s at %s" % (ident, path, commit[:7]))
                    continue
                tmp = tempfile.mkdtemp(prefix="check-delineations-quote-")
                try:
                    src = os.path.join(tmp, "s.pdf")
                    open(src, "wb").write(blob)
                    rc2, out2, _ = run(["pdftotext", "-layout", src, "-"])
                    body = out2
                finally:
                    shutil.rmtree(tmp, ignore_errors=True)
            else:
                rc, raw_body, _ = run_bytes(["git", "-C", clone, "cat-file", "blob", "%s:%s" % (commit, path)])
                body = raw_body.decode("utf-8", "replace")
            a, b = span
            want = norm("\n".join(body.split("\n")[a - 1:b]))
            got = norm(texts["docs/estate-quotes.txt"].split("### id=" + ident, 1)[1].split("\n\n", 1)[1])
            if want and want not in got and got not in want:
                out.append("PINS the stored quotation %s is not the span %s:%d-%d at %s" % (ident, path, a, b, commit[:7]))
        joined_docs = "\n".join(texts[n] for n in DOCS)
        for repo, commit, path, size, blob_oid, printed in ANYON_BLOBS:
            clone = os.path.join(estate, repo)
            if not os.path.isdir(os.path.join(clone, ".git")):
                skips.append("PINS: %s is not cloned under %s, so the anyon route blob was not re-read" % (repo, estate))
                continue
            rc, blob, err = run_bytes(["git", "-C", clone, "cat-file", "blob", "%s:%s" % (commit, path)])
            if rc:
                out.append("PINS the anyon route %s has no %s at %s (%s)" % (repo, path, commit[:12], err.strip()[:80]))
                continue
            if len(blob) != size:
                out.append("PINS %s:%s at %s is %d bytes, VERIFICATION.md section 10 prints %s"
                           % (repo, path, commit[:12], len(blob), printed))
            if blob_oid:
                rc2, got_oid, _ = run(["git", "-C", clone, "rev-parse", "%s:%s" % (commit, path)])
                if got_oid.strip() != blob_oid:
                    out.append("PINS %s:%s at %s is blob %s, the record states %s"
                               % (repo, path, commit[:12], got_oid.strip(), blob_oid))
            if path.endswith(".pdf") and PRIOR_ART_CDATE not in blob:
                out.append("PINS the prior-art PDF no longer carries the CreationDate %r" % PRIOR_ART_CDATE.decode())
        neuro = os.path.join(estate, "neuronance")
        if os.path.isdir(os.path.join(neuro, ".git")):
            rc, oids, _ = run_bytes(["git", "-C", neuro, "rev-parse",
                                     "%s:%s" % (TOKEN_COMMITS[0], TOKEN_PATH),
                                     "%s:%s" % (TOKEN_COMMITS[1], TOKEN_PATH)])
            parts = oids.decode("ascii", "replace").split()
            if rc or len(parts) != 2 or parts[0] != parts[1]:
                out.append("PINS %s is not one blob at the two neuronance commits, the record states one file"
                           " read byte-for-byte identical at two commits" % TOKEN_PATH)
        for repo, commit, want in ANYON_INSTANTS:
            clone = os.path.join(estate, repo)
            if not os.path.isdir(os.path.join(clone, ".git")):
                continue
            rc, stamp, err = run(["git", "-C", clone, "show", "-s", "--format=%aI", commit])
            if rc or not stamp.strip():
                out.append("PINS %s carries no commit %s to date (%s)" % (repo, commit[:12], err.strip()[:60]))
                continue
            got = datetime.fromisoformat(stamp.strip())
            want_dt = datetime.fromisoformat(want.replace("Z", "+00:00"))
            if got != want_dt:
                out.append("PINS %s at %s is authored %s, VERIFICATION.md section 10 prints %s"
                           % (repo, commit[:12], got.isoformat(), want))
            if want not in joined_docs:
                out.append("PINS the author instant %s for %s is printed in no document of this record"
                           % (want, commit[:12]))
        auf = os.path.join(estate, "auf-repo")
        if os.path.isdir(os.path.join(auf, ".git")):
            rc, roots, _ = run_bytes(["git", "-C", auf, "rev-list", "--max-parents=0", "HEAD"])
            ids = roots.decode().split()
            if not ids:
                out.append("PINS auf-repo exposes no root commit, so the initial-commit date was not re-read")
            else:
                root = ids[-1]
                rc, stamp, _ = run(["git", "-C", auf, "show", "-s", "--format=%aI", root])
                got = datetime.fromisoformat(stamp.strip())
                want_dt = datetime.fromisoformat(AUF_INITIAL.replace("Z", "+00:00"))
                if got != want_dt:
                    out.append("PINS auf-repo's initial commit is authored %s, the record prints %s"
                               % (got.isoformat(), AUF_INITIAL))
                for fname in AFT_EARLY_FILES:
                    rc, blob, _ = run_bytes(["git", "-C", auf, "cat-file", "blob", "%s:%s" % (root, fname)])
                    if rc or AFT_EARLY_LABEL not in blob.decode("utf-8", "replace"):
                        out.append("PINS the auf-repo initial commit's %s no longer carries %r"
                                   % (fname, AFT_EARLY_LABEL))
    if ctx.get("net"):
        try:
            import urllib.request
        except ImportError:
            return ["PINS: urllib is unavailable, so no external surface was re-read"], skips
        for url, needle, label in (
                ("https://arxiv.org/abs/2612.41456", "Submitted on 24 Dec 2026", "abs page"),
                ("https://export.arxiv.org/api/query?id_list=2612.41456", ARXIV["published"], "Atom API"),
                ("https://arxiv.org/abs/2612.49146", "Submitted on 30 Dec 2026", "second abs page"),
                ("https://export.arxiv.org/api/query?id_list=2612.49146", ARXIV2["published"], "second Atom API")):
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(req, timeout=45) as fh:
                    body = fh.read()
            except Exception as exc:
                skips.append("PINS: the %s could not be read (%s)" % (label, str(exc)[:80]))
                continue
            text = body.decode("utf-8", "replace")
            if needle not in text:
                out.append("PINS the %s no longer prints %r" % (label, needle))
            if label in ("abs page", "second abs page"):
                want_authors = ARXIV["authors"] if label == "abs page" else ARXIV2["authors"]
                n_authors = len(re.findall(r'name="citation_author"', text))
                if want_authors != n_authors:
                    out.append("PINS the %s carries %d authors, the record states %d"
                               % (label, n_authors, want_authors))
        try:
            req = urllib.request.Request("https://crt.sh/?q=aevov.com&output=json",
                                         headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as fh:
                certs = json.loads(fh.read().decode("utf-8", "replace"))
            got_first = min(x["not_before"][:10] for x in certs)
            if got_first != AEVOV_READ["cert_first"]:
                out.append("PINS crt.sh now prints the earliest aevov.com not_before %s, the record states %s"
                           % (got_first, AEVOV_READ["cert_first"]))
            elif len(certs) != AEVOV_READ["cert_entries"]:
                skips.append("PINS: crt.sh prints %d entries where the record states %d; the log grows with every "
                             "reissue and the earliest not_before still matches" % (len(certs), AEVOV_READ["cert_entries"]))
        except Exception as exc:
            skips.append("PINS: crt.sh could not be read (%s), so the certificate history was not re-derived"
                         % str(exc)[:80])
        try:
            req = urllib.request.Request("https://aevov.com/", headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as fh:
                served = fh.read()
        except Exception as exc:
            skips.append("PINS: https://aevov.com/ could not be read (%s), so the web-surface counts were not "
                         "re-derived" % str(exc)[:80])
            served = None
        if served is not None:
            got_sha = hashlib.sha256(served).hexdigest()
            if got_sha != AEVOV_READ["full_sha"]:
                skips.append("PINS: the served document hashes %s, the record states %s; the site is live and the "
                             "read is dated %s, a snapshot and not a fixed artefact"
                             % (got_sha[:16], AEVOV_READ["sha"], AEVOV_READ["stamp"]))
            else:
                if len(served) != AEVOV_READ["bytes"]:
                    out.append("PINS the served document is %d bytes, the record states %d"
                               % (len(served), AEVOV_READ["bytes"]))
                low = served.decode("utf-8", "replace").lower()
                for needle, cnt in (("anyon", AEVOV_READ["anyon"]), ("anyonic", AEVOV_READ["anyonic"])):
                    if low.count(needle) != cnt:
                        out.append("PINS the served document counts %r %d times, the record states %d"
                                   % (needle, low.count(needle), cnt))
    if ctx.get("census"):
        import urllib.request
        tmp = tempfile.mkdtemp(prefix="check-delineations-census-")
        try:
            src = os.path.join(tmp, "v1.pdf")
            try:
                req = urllib.request.Request("https://arxiv.org/pdf/2612.41456v1", headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=120) as fh, open(src, "wb") as sink:
                    shutil.copyfileobj(fh, sink)
                txt = os.path.join(tmp, "v1.txt")
                rc, _, _ = run(["pdftotext", src, txt])
                if rc:
                    out.append("PINS pdftotext refused the fetched paper")
                else:
                    raw = open(txt, encoding="utf-8", errors="replace").read()
                    if len(raw.encode("utf-8")) != ARXIV["text_bytes"]:
                        out.append("PINS the paper's text is %d bytes, NOTICE.md section 4 prints %d"
                                   % (len(raw.encode("utf-8")), ARXIV["text_bytes"]))
                    ctx["paper_counts"] = vocab_counts(raw)
                    counts = count_stems(raw)
                    for cond in CONDITIONS:
                        if any(counts[cond].values()):
                            out.append("PINS %s: the paper now carries the condition vocabulary: %s"
                                       % (cond, counts[cond]))
                    if "phase" in raw.lower():
                        out.append("PINS the word phase now occurs in the paper, the record states 0 occurrences")
            except Exception as exc:
                skips.append("PINS: the first paper's bytes could not be fetched (%s), so NOTICE.md section 4 "
                             "was not re-derived" % str(exc)[:90])
            src2 = os.path.join(tmp, "v2.pdf")
            try:
                req = urllib.request.Request("https://arxiv.org/pdf/2612.49146v1", headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=120) as fh, open(src2, "wb") as sink:
                    shutil.copyfileobj(fh, sink)
                txt2 = os.path.join(tmp, "v2.txt")
                rc, _, _ = run(["pdftotext", src2, txt2])
                if rc:
                    out.append("PINS pdftotext refused the fetched second paper")
                else:
                    raw2 = open(txt2, encoding="utf-8", errors="replace").read()
                    enc2 = raw2.encode("utf-8")
                    if len(enc2) != ARXIV2["text_bytes"]:
                        out.append("PINS the second paper's text is %d bytes, AUTOTQFT.md section 3 prints %d"
                                   % (len(enc2), ARXIV2["text_bytes"]))
                    if len(raw2.split("\n")) != ARXIV2["text_fields"]:
                        out.append("PINS the second paper's text has %d newline-delimited fields, the record "
                                   "states %d" % (len(raw2.split("\n")), ARXIV2["text_fields"]))
                    if not hashlib.sha256(enc2).hexdigest().startswith(ARXIV2["text_sha"][:16]):
                        out.append("PINS the second paper's text hashes %s, the record states %s"
                                   % (hashlib.sha256(enc2).hexdigest()[:16], ARXIV2["text_sha"][:16]))
                    ctx["paper2_text"] = raw2
                    ctx["paper2_counts"] = vocab_counts(raw2)
                    counts2 = count_stems(raw2)
                    present2 = [c for c in CONDITIONS if any(counts2[c].values())]
                    if (len(present2), len(CONDITIONS) - len(present2)) != (5, 3):
                        out.append("PINS the second paper's bytes return %d present and %d none conditions, "
                                   "the derived block publishes 5 and 3"
                                   % (len(present2), len(CONDITIONS) - len(present2)))
                    total2 = sum(sum(v.values()) for v in counts2.values())
                    if total2 != 698:
                        out.append("PINS the second paper's bytes count %d stem occurrences over the 36 stems, "
                                   "AUTOTQFT.md section 3 prints 698" % total2)
                    if raw2.lower().count("phase") != 118:
                        out.append("PINS the second paper's bytes count the word phase %d times, the table prints 118"
                                   % raw2.lower().count("phase"))
                    lines2 = raw2.split("\n")
                    if len(lines2) <= 4234 or lines2[854].strip() != \
                            "provide more efficient feedback than classical numerical":
                        out.append("PINS line 855 of the second paper's text no longer prints the classical sentence")
                    if len(lines2) <= 4234 or "Batch calculations had a memory allocation limit of 60 GiB per job" \
                            not in lines2[4233]:
                        out.append("PINS line 4234 of the second paper's text no longer prints the memory-limit sentence")
                    block2 = re.search(r"```text\n(ART party=arXiv:2612\.49146.*?)```", texts["AUTOTQFT.md"], re.S)
                    if block2:
                        for line in block2.group(1).split("\n"):
                            m2 = re.match(r"^COND party=\S+ artefact=.+? cond=(C-\d|SEC-\d) "
                                          r"verdict=(none|present|stated) stems=(.+)$", line.strip())
                            if not m2:
                                continue
                            cid, verdict, stemstr = m2.group(1), m2.group(2), m2.group(3)
                            for pair in stemstr.split(","):
                                s, _, n = pair.rpartition(":")
                                if s in counts2[cid] and counts2[cid][s] != int(n):
                                    out.append("PINS the second paper's bytes count stem %r at %d for %s, "
                                               "the derived block prints %s" % (s, counts2[cid][s], cid, n))
                            recomputed = "present" if any(counts2[cid].values()) else "none"
                            if verdict != recomputed:
                                out.append("PINS the %s verdict is %s on the fetched bytes, the derived block "
                                           "prints %s" % (cid, recomputed, verdict))
            except Exception as exc:
                skips.append("PINS: the second paper's bytes could not be fetched (%s), so AUTOTQFT.md section 3 "
                             "was not re-derived" % str(exc)[:90])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return out, skips


QUOTE_SOURCES = (
    ("eto-4-3-definition", "auf-papers",
     "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "Embodied_Thermodynamic_Organism.pdf", (281, 284)),
    ("eto-4-3-bound", "auf-papers",
     "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "Embodied_Thermodynamic_Organism.pdf", (303, 305)),
    ("declaration-si-definition", "auf-papers",
     "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "LBM_Definition_Declaration.pdf", (799, 805)),
    ("c06-9-disclaimer", "physics-of-intelligence",
     "d37dce2d308c3df119fa7cf6f75f2d7107ad790c", "comparisons/C-06-si-condition-census.md", (468, 469)),
    ("delineations-rule-2", "physics-of-intelligence",
     "5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd", "delineations/README.md", (23, 24)),
    ("delineations-rule-4", "physics-of-intelligence",
     "5bd1efcb801d691a7f22a3f01e03b6b592aeb2dd", "delineations/README.md", (27, 28)),
    ("neuronance-cascade-claim", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (128, 128)),
    ("neuronance-cascade-table", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (130, 137)),
    ("neuronance-proofs", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (139, 139)),
    ("neuronance-bands", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (236, 244)),
    ("neuronance-typical", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (507, 512)),
    ("neuronance-floors", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (685, 689)),
    ("neuronance-lbm", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (105, 109)),
    ("thermics-rung-mapping", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (231, 236)),
    ("conditions-status-c1", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (135, 135)),
    ("conditions-status-c2", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (154, 155)),
    ("conditions-status-c3", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (173, 174)),
    ("conditions-status-c4", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (190, 191)),
    ("conditions-status-sec", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (202, 205)),
    ("conditions-req-c1", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (119, 119)),
    ("conditions-req-c2", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (138, 138)),
    ("conditions-req-c3", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (159, 159)),
    ("conditions-req-c4", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (176, 176)),
    ("thermics-170s", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "CONDITIONS.md", (392, 392)),
    ("thermics-base20-status", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "STATUS.md", (30, 34)),
    ("thermics-pathway-state", "thermics-repo",
     "4b1de42b0f25e265120229e603f317a8c26749d5", "PATHWAY.md", (72, 73)),
    ("neuronance-wave2-bound", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (63, 63)),
    ("neuronance-validators", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (122, 122)),
    ("neuronance-blake3-mac", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (149, 149)),
    ("neuronance-v40", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (17, 17)),
    ("neuronance-ceiling-block", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (218, 226)),
    ("neuronance-tau-block", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (779, 784)),
    ("neuronance-v40-engine", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "README.md", (1150, 1151)),
    ("neuronance-rungs", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb",
     "wave4-wasm/src/cascade.rs", (92, 98)),
    ("token-braid-phase", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb",
     "wave4-wasm/src/token.rs", (10, 10)),
    ("token-tau-d", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "wave4-wasm/src/token.rs", (160, 160)),
    ("token-tau-e", "neuronance", "aace12ba246bc9ec9235181f2c250d979a0dfbcb", "wave4-wasm/src/token.rs", (183, 183)),
    ("physics-sec-canonical", "physics-of-intelligence",
     "d37dce2d308c3df119fa7cf6f75f2d7107ad790c", "README.md", (160, 163)),
    ("delineations-02-sec", "physics-of-intelligence",
     "d37dce2d308c3df119fa7cf6f75f2d7107ad790c", "delineations/02-lbm-qualification-conditions.md", (75, 78)),
    ("anyon-eto-braid", "auf-papers",
     "bdaa4c54e6b3f2c029c04bf918e153739e9cdb0c", "Embodied_Thermodynamic_Organism.pdf", (244, 248)),
    ("anyon-170b-readme", "lbm-repo",
     "27165c6927594c16881559c8d3e5d26a89e685f8", "README.md", (26, 26)),
    ("anyon-170b-memory", "lbm-repo",
     "27165c6927594c16881559c8d3e5d26a89e685f8", "neuro-cognitive-stack/neuro-memory.md", (6, 6)),
    ("anyon-auf-plasma", "auf-repo",
     "8a7e38f78b44a7c266c3d28c4b42ccccc48b0f60", "papers/plasma-drives-unified-field", (23, 25)),
    ("anyon-priorart-braid", "auf-papers",
     "38f6b02dfe14b0ae4ee9bd9cd8f920cd9e1583cb",
     "papers-2026-10-12/formal-prior-art-notice-and-architectural-demarcation-paper.pdf", (77, 82)),
    ("token-braid-phase-v1", "neuronance", "a946444d5987b649d88a8ed1cf72f7be76970b74",
     "wave4-wasm/src/token.rs", (10, 10)),
)


def cell_dates(root, texts, ctx):
    out = []
    stamps = set()
    for name, body in texts.items():
        for m in re.finditer(r"(?<![\d])(\d{4})-(\d{2})-(\d{2})(?![\d])", body):
            y, mo, d = (int(g) for g in m.groups())
            if not (2020 <= y <= 2031 and 1 <= mo <= 12 and 1 <= d <= 31):
                out.append("DATES %s prints the impossible date %s" % (name, m.group(0)))
            stamps.add(m.group(0))
    joined = "\n".join(texts[n] for n in DOCS)
    for need in (PDF_CREATED, ARXIV["published"], "2026-12-28", "2026-12-24", "2026-12-14", "2026-06-04",
                 "2026-01-17", "2026-01-28", "2026-09-14",
                 ATQFT_CREATED, ARXIV2["published"], "2026-12-31", "2026-11-03", "2026-05-17"):
        if need not in joined:
            out.append("DATES the record never states %s" % need)
    if texts["README.md"].count(PDF_CREATED) < 1:
        out.append("DATES README.md section 2 no longer prints the notice's own creation stamp")
    if texts["README.md"].count(ATQFT_CREATED) < 1:
        out.append("DATES README.md no longer prints the second notice's own creation stamp")
    if "submitted December 28, 2026" not in joined:
        out.append("DATES the notice's dating line is no longer quoted in the record")
    if "submitted December 28, 2026" not in ctx["text_layer"]:
        out.append("DATES the notice no longer dates the artefact to a December 28 submission")
    if "Published December 30, 2026" not in ctx["atqft_layer"]:
        out.append("DATES the second notice no longer dates its artefact to a December 30 publication")
    sec9 = texts["README.md"].split("## 9. The dating line", 1)
    if len(sec9) < 2:
        out.append("DATES README.md carries no dating-line section")
    else:
        block = sec9[1].split("\n## ", 1)[0]
        for need in (ARXIV["published"], "submitted December 28,", "2026-12-23 / 28"):
            if need not in block:
                out.append("DATES README.md section 9 no longer prints %r beside the other reading" % need)
    for label, day in ANCHORS.items():
        if day > ARXIV["published"][:10]:
            out.append("DATES the estate anchor %s reads %s, after the artefact's own record date" % (label, day))
        if day not in joined:
            out.append("DATES the anchor date %s for %s is stated nowhere in the record" % (day, label))
    for _route, _clone, _commit, day, _days, _label in ANYON_ROUTES:
        if day > ARXIV2["published"][:10]:
            out.append("DATES the anyon route %s reads %s, after the second artefact's record date"
                       % (_route[:40], day))
        if day not in joined:
            out.append("DATES the anyon route date %s is stated nowhere in the record" % day)
    if len(stamps) < 8:
        out.append("DATES only %d distinct calendar dates appear across the record" % len(stamps))
    ctx["dates"] = len(stamps)
    return out


def cell_citation(root, texts, ctx):
    out = []
    bib = texts["CITATION.bib"]
    entries = re.findall(r"^@misc\{([a-z0-9]+),", bib, re.M)
    if len(entries) != 12:
        out.append("CITATION %d entries in CITATION.bib, the record states 12" % len(entries))
    if len(set(entries)) != len(entries):
        dupes = [k for k, n in Counter(entries).items() if n > 1]
        out.append("CITATION duplicated keys %s" % ", ".join(dupes))
    if "| `CITATION.bib` | 12 entries" not in texts["README.md"]:
        out.append("CITATION README.md section 11 does not state 12 entries")
    body = "\n".join(texts[n] for n in DOCS)
    checks = (
        ("aevov2026spatialnotice", PDF_SHA),
        ("guan2026uspace", "5,277,589"),
        ("afolabi2026eto", "7a99fe0a2f4c07078a1349320335f03d7ef6f28560c0437978412f12d58b8540"),
        ("afolabi2026lbmdeclaration", "47cb7ba790351a1abb244a0de0b08b53510c7a13c825cea5af964a3f6157f694"),
        ("afolabi2026tier", "f35800fb1e8408b2"),
        ("afolabi2026conditions", "ba9b2f199aa7ac6a99da774489ab844aaae98ff256b4306ccb2d171e851ccff7"),
        ("afolabi2026c06census", "effd74faf1c84a538888ea75b2b06589a62a91963c4a498c920ff24acbadc54b"),
        ("afolabi2026opensi", "4729526054c47d4c81049bf98a242c8a1951a60fdf3ca863ce7be3954190a7d7"),
        ("afolabi2026neuronance", "3b78f85342a9df06"),
        ("aevov2026autotqftnotice", ATQFT_PDF_SHA),
        ("tang2026autotqft", "1,172,256"),
        ("afolabi2026priorart", "7da47b9d663cb10f"),
    )
    for key, needle in checks:
        if key not in entries:
            out.append("CITATION no entry keyed %s" % key)
        if needle not in body:
            out.append("CITATION %s prints %s which no document of this record states" % (key, needle[:32]))
    for needle, why in ((NOTICE_PDF.rsplit("/", 1)[1], "does not name the designated file"),
                        (PDF_SHA, "does not carry the designated digest"),
                        ("{:,}".format(PDF_BYTES), "does not print the designated byte count"),
                        (ATQFT_PDF.rsplit("/", 1)[1], "does not name the second designated file"),
                        (ATQFT_PDF_SHA, "does not carry the second designated digest"),
                        ("{:,}".format(ATQFT_PDF_BYTES), "does not print the second designated byte count")):
        if needle not in bib:
            out.append("CITATION the notice entry %s of the document README.md section 2 designates" % why)
    if "arXiv non-exclusive distribution 1.0" not in bib or "nonexclusive-distrib/1.0" not in body:
        out.append("CITATION the subject paper's licence is not stated in both the bib file and the prose")
    prose = body + "\n" + texts[NOTICE_TXT] + "\n" + texts[ATQFT_TXT]
    for token in sorted(set(re.findall(r"\b[0-9a-f]{16,64}\b", bib))):
        if token not in prose:
            out.append("CITATION the bib file prints the digest %s which no document of this record carries"
                       % token[:16])
    for token in sorted(set(re.findall(r"\b\d{1,3}(?:,\d{3})+\b", bib))):
        if token not in prose:
            out.append("CITATION the bib file prints the byte count %s which no document of this record carries"
                       % token)
    return out


def cell_license(root, texts, ctx):
    out = []
    lic = texts["LICENSE"]
    sections = re.findall(r"(?m)^\d+\. [A-Z][A-Z ,\-—’']+", lic)
    if len(sections) != 6:
        out.append("LICENSE %d numbered sections, the record states 6" % len(sections))
    for head in LICENSE_SECTIONS:
        if head not in lic:
            out.append("LICENSE the section headed %r is gone or renamed" % head)
    for need in ("CC BY 4.0", "nonexclusive-distrib/1.0", "NOT LICENSED BY THIS REPOSITORY", "NO WARRANTY"):
        if need not in lic:
            out.append("LICENSE the section that states %r is gone" % need)
    if "PRIOR ART" not in lic:
        out.append("LICENSE the prior-art section is missing, which is where this record bounds an audit of a description")
    one = lic.split("2. CHECKER", 1)[0]
    for name in DOCS:
        if name not in one:
            out.append("LICENSE section 1 does not name %s, a document this record commits" % name)
    if "| licence | CC BY 4.0" not in texts["STATUS.md"]:
        out.append("LICENSE STATUS.md no longer points at the licence the record states")
    ctx["licence_sections"] = len(sections)
    return out


# A sentence that says a substrate executes, holds or phase-locks one of these is a claim about the machine,
# not about a document. It is refused unless the same sentence negates it, which is how this record states the
# boundary in README.md section 10 without asserting the opposite.
HARDWARE = re.compile(r"\b(?:executes?|executed|performs?|achieves?|holds?|phase-locks?|runs?)\b[^.]*?"
                      r"\b(mirror operator|mirror relation|topological fixed point|hardware primitive|"
                      r"entanglement|phase-lock(?:ing)?|Chern number)\b", re.I)
GUARD = re.compile(r"\b(?:not|no|never|without|declines|withheld|refuses|does(?:n|')t)|\u2014\s*no\b", re.I)

FORBIDDEN = (
    (r"(?m)^.*\|\s*graded\s*\|", "assigns the status graded to a row"),
    (r"\bconditions? (?:are|is) graded\b", "states that a condition is graded"),
    (r"\bnow graded\b", "promotes a status"),
    (r"\bis not (?:quantum|entangled|a quantum)", "denies a quantum character"),
    (r"\bnot (?:of|part of) the quantum\b", "denies membership of the quantum programme"),
    (r"\bproves?\b", "asserts a proof where the record states a read"),
)


def sentences(text):
    """(first line number, sentence) for each sentence of a document, markdown structure removed.

    A line-based scan cannot see a claim that wraps across two lines, and the claims this rule refuses are the
    long ones. The join keeps the line number of a sentence's first line so a finding points somewhere.
    """
    out = []
    buf, start = [], None
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("|") or line.startswith("```"):
            if buf:
                out.append((start, " ".join(buf)))
                buf, start = [], None
            continue
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            if buf:
                out.append((start, " ".join(buf)))
                buf, start = [], None
            continue
        if start is None:
            start = number
        for piece in re.split(r"(?<=[.!?])\s+", stripped):
            if not piece:
                continue
            if re.search(r"[.!?]$", piece):
                buf.append(piece)
                out.append((start, " ".join(buf)))
                buf, start = [], None
            else:
                if start is None:
                    start = number
                buf.append(piece)
    if buf:
        out.append((start, " ".join(buf)))
    return out


def cell_boundary(root, texts, ctx):
    out = []
    hits = 0
    for name in DOCS + ("LICENSE", "CITATION.bib", "docs/estate-quotes.txt"):
        for number, line in enumerate(texts[name].split("\n"), 1):
            for frag in ("/home/", "/Users/", "C:\\", "os.path.expanduser") + BOUNDARY_PATTERNS:
                if frag in line:
                    hits += 1
                    out.append("BOUNDARY %s:%d carries a machine-local path fragment %r" % (name, number, frag))
            for why, pat in BOUNDARY_REGEXES:
                if re.search(pat, line):
                    hits += 1
                    out.append("BOUNDARY %s:%d carries %s" % (name, number, why))
            for pat, why in FORBIDDEN:
                if re.search(pat, line):
                    hits += 1
                    out.append("BOUNDARY %s:%d %s: %s" % (name, number, why, line.strip()[:90]))
    for number, line in enumerate(fields(ctx["text_layer"]), 1):
        if "/home/" in line:
            out.append("BOUNDARY the designated notice prints a machine-local path at line %d" % number)
    for name in DOCS:
        for number, sentence in sentences(texts[name]):
            if HARDWARE.search(sentence) and not GUARD.search(sentence):
                hits += 1
                out.append("BOUNDARY %s:%d asserts a hardware operation no instrument grades here: %s"
                           % (name, number, sentence.strip()[:100]))
    self_check = open(os.path.join(root, "check_delineations.py"), encoding="utf-8").read() \
        if os.path.exists(os.path.join(root, "check_delineations.py")) else ""
    if self_check.count('"/home/"') < 1:
        out.append("BOUNDARY the instrument no longer carries the path rule it enforces")
    if "+ BOUNDARY_PATTERNS" not in self_check or "for why, pat in BOUNDARY_REGEXES" not in self_check:
        out.append("BOUNDARY the instrument declares the fragment and credential lists but no longer scans them")
    ctx["boundary_hits"] = hits
    return out


# ---------------------------------------------------------------- runner

def cell_priority(root, texts, ctx):
    """The estate's dated priority, recomputed from the two date strings printed in each row."""
    out = []
    doc = texts["PRIORITY.md"]
    rows = table_rows(doc.split("### 1.1", 1)[0], "## 1. The estate's anchors, against the artefact's one date",
                      r"Quantum Mirror Theory deposit|`aevov/|four-layer Spatial Intelligence definition"
                      r"|C-06 condition census|eight physical conditions")
    if len(rows) != len(ANCHORS):
        out.append("PRIORITY section 1 prints %d anchor rows, this instrument pins %d estate anchors"
                   % (len(rows), len(ANCHORS)))
    seen = {}
    art_day = ARXIV["published"][:10]
    for cells in rows:
        if len(cells) != 5:
            out.append("PRIORITY section 1 has a row with %d cells, the table publishes 5" % len(cells))
            continue
        label, day, route, how, days = cells
        seen[label] = day
        if label not in ANCHORS:
            out.append("PRIORITY section 1 prints an anchor this instrument does not pin: %s" % label)
            continue
        if day != ANCHORS[label]:
            out.append("PRIORITY the %s anchor is pinned at %s, the row reads %s" % (label, ANCHORS[label], day))
        try:
            a = datetime.fromisoformat(day)
        except ValueError:
            out.append("PRIORITY the %s row prints the unreadable date %r" % (label, day))
            continue
        margin = (datetime.fromisoformat(art_day) - a).days
        if margin <= 0:
            out.append("PRIORITY the %s anchor reads %s, which does not predate the artefact's %s"
                       % (label, day, art_day))
        if days != str(margin):
            out.append("PRIORITY the %s row prints %s days before the artefact, its own two dates give %d"
                       % (label, days, margin))
        if not route.strip() or not how.strip():
            out.append("PRIORITY the %s row names no route or no method for its date" % label)
        if day not in how:
            out.append("PRIORITY the %s row does not print the dated field its margin is read from" % label)
    for label in ANCHORS:
        if label not in seen:
            out.append("PRIORITY section 1 carries no row for the pinned anchor %s" % label)
    prose = collapse(doc)
    earliest = min(ANCHORS.values())
    m = re.search(r"earliest anchor in this table is (\d{4}-\d{2}-\d{2}) and the artefact's is "
                  r"(\d{4}-\d{2}-\d{2}), which is (\d+) days", prose)
    want_margin = (datetime.fromisoformat(art_day) - datetime.fromisoformat(earliest)).days
    if not m:
        out.append("PRIORITY section 1 no longer states its earliest anchor with the arithmetic beside it")
    elif (m.group(1), m.group(2), int(m.group(3))) != (earliest, art_day, want_margin):
        out.append("PRIORITY states the margin as %s to %s of %s days, the table gives %s to %s of %d"
                   % (m.group(1), m.group(2), m.group(3), earliest, art_day, want_margin))
    def_margin = (datetime.fromisoformat(art_day)
                  - datetime.fromisoformat(ANCHORS["four-layer Spatial Intelligence definition"])).days
    if ("four-layer definition commit is %d days before" % def_margin) not in prose:
        out.append("PRIORITY no longer states the four-layer definition margin as %d days" % def_margin)
    if "Every registry date below was re-read" not in prose or "on the stamp in the same column" not in collapse(
            doc.split("## 1.", 1)[0]):
        out.append("PRIORITY no longer states that each anchor date was read from a stamped route")
    readme = collapse(texts["README.md"])
    qns_margin = (datetime.fromisoformat(art_day)
                  - datetime.fromisoformat(ANCHORS["`aevov/qns-specification` repository"])).days
    for phrase in ("%d days before the artefact's arXiv publication" % qns_margin, "%d days before" % def_margin):
        if phrase not in readme:
            out.append("PRIORITY README.md section 3 no longer carries the margin %r" % phrase)
    if "recomputes every day count" not in readme:
        out.append("PRIORITY README.md no longer states that this cell recomputes the day counts")
    art2_day = ARXIV2["published"][:10]
    arows = table_rows(doc, "### 1.1 The anyon construction, and the routes that date it", r"`aevov/")
    if len(arows) != len(ANYON_ROUTES):
        out.append("PRIORITY section 1.1 prints %d route rows, this instrument pins %d anyon routes"
                   % (len(arows), len(ANYON_ROUTES)))
    seen_routes = set()
    for cells in arows:
        if len(cells) != 5:
            out.append("PRIORITY section 1.1 has a row with %d cells, the table publishes 5" % len(cells))
            continue
        route, day, what, label, days = cells
        match = next((r for r in ANYON_ROUTES if r[0] == route), None)
        if match is None:
            out.append("PRIORITY section 1.1 prints a route this instrument does not pin: %s" % route)
            continue
        seen_routes.add(route)
        _route, _clone, commit, want_day, want_days, want_label = match
        if day != want_day:
            out.append("PRIORITY the %s route is pinned at %s, the row reads %s" % (route[:40], want_day, day))
        if commit[:12] not in route:
            out.append("PRIORITY the %s row does not name the pinned commit prefix %s" % (route[:40], commit[:12]))
        if label != want_label:
            out.append("PRIORITY the %s route carries %r here, section 1.1 labels it %r"
                       % (route[:40], want_label, label))
        if not what.strip():
            out.append("PRIORITY the %s route names no dated print for its claim" % route[:40])
        margin2 = (datetime.fromisoformat(art2_day) - datetime.fromisoformat(day)).days
        if margin2 != want_days:
            out.append("PRIORITY the pinned %s route gives %d days before the second artefact, the constant reads %d"
                       % (route[:40], margin2, want_days))
        if days != str(margin2):
            out.append("PRIORITY the %s row prints %s days before the artefact, its own dates give %d"
                       % (route[:40], days, margin2))
    for _route, _clone, _commit, _day, _days, _label in ANYON_ROUTES:
        if _route not in seen_routes:
            out.append("PRIORITY section 1.1 carries no row for the pinned route %s" % _route)
    for phrase, want_n, a, b in ANYON_MARGIN:
        got_n = (datetime.fromisoformat(b) - datetime.fromisoformat(a)).days
        if want_n != got_n:
            out.append("PRIORITY the pinned margin %r reads %d days, its own dates give %d" % (phrase, want_n, got_n))
        if phrase not in prose and phrase not in collapse(texts["VERIFICATION.md"]):
            out.append("PRIORITY the margin statement %r is gone from section 1.1 and section 10" % phrase)
    if ("measured against the artefact's publication date %s rather than the %s date"
            % (art2_day, art_day)) not in prose:
        out.append("PRIORITY section 1.1 no longer states which artefact date its margins use")
    at = collapse(texts["AUTOTQFT.md"])
    m227 = (datetime.fromisoformat(art2_day) - datetime.fromisoformat("2026-05-17")).days
    m107 = (datetime.fromisoformat(art2_day) - datetime.fromisoformat("2026-09-14")).days
    if ("put the estate's anyonic naming %d days and its \u03c0/5 Rust implementation %d days before the artefact"
            % (m227, m107)) not in at:
        out.append("PRIORITY AUTOTQFT.md section 12 no longer states the anyon margins as %d and %d days"
                   % (m227, m107))
    vhead = "## 10. The anyon construction, at its routes"
    verif = texts["VERIFICATION.md"]
    if vhead not in verif:
        out.append("PRIORITY VERIFICATION.md carries no section 10")
        return out
    sec10 = verif.split(vhead, 1)[1]
    if ARXIV2["published"] not in collapse(sec10):
        out.append("PRIORITY VERIFICATION.md section 10 no longer prints the second artefact's publication instant")
    vrows = table_rows(verif, vhead, r"`aevov/|the same file")
    if len(vrows) != 6:
        out.append("PRIORITY VERIFICATION.md section 10 prints %d route rows, the record derives its counts from 6"
                   % len(vrows))
    commits = set()
    repos = set()
    dayset = set()
    for cells in vrows:
        if len(cells) != 5:
            out.append("PRIORITY the section 10 table has a row with %d cells" % len(cells))
            continue
        commits |= set(re.findall(r"`([0-9a-f]{12})`", cells[0]))
        repos |= set(re.findall(r"`aevov/([A-Za-z0-9\-]+)`", cells[0]))
        if not re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", cells[2]):
            out.append("PRIORITY the section 10 row prints the unreadable instant %r" % cells[2])
            continue
        got_margin = (datetime.fromisoformat(art2_day)
                      - datetime.fromisoformat(cells[2][:10])).days
        if cells[4] != str(got_margin):
            out.append("PRIORITY the section 10 row prints %s days before the artefact, its instant gives %d"
                       % (cells[4], got_margin))
        dayset.add(got_margin)
    if dayset:
        counts_line = ("The table's counts: %d route rows, %d distinct commits, %d distinct repositories, "
                       "%d day counts before the artefact ranging %d to %d"
                       % (len(vrows), len(commits), len(repos), len(dayset), min(dayset), max(dayset)))
        if counts_line not in collapse(verif):
            out.append("PRIORITY VERIFICATION.md section 10 no longer states the counts line %r" % counts_line)
        if {r[4] for r in ANYON_ROUTES} - dayset:
            out.append("PRIORITY the section 1.1 day counts no longer sit inside the section 10 set")
    if "one file read byte-for-byte identical at two commits" not in collapse(verif):
        out.append("PRIORITY VERIFICATION.md section 10 no longer states the token.rs blob equality")
    for needle in (format(AEVOV_READ["bytes"], ","), "x-cr8-digest", "`AnyonicVFS` 7 times",
                   "`anyonKeys` 6 times", "page line %d" % AEVOV_READ["fibonacci_line"],
                   "page lines %s" % AEVOV_READ["braid_lines"], "%d log entries" % AEVOV_READ["cert_entries"],
                   AEVOV_READ["cert_first"], AEVOV_READ["stamp"], "`Math.PI / 5` and `meshwork` occur 0 times"):
        if needle not in sec10:
            out.append("PRIORITY VERIFICATION.md section 10 no longer prints the web-surface read %r" % needle)
    for zero in ("`anyon` occurs 0 times", "`Fibonacci` 0 times", "`\u03c0/5` 0 times"):
        if zero not in collapse(sec10):
            out.append("PRIORITY VERIFICATION.md section 10 no longer states the Zenodo deposit read %r" % zero)
    return out


def vocab_counts(text):
    """The PRIORITY.md section 3 read: a case-insensitive substring count over the whole bytes."""
    low = text.lower()
    return {label: low.count(VOCAB_KEYS[label]) for label in VOCAB_KEYS}


def vocab_table_rows(texts):
    rows = table_rows(texts["PRIORITY.md"], "## 3. The vocabulary read, which is the part that decides",
                      r"`[^`]+`")
    parsed = {}
    for cells in rows:
        if len(cells) != 5 or not cells[0].startswith("`"):
            continue
        parsed[cells[0].strip("`")] = [c for c in cells[1:]]
    return parsed


def cell_pack(root, texts, ctx):
    """The substrate-vocabulary read: the published table, and the bytes each column is counted from."""
    out = []
    skips = []
    table = vocab_table_rows(texts)
    if len(table) != len(VOCAB_KEYS):
        out.append("PACK PRIORITY.md section 3 publishes %d counted strings, this instrument pins %d"
                   % (len(table), len(VOCAB_KEYS)))
    for label, counts in sorted(VOCAB.items()):
        row = table.get(label)
        if row is None:
            out.append("PACK PRIORITY.md section 3 carries no row for %r" % label)
            continue
        if row != [str(c) for c in counts]:
            out.append("PACK the published row for %r reads %s, the pinned read is %s"
                       % (label, " ".join(row), " ".join(str(c) for c in counts)))
    for label in table:
        if label not in VOCAB:
            out.append("PACK PRIORITY.md section 3 counts a string this instrument does not pin: %r" % label)
    header = re.search(r"^\| term \|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|$", texts["PRIORITY.md"], re.M)
    if not header:
        out.append("PACK PRIORITY.md section 3 has no column header to read the corpus sizes from")
    else:
        sizes = [format(n, ",") for n in (ARXIV["text_bytes"], 33232, 74242, ARXIV2["text_bytes"])]
        for col, size in zip(header.groups(), sizes):
            if size not in col:
                out.append("PACK the published column %r does not name the %s-byte corpus it is counted over"
                           % (col.strip(), size))
    zeros = [k for k in VOCAB_KEYS if VOCAB[k][0] == 0]
    nonzero = [k for k in VOCAB_KEYS if VOCAB[k][0]]
    stmt = ("The table holds %d counted strings; %d read 0 occurrences in the Uspace artefact's text, and the"
            % (len(VOCAB_KEYS), len(zeros)))
    if stmt not in collapse(texts["PRIORITY.md"]):
        out.append("PACK PRIORITY.md section 3 no longer states the read as %d strings of which %d are zero"
                   % (len(VOCAB_KEYS), len(zeros)))
    if len(nonzero) != 1 or nonzero[0] != "dimension":
        out.append("PACK the pinned table has %d nonzero artefact columns, the record names one" % len(nonzero))
    else:
        ordinal = {18: "eighteenth", 19: "nineteenth", 20: "twentieth"}[len(VOCAB_KEYS)]
        if ("%s is `dimension` at %d" % (ordinal, VOCAB["dimension"][0])) not in collapse(texts["PRIORITY.md"]):
            out.append("PACK PRIORITY.md section 3 does not name the single nonzero string as `dimension` at %d"
                       % VOCAB["dimension"][0])
        for doc, phrase in (("README.md", "%d of the %d counted strings occur 0 times" % (len(zeros), len(VOCAB_KEYS))),
                            ("NOTICE.md", "%d of the %d counted strings read 0 occurrences" % (len(zeros), len(VOCAB_KEYS)))):
            if phrase not in collapse(texts[doc]):
                out.append("PACK %s no longer carries the vocabulary read as %r" % (doc, phrase))
    zeros2 = [k for k in VOCAB_KEYS if VOCAB[k][3] == 0]
    nz2 = sorted((k for k in VOCAB_KEYS if VOCAB[k][3]), key=lambda k: -VOCAB[k][3])
    enum2 = (", ".join("`%s` %d" % (k, VOCAB[k][3]) for k in nz2[:-1])
             + " and `%s` %d" % (nz2[-1], VOCAB[nz2[-1]][3]))
    stmt2 = ("In the autoTQFT artefact's text the same count reads %d zeros and %d non-zeros: %s"
             % (len(zeros2), len(VOCAB_KEYS) - len(zeros2), enum2))
    if stmt2 not in collapse(texts["PRIORITY.md"]):
        out.append("PACK PRIORITY.md section 3 no longer states the second artefact's read as %r" % stmt2)
    for claim in ("`lattice` 0 times", "`packing` 0 times", "`substrate` 0 times"):
        if claim.replace("`", "") not in collapse(texts["README.md"]).replace("`", ""):
            out.append("PACK README.md section 3 no longer states %s in the artefact's text" % claim)
    if "100,123 bytes" not in collapse(texts["README.md"]):
        out.append("PACK README.md section 3 no longer bounds the zero counts by the paper's byte count")
    for key in VOCAB_CENSUS:
        label = next((k for k, v in VOCAB_KEYS.items() if v == key), None)
        if label is None:
            out.append("PACK the census cross-check names %r, which the published table does not count" % key)
        elif VOCAB[label][1] != VOCAB_CENSUS[key]:
            out.append("PACK the estate column reads %d for %s, the census row for the same file prints %d"
                       % (VOCAB[label][1], label, VOCAB_CENSUS[key]))
    if ("%d of the strings" % len(VOCAB_CENSUS)) not in collapse(texts["VERIFICATION.md"]):
        out.append("PACK VERIFICATION.md no longer states how many stems the census cross-check shares")
    paper = ctx.get("paper_counts")
    if paper is None:
        skips.append("PACK: the Uspace artefact column was not re-counted. `--census` fetches the paper's bytes "
                     "and counts them again.")
    else:
        for label in sorted(VOCAB_KEYS):
            if paper[label] != VOCAB[label][0]:
                out.append("PACK the paper's bytes read %d occurrences of %r, the published column is %d"
                           % (paper[label], label, VOCAB[label][0]))
    paper2 = ctx.get("paper2_counts")
    if paper2 is None:
        skips.append("PACK: the autoTQFT artefact column was not re-counted. `--census` fetches "
                     "arXiv:2612.49146v1 and counts its bytes again.")
    else:
        for label in sorted(VOCAB_KEYS):
            if paper2[label] != VOCAB[label][3]:
                out.append("PACK the second paper's bytes read %d occurrences of %r, the published column is %d"
                           % (paper2[label], label, VOCAB[label][3]))
    for corpus, key, column, flag in (("aevov/thermics CONDITIONS.md", "conditions_counts", 1, "--pins"),
                                      ("aevov/neuronance README.md", "neuronance_counts", 2, "--pins")):
        got = ctx.get(key)
        if got is None:
            skips.append("PACK: %s was not re-counted, `--pins ESTATE_ROOT` reads the blob at its pinned commit"
                         % corpus)
            continue
        for label in sorted(VOCAB_KEYS):
            if got[label] != VOCAB[label][column]:
                out.append("PACK %s reads %d occurrences of %r, the published column is %d"
                           % (corpus, got[label], label, VOCAB[label][column]))
    census = ctx.get("blobs", {}).get(("physics-of-intelligence",
                                       "comparisons/C-06-si-condition-census.md"))
    if census is None:
        skips.append("PACK: the C-06 census rows were not re-read, `--pins ESTATE_ROOT` reads the blob at d37dce2d308c")
    else:
        rows = re.findall(r"^COND party=aevov estate artefact=thermics CONDITIONS\.md cond=\S+ verdict=\S+ stems=(.+) bound=",
                          census, re.M)
        if len(rows) != 8:
            out.append("PACK the census prints %d estate rows for thermics CONDITIONS.md, the grid has 8" % len(rows))
        published = {}
        for line in rows:
            for part in line.split(","):
                if ":" in part:
                    k, v = part.rsplit(":", 1)
                    published[k] = int(v)
        for key, want in sorted(VOCAB_CENSUS.items()):
            if key not in published:
                out.append("PACK the census's estate rows no longer publish a count for %r" % key)
            elif published[key] != want:
                out.append("PACK the census row reads %s:%d, this instrument pins %d" % (key, published[key], want))
    return out, skips


OFFLINE = (cell_files, cell_docs, cell_audit, cell_stems, cell_register, cell_priority, cell_cascade,
           cell_bands, cell_layers, cell_counts, cell_locators, cell_quotes, cell_pins, cell_dates,
           cell_citation, cell_license, cell_boundary, cell_pack, cell_matrix, cell_arith, cell_figure)


def run_all(root, ctx):
    findings, skips, lines = [], [], []
    texts = files_to_read(root)
    for cell in OFFLINE:
        try:
            res = cell(root, texts, ctx)
        except Exception as exc:
            res = ["%s: the cell raised %s: %s" % (cell.__name__.split("_", 1)[1].upper(), type(exc).__name__, str(exc)[:160])]
        if isinstance(res, tuple):
            got, skipped = res
        else:
            got, skipped = res, []
        fixed = []
        for f in got:
            fixed.append(f if f.split(" ", 1)[0] in CELLS else "%s: %s" % (cell.__name__.split("_", 1)[1].upper(), f))
        findings += fixed
        skips += skipped
        lines.append("%-9s %d findings" % (cell.__name__.split("_", 1)[1].upper(), len(got)))
    return findings, skips, lines


# ---------------------------------------------------------------- selftest

def _mutate_readme(s):
    return s.replace("(lines 173-174) | not met |", "(lines 173-174) | Hypothesis |")


def _mutate_notice_stems(s):
    return s.replace("cond=C-4 verdict=none stems=entropy:0,thermal:0,temperature:0",
                     "cond=C-4 verdict=stated stems=entropy:0,thermal:0,temperature:0")


def _mutate_notice_art(s):
    return s.replace("bytes=100123 fields=3698", "bytes=100123 fields=3699")


def _mutate_readme_cascade(s):
    return s.replace("| E8 | 8 | 0.2537 | π⁴ / 384 | 0.2536695079 |", "| E8 | 8 | 0.2537 | π⁴ / 384 | 0.2599999999 |")


def _mutate_notice_bands(s):
    return s.replace("2.0–3.0 (≤ 2.8 sycophantic)", "2.1–3.0 (≤ 2.8 sycophantic)")


def _mutate_layers(s):
    return s.replace("| 5 | — | Metabolic layer | — | — |", "| 5 | — | — | — | — |")


def _mutate_readme_counts(s):
    return s.replace("| third-party artefacts in C-06 | 23, over 184", "| third-party artefacts in C-06 | 24, over 184")


def _mutate_notice_loc(s):
    return s.replace("(uspace-v2.txt:49-85)", "(uspace-v2.txt:49-99)")


def _mutate_stale_layer_loc(s):
    return s.replace("uspace-v2.txt:34-38", "uspace.txt:34-38")


def _mutate_marker_fields(s):
    return s.replace("fields 57, 95, 145, 204", "fields 57, 95, 145, 205")


def _mutate_ref_quote(s):
    return s.replace('"None", "Absent"', '"None", "Missing"', 1)


def _mutate_readme_quote(s):
    return s.replace("> It does not claim any party's system fails the conditions. It grades descriptions.",
                     "> It does not claim any party's system fails the conditions. It grades throughput.")


def _mutate_verification_date(s):
    return s.replace("2026-12-24T18:59:56Z", "2027-13-45T18:59:56Z")


def _mutate_citation(s):
    return s.replace("ba9b2f199aa7ac6a99da774489ab844aaae98ff256b4306ccb2d171e851ccff7",
                     "ba9b2f199aa7ac6a99da774489ab844aaae98ff256b4306ccb2d171e851ccff0", 1)


def _mutate_citation_revision(s):
    return s.replace("delineation-v2.pdf", "delineation.pdf")


def _mutate_license(s):
    return s.replace("5. PRIOR ART AND DESIGNATIONS", "5. PRIOR ART")


def _mutate_status_path(s):
    return s.replace("No credential, no network and no other repository is needed",
                     "Read from /home/operator/estate/scratch at build time")


def _mutate_readme_lines(s):
    return s.replace("| `LICENSE` | CC BY 4.0 | 72 |", "| `LICENSE` | CC BY 4.0 | 68 |")


def _mutate_boundary_fragment(s):
    return s.replace("## 10. What this record does not claim",
                     "## 10. What this record does not claim\n\nThe Studio's MOPS equation and its Jara thresholds are named here.")


def _mutate_token_value(s):
    return s.replace("## 5. Recorded instrument output", "## 5. Recorded instrument output\n\nThe read was repeated with `Authorization` carrying hf_AbCdEfGhIjKlMnOpQrStuvwx.")


def _mutate_sec3_counts(s):
    return s.replace("| sum of those bytes | 1,034,696 |", "| sum of those bytes | 1,034,690 |")


def _mutate_verification_pins(s):
    return s.replace("| `README.md` | `aevov/neuronance-the-worlds-only-neurological-resonance-framework` at `aace12ba246bc9ec9235181f2c250d979a0dfbcb` | 2026-12-18T20:07:29Z | 74,242 |",
                     "| `README.md` | `aevov/neuronance-the-worlds-only-neurological-resonance-framework` at `aace12ba246bc9ec9235181f2c250d979a0dfbcb` | 2026-12-18T20:07:29Z | 74,243 |")


def _mutate_priority_days(s):
    return s.replace("| 341 |", "| 340 |")


def _mutate_pack_counts(s):
    return s.replace("| `lattice` | 0 | 8 | 45 |", "| `lattice` | 0 | 9 | 45 |")


def _mutate_readme_assertion(s):
    return s.replace("- It does not assert that any substrate executes a mirror relation in hardware",
                     "- The estate's substrate executes the mirror operator as a hardware primitive")


def _mutate_license_superseded(s):
    return s.replace("docs/uspace-v2.txt", "docs/uspace.txt", 1)


def _mutate_license_docs(s):
    return s.replace("PRIORITY.md, ", "", 1)


MUTANTS = (
    ("AUDIT", "README.md", _mutate_readme, "this record's verdict for"),
    ("STEMS", "NOTICE.md", _mutate_notice_stems, "verdict"),
    ("STEMS", "NOTICE.md", _mutate_notice_art, "ART row prints fields="),
    ("CASCADE", "README.md", _mutate_readme_cascade, "gives"),
    ("BANDS", "NOTICE.md", _mutate_notice_bands, "no longer transcribes"),
    ("LAYERS", "README.md", _mutate_layers, "Metabolic layer"),
    ("COUNTS", "README.md", _mutate_readme_counts, "README.md section 6 prints"),
    ("LOCATORS", "NOTICE.md", _mutate_notice_loc, "not a locator"),
    ("LOCATORS", "NOTICE.md", _mutate_stale_layer_loc, "a text layer this record does not commit"),
    ("LOCATORS", "REFERENCES.md", _mutate_marker_fields, "the committed text layer carries them at"),
    ("QUOTES", "README.md", _mutate_readme_quote, "does not resolve"),
    ("QUOTES", "REFERENCES.md", _mutate_ref_quote, "does not appear in the source"),
    ("DATES", "VERIFICATION.md", _mutate_verification_date, "impossible date"),
    ("CITATION", "CITATION.bib", _mutate_citation, "no document of this record carries"),
    ("CITATION", "CITATION.bib", _mutate_citation_revision, "does not name the designated file"),
    ("LICENSE", "LICENSE", _mutate_license, "is gone or renamed"),
    ("LOCATORS", "LICENSE", _mutate_license_superseded, "a path this record does not commit"),
    ("LICENSE", "LICENSE", _mutate_license_docs, "section 1 does not name"),
    ("BOUNDARY", "STATUS.md", _mutate_status_path, "machine-local path"),
    ("BOUNDARY", "README.md", _mutate_readme_assertion, "hardware operation"),
    ("BOUNDARY", "README.md", _mutate_boundary_fragment, "fragment"),
    ("BOUNDARY", "STATUS.md", _mutate_token_value, "Hub token form"),
    ("FILES", "README.md", lambda s: s.replace("| `LICENSE` | CC BY 4.0 | 72 |", "| `LICENCE.md` | CC BY 4.0 | 72 |"), "names"),
    ("FILES", "README.md", _mutate_readme_lines, "README.md section 11 prints"),
    ("DOCS", "README.md", lambda s: s.replace("239,867", "239,860"), "the notice's byte count"),
    ("REGISTER", "NOTICE.md", lambda s: s.replace("The verdict words divide 4 `None` and 4 `Absent`",
                                                  "The verdict words divide 5 `None` and 3 `Absent`"), "4 None and 4 Absent"),
    ("PINS", "VERIFICATION.md", _mutate_verification_pins, "byte count"),
    ("PINS", "VERIFICATION.md", _mutate_sec3_counts, "section 3 gives"),
    ("PRIORITY", "PRIORITY.md", _mutate_priority_days, "its own two dates give"),
    ("PACK", "PRIORITY.md", _mutate_pack_counts, "the published row for"),
    ("MATRIX", "AUTOTQFT.md", lambda s: s.replace("≥ 0.60 to ≥ 0.95", "≥ 0.65 to ≥ 0.95"), "the pair of floors"),
    ("ARITH", "AUTOTQFT.md", lambda s: s.replace("2^6 · 125", "2^6 · 126"), "factorises"),
    ("FIGURE", "AUTOTQFT.md", lambda s: s.replace("| A2 (W2) | 0.40 |", "| A2 (W2) | 0.45 |"), "the A2 bar"),
)


def selftest(root):
    base_ctx = {"net": False, "census": False}
    findings, skips, _ = run_all(root, base_ctx)
    if findings:
        print("SELFTEST baseline is not clean: %d findings" % len(findings))
        for f in findings[:6]:
            print("  " + f)
        return 1
    failures = 0
    cells_hit = set()
    tmp = tempfile.mkdtemp(prefix="check-delineations-selftest-")
    try:
        for n, (cell, name, fn, needle) in enumerate(MUTANTS, 1):
            work = os.path.join(tmp, "%02d-%s" % (n, cell.lower().replace("_", "-")))
            shutil.copytree(root, work, ignore=shutil.ignore_patterns("__pycache__", ".git"))
            path = os.path.join(work, name)
            with open(path, encoding="utf-8") as fh:
                body = fh.read()
            mutated = fn(body)
            if mutated == body:
                print("FAIL %s: the edit changed nothing in %s" % (cell, name))
                failures += 1
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(mutated)
            got, _skips, _ = run_all(work, {"net": False, "census": False})
            owned = [f for f in got if f.startswith(cell + " ")]
            others = [f for f in got if not f.startswith(cell + " ") and not f.startswith("FILES")]
            if not owned:
                print("FAIL %s: %s mutated and the cell stayed silent (%d other findings)" % (cell, name, len(others)))
                failures += 1
                continue
            if needle.lower() not in " ".join(owned).lower():
                print("FAIL %s: findings do not name %r: %s" % (cell, needle, owned[0][:120]))
                failures += 1
                continue
            if cell != "FILES" and others:
                print("note %s: %d collateral finding(s) on the same edit" % (cell, len(others)))
            cells_hit.add(cell)
            print("ok   %s: %s refused - %s" % (cell, name, owned[0][:110]))
        missed = [c for c in CELLS if c not in {"PINS"} and c not in cells_hit]
        if missed:
            print("FAIL no mutant exercised %s" % ", ".join(missed))
            failures += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("SELFTEST %s: %d of %d edits refused, %d cells exercised, %d failures"
          % ("PASS" if failures == 0 else "FAIL", len(MUTANTS) - failures, len(MUTANTS), len(cells_hit), failures))
    return 1 if failures else 0


def manifest():
    print("cells=%d %s" % (len(CELLS), ",".join(CELLS)))
    print("mutants=%d" % len(MUTANTS))
    print("pinned=%d arxiv_fields=%d stems=%d word=%d"
          % (len(PINS), ARXIV["text_fields"], sum(len(v) for v in STEMS.values()), len(WORD)))
    for name in INVENTORY:
        print("file %s" % name)
    return 0


def cascade_readout(root, texts):
    """The `--cascade` readout: each rung's closed-form value and the two tables it is graded against."""
    estate = estate_cascade_rows(texts)
    readme = texts["README.md"]
    verif = texts["VERIFICATION.md"]
    print("rung  dim  closed form       value to 10 dp  estate ladder   README.md §7      verdict")
    for rung in LATTICE_ORDER:
        row = estate.get(rung) or {}
        cells = density_row(readme, "## 7. The lattice cascade", rung) or ["", "", "?", "", "", ""]
        vcells = density_row(verif, "## 5. The density arithmetic", rung) or ["", "", "", "", ""]
        printed = row.get("density", "-")
        if rung not in DENSITY_FORMS:
            print("%-5s %-3s %-17s %-13s %-15s %-15s ungraded: no closed form is named"
                  % (rung, row.get("dim", "-"), "none printed", "-", printed, cells[2]))
            continue
        value = DENSITY_FORMS[rung][1]()
        if printed.replace(".", "", 1).isdigit():
            dev = (float(printed) / value - 1) * 100
            state = "equal to the printed 4 dp" if printed == "%.4f" % value else "%+.2f %% from the theorem" % dev
        else:
            state = "printed value is not a number"
        print("%-5s %-3s %-17s %-13s %-15s %-15s %s"
              % (rung, row.get("dim", "-"), DENSITY_FORMS[rung][0], "%.10f" % value, printed, cells[2], state))
    return 0


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    ctx = {"net": False, "census": False, "estate_root": None, "json": None, "cascade": False}
    args = list(argv)
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--root":
            i += 1
            root = os.path.abspath(args[i])
        elif a == "--pins":
            i += 1
            ctx["estate_root"] = os.path.abspath(args[i])
        elif a == "--net":
            ctx["net"] = True
        elif a == "--census":
            ctx["census"] = True
            ctx["net"] = True
        elif a == "--json":
            i += 1
            ctx["json"] = args[i]
        elif a == "--cascade":
            ctx["cascade"] = True
        elif a == "--manifest":
            return manifest()
        elif a == "--selftest":
            return selftest(root)
        else:
            print("unknown argument %r" % a)
            return 2
        i += 1
    findings, skips, per_cell = run_all(root, ctx)
    for line in per_cell:
        print(line)
    if ctx.get("cascade"):
        cascade_readout(root, files_to_read(root))
    print("CELLS: %d" % len(CELLS))
    print("MUTANTS: %d" % len(MUTANTS))
    print("STEMS: %d over %d conditions" % (sum(len(v) for v in STEMS.values()), len(CONDITIONS)))
    for f in findings:
        print("FIND " + f)
    for s in skips:
        print("SKIP " + s)
    if ctx["json"]:
        with open(ctx["json"], "w", encoding="utf-8") as fh:
            json.dump({"cells": list(CELLS), "cell_lines": per_cell, "findings": findings, "skips": skips,
                       "mutants": len(MUTANTS), "files": ctx.get("inventory", []),
                       "quotes": ctx.get("quotes"), "dates": ctx.get("dates"),
                       "licence_sections": ctx.get("licence_sections"),
                       "stem_total": ctx.get("stem_total"), "boundary_hits": ctx.get("boundary_hits"),
                       "estate_status": ESTATE_STATUS, "cascade_printed": CASCADE_PRINTED,
                       "arxiv": ARXIV}, fh, indent=1, sort_keys=True)
    if findings:
        print("FAIL %d finding(s), %d named skip(s)" % (len(findings), len(skips)))
        return 1
    print("PASS 0 findings, %d named skip(s)" % len(skips))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
