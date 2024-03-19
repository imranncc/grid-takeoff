# From a rectangle to a quantity

A takeoff is a list of parts and quantities associated with a drawing. A rectangle is only a proposal for where to look. Two edges can surround one item, two nearby labels can share a crop and two drawings can reuse the same coordinates.

## Where information can disappear

| Boundary | What to retain | Counterexample |
| --- | --- | --- |
| Sheet to region | Page, coordinate units and selection order | A pixel rectangle used as page points moves when resolution changes. |
| Region to text | Selection identity and the unmodified reading | A readable sentence can make a bad lookup key. |
| Text to receipt | Drawing, block boundaries and repeat policy | Importing a growing text file twice counts the oldest block twice. |
| Receipt to register | Pole, part, quantity and destination | A presence flag maps one and two occurrences to the same value. |
| Register to review | Reopened values and cell types | A success message can describe an in-memory count that never reached the file. |

## Walk through a fictional discrepancy

Sheet A has one box at pole 7 with two clamps. Sheet B has an identical box at pole 7 with one clamp. The pair of quantities should be (2, 1). A flag yields (1, 1). Dropping the drawing key yields a single count of 3. Summing the exported cells can detect the first defect while overlooking the second.

Inspect the drawing key before comparing counts. If both keys survive, compare the individual receipt blocks, then the saved cells. If the saved cells agree and the viewer disagrees, inspect the response structure before changing recognition settings.

The alternatives in these guides were explored separately. The table is a way to review their boundaries, without assuming a single implementation connected all of them.

## Working pipeline

The command line and local review page share the parser and writer. PyMuPDF returns vector bounds and text in page coordinates. Selection converts displayed bounds through the inverse rotation. On scans, OpenCV identifies rectangular contours and merges nearby edges. Tesseract reads a cropped image. Processing stays local, at the cost of varying recognition quality and a separate OCR installation.

Automatic processing stops on a rejected proposal. Browser review lets the operator retain, edit or remove each selection. The loopback endpoint serves one preselected file and writes to one predetermined destination. It accepts no uploaded paths. The session expires when the process ends.

A workbook, per-drawing receipts and a JSON selection list are assembled in a temporary sibling directory. The writer reopens the headers before moving the directory into place. Tests independently reopen quantities and unknown lines. Header verification alone cannot certify part counts.
