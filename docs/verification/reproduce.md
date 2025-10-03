# Reproduce the drawing checks

Start in a fresh copy of the repository with the [README dependencies](../../README.md) installed. Use the generated files below. Existing output directories stop the export.

## Compare native text and local OCR

```sh
python demo.py samples
python takeoff.py samples/native.pdf native-result
python takeoff.py samples/scan.pdf scan-result
python -m unittest test_takeoff.Workflow.test_scan_matches_searchable test_takeoff.Workflow.test_beyond_z
```

Compare the [recorded readings](../evidence/native-vs-scan.md) with the reopened values below. If the lists disagree, compare page, drawing and part order before investigating Excel.

## Exercise a partially filled master

```python
from pathlib import Path
from subprocess import run
from sys import executable
from openpyxl import Workbook, load_workbook

def cells(folder, addresses):
    book = load_workbook(Path(folder) / "takeoff.xlsx")
    try:
        return [book.worksheets[0][key].value for key in addresses.split()]
    finally:
        book.close()

assert Path("native-result/selections.json").read_bytes() == Path("scan-result/selections.json").read_bytes()
for folder in ("native-result", "scan-result"):
    assert cells(folder, "E3 E5 E6 E8 F8 G3 G8 H3 H6 H9") == [
        "GRID-1", "P27", 27, 2, 1, "GRID-2", 2, "GRID-2", 38, 1
    ]

master = Path("example-master.xlsx")
book = Workbook()
for key, value in {"B8": "CLAMP", "B9": "FUSE", "E5": "RESERVED", "F8": 3}.items():
    book.active[key] = value
with master.open("xb") as output:
    book.save(output)
before = master.read_bytes()
run([executable, "takeoff.py", "samples/scan.pdf", "master-result", "--master", master], check=True)
assert before == master.read_bytes()
assert cells("master-result", "E5 F3 F5 F6 F8 F297 G9 H3 I9") == [
    "RESERVED", "GRID-1", "P27", 27, 5, "SLEEVE", 1, "GRID-2", 1
]
```

Run the Python block with assertions enabled. See [the expected master output](../evidence/master-workbook.md) for the significance of each value.

## Check a manual edit

Run `python takeoff.py samples/native.pdf browser-result --review`. Zoom in once. Drag from the lower right of the first P27 box to its upper left. Replace the reading with four lines.

```text
P08
CLAMP
CLAMP
CLAMP
```

Advance to page two, choose **Find boxes on page** and export the three selections. Close the session with Ctrl-C. Compare the saved cells with the [browser observation](../evidence/browser-review.md). Stop if the displayed selection count or drawing IDs differ.
