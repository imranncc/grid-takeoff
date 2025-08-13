# Grid Takeoff

The source is published for viewing. No licence to use, modify or distribute it is granted without the author's written permission.

Turn boxed pole annotations on an electrical drawing into a counted Excel register. Read searchable PDF text directly or run Tesseract locally on a scan. Review a crop, correct a reading and keep the drawing ID beside each quantity.

## Run a two-sheet example

Use Python 3 with the pinned dependencies and Tesseract 5 with English data on PATH. Native text mode works without Tesseract. From this directory run the following in a new workspace.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python demo.py samples
python takeoff.py samples/native.pdf native-result
python takeoff.py samples/scan.pdf scan-result
python takeoff.py samples/native.pdf reviewed-result --review
```

Open either automatic result’s `takeoff.xlsx`. Columns E through H represent four selections. E3 reads GRID-1, E5 reads P27, E6 contains the number 27 and E8 counts two clamps. G3 changes to GRID-2. Compare the two text receipts and `selections.json` with the drawing. An existing output folder stops the run.

## Review a drawing

Use **Find boxes on page** or zoom and drag around a single callout. Choose a reading method before dragging. Type manually if recognition fails. Enter a drawing ID for each selected page, then correct the entries in the sidebar. Export saves all listed boxes in selection order. Close the session with Ctrl-C in the terminal. The browser connects only to a local session. Keep its address private.

For a reproducible single selection, supply a one-based page number and two opposite corners in displayed PDF points from the upper left.

```sh
python takeoff.py samples/native.pdf one-result --box 2=30,85,270,300 --id 2=TEST-2
```

Repeat `--box` to select more regions. Pages without explicit boxes are skipped when this option is used. Use `--mode native` to suppress OCR or `--mode ocr` to force it. Automatic mode prefers vector rectangles and selectable text. For mixed pages, overlapping boxes, rotated scans, missing IDs or large sheets, inspect every reading manually. An undetected box can silently reduce a quantity.

## Workbook rules

Supply `--master path/to/master.xlsx` for a trusted, plain XLSX copy. The first worksheet uses component names in B8 through B296. Each selection takes the next empty row-5 header from E. Row 3 carries the drawing, row 6 holds the numeric pole ID and unmatched lines start at row 297. Names match exactly after trimming. Repeated lines increment counts. Repeating a selection creates another column. Without a master, the tool creates a sorted list of observed names. That list cannot detect misspellings.

A reading starts with a pole such as P007 or POLE 7, followed by one component per line. A quantity written inline is part of the name. Review prose, ambiguous letters and digits, and materials split across lines. Keep complex workbooks, macros and untrusted files out of this workflow.

## Verify

Run `python -B -m unittest -v` for the application suite and `python -B check.py -v` for the small examples and guide links. See the [architecture](docs/architecture.md) and [recovery guide](runbooks/review.md). The examples demonstrate controlled inputs. Field accuracy and commercial estimates require independent checking.

## Design comparisons

The numbered cases below describe alternative behaviors and known failure modes. Some disagree with this implementation. Each [decision note](docs/decisions.md) distinguishes the source day from the day of the analysis.


1. [Native text](docs/1-native-text.md)
2. [Drawing receipts](docs/2-drawing-receipts.md)
3. [Image preparation](docs/3-image-preparation.md)
4. [Operator selection](docs/4-operator-selection.md)
5. [Page scope](docs/5-page-scope.md)
6. [Workbook](docs/6-workbook.md)
7. [Desktop recovery](docs/7-desktop-recovery.md)
8. [Web comparison](docs/8-web-comparison.md)
