# Drawing receipts


## 25 · Describe the ordering of boxes in a receipt

Risk. Coordinate order may differ from reading order.

Observation. The export follows input order and numbers boxes starting at one.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 26 · Measure what survives printable filtering

Risk. A component rating can contain symbols that disappear during export.

Observation. The degree sign is lost while the tab and newline survive.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 27 · Check the receipt after a second sheet

Risk. Two sheets can carry a shared drawing identifier.

Observation. The second export removes the first box and restarts numbering.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 28 · Trace a missing drawing label into the batch filename

Risk. A failed lookup can pool unrelated sheets under an implicit name.

Observation. The native parser returns None and the writer creates None.txt.

[D02](decisions.md#d02) · [D05](decisions.md#d05) · [D50](decisions.md#d50)

## 29 · Inspect a receipt after an interrupted box sequence

Risk. A partial output can look like a complete one after a writer fails.

Observation. An invalid second record leaves only the first box on disk.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 30 · Compare text-only and tuple-preserving exports

Risk. The image extractor formats a whole result tuple. Geometry can appear inside what looks like plain text.

Observation. The first variant writes the bounds. The arrangement variant unpacks and omits them.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 31 · Check both text writers against a non-ASCII part name

Risk. The two paths differ even with identical text and geometry.

Observation. Only the unfiltered arrangement writer preserves the Omega symbol.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 32 · Locate box coordinates in the combined table

Risk. Discarding the bounds loses the connection to a drawing region.

Observation. The spreadsheet reopens with sequential box numbers, content and tuple text.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 33 · Inspect the empty schema after a missed sheet

Risk. A valid workbook can mask the absence of detections.

Observation. The file has three headers and no data rows.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 34 · Compare the batch workbook with its text receipt

Risk. A reviewer needs to see if the text and workbook disagree about removed characters.

Observation. Both paths remove Ω and preserve the same multi-line payload.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 35 · Check for missing drawing identity in combined rows

Risk. Two different pages can produce identical local boxes.

Observation. The sheet distinguishes the rows by number only and carries no drawing key.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 36 · Compare character cleanup in the two spreadsheet paths

Risk. An alphanumeric filter can concatenate two component lines.

Observation. The alternate cleaner preserves accented letters and removes the separator.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 37 · Trace drawing identity through the alternate table

Risk. The two-column export preserves DWG identity while dropping bounding boxes.

Observation. One synthetic page yields its drawing code and flattened text in distinct cells.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 38 · Measure which drawing extensions enter a folder run

Risk. Case-sensitive suffix checks can omit valid drawings.

Observation. An uppercase PDF is skipped before the file reader opens it.

[D02](decisions.md#d02) · [D06](decisions.md#d06) · [D50](decisions.md#d50)

## 39 · Compare a missing ID in workbook and receipt outputs

Risk. A blank cell is easy to misinterpret as a valid drawing group.

Observation. The alternate table records a blank ID alongside a detected callout.

[D02](decisions.md#d02) · [D05](decisions.md#d05) · [D50](decisions.md#d50)

## 40 · Show how successive selections share a receipt

Risk. Without drawing context a second selection might erase the first.

Observation. Both lines share one file and a blank line separates submissions.

[D10](decisions.md#d10) · [D15](decisions.md#d15)

## 41 · Compare receipt filenames across drawings

Risk. An operator can change drawings and later return to the first one.

Observation. The second drawing receives its own text while the first appends in order.

[D15](decisions.md#d15) · [D16](decisions.md#d16) · [D21](decisions.md#d21)

## 42 · Locate fallback text after an unidentified drawing

Risk. The unnamed path reuses a previous receipt convention.

Observation. A missing drawing ID appends to the shared file without clearing older records.

[D10](decisions.md#d10) · [D15](decisions.md#d15) · [D16](decisions.md#d16)

## 43 · Detect when a drawing name equals the default receipt stem

Risk. A named drawing can share its destination with unassigned results.

Observation. Both writes use the same file despite different drawing contexts.

[D10](decisions.md#d10) · [D15](decisions.md#d15) · [D16](decisions.md#d16)

## 44 · Show why blank lines cannot count selections reliably

Risk. One model response may contain internal paragraph breaks.

Observation. One multi-paragraph response produces bytes identical to two separate responses.

[D15](decisions.md#d15) · [D16](decisions.md#d16)

## 45 · Record duplicate selections after an operator retry

Risk. A receipt has no identity for an individual request.

Observation. Two identical submissions produce two occurrences of the same part.

[D15](decisions.md#d15) · [D16](decisions.md#d16)

## 46 · Document the single-row import of a receipt

Risk. Splitting a response before export changes which fields stay together.

Observation. The first row preserves the drawing, complete text, date and optional data.

[D18](decisions.md#d18)

## 47 · Inspect a whitespace-based receipt import

Risk. Part descriptions and ratings can become separate columns.

Observation. P1 and its parenthesized label occupy different cells.

[D19](decisions.md#d19)

## 48 · Compare blank-line column breaks with token splitting

Risk. The receipt separator now controls column placement.

Observation. A multiword rating stays intact while the next block moves to C2.

[D20](decisions.md#d20)

## 49 · Track an October drawing label across a receipt reimport

Risk. Reading the full receipt on every update duplicates prior columns.

Observation. A1 carries the drawing label and P1 appears in both B2 and C2.

[D21](decisions.md#d21)
