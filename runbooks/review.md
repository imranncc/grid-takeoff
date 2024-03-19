# Recover a stopped takeoff

1. Keep the input PDF and workbook unchanged. Use a new output folder. Check that its parent exists and is writable.
2. If a label is missing or ambiguous, supply a page-specific ID. For a page with mixed imagery, select only the relevant regions. If local OCR fails, verify English data with `tesseract --list-langs` or switch to manual entry.
3. For a bad heading, remove prose and split combined boxes. Keep the original part spelling until a person has checked it. Verify column B, the next header slot and the first review row in a copy of the master.
4. If export fails, check permissions and the workbook layout. A temporary bundle is discarded on failure. After success compare the reopened cells, receipts and JSON. Never merge a retry into an existing output folder.
5. Stop on missing pages, uncertain quantities, unknown duplicate entries, a damaged workbook or confidential inputs without clearance. Close the local session with Ctrl-C. Do not share its address or output.

The tool makes no external model request. Local browser review requires a working loopback connection. Keep browser extensions and untrusted workbooks out of a sensitive review.
