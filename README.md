<p align="center">
  <img src="artwork/cover.jpg" alt="Cover of the Anamnesis Edition: The Philosophy of Plotinus, the Gifford Lectures at St. Andrews 1917–1918, by W. R. Inge" width="260">
</p>

<h1 align="center">The Philosophy of Plotinus</h1>

<p align="center">
  <em>by William Ralph Inge · the Gifford Lectures at St. Andrews, 1917–1918 · Longmans, Green and Co., London, 1918,
  in two volumes</em><br>
  An Anamnesis Edition for phones, e-readers and print
</p>

<p align="center">
  <a href="https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.epub"><b>Anamnesis Edition EPUB</b></a> ·
  <a href="https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.pdf"><b>Anamnesis Edition PDF</b></a> ·
  <a href="https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.mobi"><b>Kindle MOBI</b></a><br>
  Original book (PDF): <a href="https://archive.org/download/philosophyofplot01inge/philosophyofplot01inge.pdf">Volume I</a> ·
  <a href="https://archive.org/download/philosophyofplot02ingeuoft/philosophyofplot02ingeuoft.pdf">Volume II</a> ·
  <a href="https://github.com/djstout/philosophy-of-plotinus/releases">All releases</a>
</p>

---

*The Philosophy of Plotinus* is Dean Inge's Gifford Lectures, given at St. Andrews in the last years of the First
World War, and still the classic account in English of Plotinus and of Neoplatonism. Inge begins with the world of
the third century and Plotinus' forerunners, then follows Plotinus' own ascent: the World of Sense and Matter, the
Soul, the Spiritual World of Spirit and its objects, and the Absolute, the One beyond being. The last lectures turn to
the ethics, religion and aesthetics of a philosophy Inge held to be not a museum piece but a living way of the
spiritual life, which he defends against the scepticism and the war-weariness of his own day. This Anamnesis Edition
rebuilds both volumes from scans as one book, so you can read it comfortably on a phone or e-reader, or print it.

## Downloads

### The Anamnesis Edition

| File | Description |
|---|---|
| [**EPUB**](https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.epub) | For a phone, tablet or e-reader: Apple Books, KOReader, Kobo, Moon+ Reader, ReadEra, Thorium and others. This is the edition at its best: the notes pop up, and every page number in the indexes is a link. |
| [**PDF**](https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.pdf) | For a computer, or for printing: 555 pages at 6 × 9 inches, with every link working. |
| [**MOBI**](https://github.com/djstout/philosophy-of-plotinus/releases/latest/download/The.Philosophy.of.Plotinus.mobi) | For a Kindle: its web browser downloads this file straight to the Kindle (a Kindle's browser will not download an EPUB). It reads like the EPUB, with the same links and notes. |

### The original book

| File | Description |
|---|---|
| [**Volume I (PDF)**](https://archive.org/download/philosophyofplot01inge/philosophyofplot01inge.pdf) | The 1918 first edition, as scanned ([Internet Archive](https://archive.org/details/philosophyofplot01inge)). |
| [**Volume II (PDF)**](https://archive.org/download/philosophyofplot02ingeuoft/philosophyofplot02ingeuoft.pdf) | The 1918 first edition, as scanned ([Internet Archive](https://archive.org/details/philosophyofplot02ingeuoft)). |

Use them to check anything in this edition.

## Why this edition

The book is in the public domain, but it is not on Project Gutenberg, Standard Ebooks, Wikisource or Faded Page:
there are only scans of its two volumes with their raw OCR, which garbles every word of its Greek.

It is a book that leans on its apparatus. Nearly a thousand footnotes give the passages of the *Enneads* and of
Plotinus' predecessors and critics, often in Greek; each volume has its own Syllabus, setting out the argument of
every lecture, and its own index; and the Addenda at the end of Volume II add to passages in both volumes.

## What the edition adds

- **Both volumes in one book**, with every lecture and its side headings in the table of contents, each a link to
  its page.
- **The Syllabus of each volume**, Inge's summary of the argument of each lecture, in its place.
- **Notes that pop up.** All 999 footnotes, linked both ways and numbered through each lecture (the book numbers them
  afresh on each page). Each gives the page it is printed on.
- **The Greek, restored.** Every Greek word and quotation, garbled by all the readings, was set again from the scan as
  it is printed, unusual accents and breathings included, and checked against two further readings made for Greek.
- **The indexes, linked.** Both of them, read from the scan entry by entry; all 1,690 of their page numbers are links
  to their pages in that volume.
- **The Addenda, linked.** Each of the 26 additions is a link to the page it adds to.
- **The italics.** None of the readings keeps them. They were recovered by measuring the slant of every word on the
  scan and checked by eye.
- **The 1918 page numbers of both volumes.** Each original page is marked as its volume's index cites it, i.185 or
  ii.143, so "go to page" in your reader uses them.
- **A layout that adapts.** Your reader's font, size and day, sepia and dark modes are respected.

## How accurate is it?

No paid OCR was used. Each page was read several ways: the Internet Archive's OCR and Apple Vision of the volume's
own scan, and Apple Vision (with the Archive's OCR, where it has one) of two further copies of each volume printed
from the same plates. Where they differ, the reading most of them share was taken, and every place that did not
settle it was checked on the scan.

- The corrections live in [`scripts/proofreading.py`](scripts/proofreading.py), each checked against the scan:
  misreadings all the readings shared, the Greek, and the book's few obvious misprints. The misprints are listed in
  [`proofreading/book-errors.md`](proofreading/book-errors.md) with the words as printed. Inge's spellings
  (*connexion*, *civilisation*) are kept.
- Paragraphs and notes were laid out from the position of every printed line, and every note's mark was tied to its
  note and checked on the scan.
- The indexes were keyed from the scan entry by entry ([`proofreading/index.md`](proofreading/index.md)), and every
  page number is checked to be a page of its volume when the book is built.

A misreading that all the readings share can still slip through. Before you quote the book, check the scan: every
page is marked.

### Found a mistake?

[Open an issue](https://github.com/djstout/philosophy-of-plotinus/issues) with the page number, what the edition
says, and what the scan says. Corrections confirmed against the scan go into the next release.

## Building it yourself

Everything is built from the readings of the scans in `proofreading/readings/` and `original/`, which are never
edited. All corrections live in the scripts and the lists in `proofreading/`, so every change to the text can be
traced.

You'll need Python 3 and Pillow. The PDF needs [WeasyPrint](https://weasyprint.org), and checking needs
[EPUBCheck](https://www.w3.org/publishing/epubcheck/). Remaking the readings of the scans needs macOS (for Apple
Vision) and the scans' page images (see `scripts/read_scan.py`).

```sh
python3 scripts/layout.py        # the text laid out from the settled readings and the line geometry
python3 scripts/notes.py         # the footnotes, tied to their marks
python3 scripts/find_italics.py  # the italics, from the slant of each word, and the quotation marks
python3 scripts/build_epub.py    # the EPUB, in a few seconds
python3 scripts/check_epub.py    # XML errors, broken links and leftovers
python3 scripts/build_pdf.py     # the PDF (brew install weasyprint)
epubcheck "build/The Philosophy of Plotinus.epub"   # the official validator (brew install epubcheck)
```

### What's where

```
original/        the two scans, their OCR (the Internet Archive's hOCR) and page numbers; further copies in witnesses/
artwork/         the cover
scripts/
  read_scan.py         the Apple Vision reading of every page
  read_witnesses.py    Apple Vision's reading of the further copies
  reconcile.py         the readings compared and settled, word by word (settled.py: the places decided by eye)
  review_sheets.py     crops of the scan for the places the vote leaves open
  proofreading.py      every correction, checked against the scan
  text.py              the settled text with those corrections, which the other scripts read
  layout.py            paragraphs, headings, verse and notes, from the position of each line
  notes.py             ties each footnote to its mark
  read_slant.py        measures how much every word on the scan leans
  find_italics.py      turns that into the italics (italics_mark.py records each check); also sets the
                       quotation marks (quotes.py) and French accents (french.py)
  index_draft.py       reads two-column pages column by column
  crops.py             crops of the scan's pages, to settle a reading by eye
  build_epub.py        turns all that into the EPUB
  build_pdf.py         typesets the EPUB as a PDF
  check_epub.py        checks a build and counts known problems
  make_release.py      builds, checks and publishes a GitHub release
proofreading/    the readings, the settled text, the indexes as keyed from the scan, the italics, the book's own
                 mistakes, and the note on the text
docs/            the plan
build/           the EPUB (the PDF is attached to releases instead)
```

## Copyright and sources

**This edition is in the public domain in the United States**, where works published in 1918 have entered it.
W. R. Inge died in 1954, so it is also free wherever copyright lasts seventy years from the author's death.

The scans come from the Internet Archive, from copies in the University of Toronto's Robarts Library: Volume I
([philosophyofplot01inge](https://archive.org/details/philosophyofplot01inge)) and Volume II
([philosophyofplot02ingeuoft](https://archive.org/details/philosophyofplot02ingeuoft)). The further copies read
alongside them are listed in [`docs/plan.md`](docs/plan.md).
