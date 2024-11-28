# Desktop recovery


## 157 · Trace first launch without a bundled template

Risk. A clean installation may be missing the file used to create a new workbook.

Observation. The missing template raises a dialog, stops the root and creates no file.

[D41](decisions.md#d41)

## 158 · Check that copying a synthetic master leaves it intact

Risk. A template and the selected output must stay independent.

Observation. Changing the copy leaves the template value and its file bytes intact.

[D41](decisions.md#d41)

## 159 · Check control flow after canceling new workbook creation

Risk. Calling quit alone does not return from the handler.

Observation. With an empty destination and a missing template the handler reports two errors.

[D41](decisions.md#d41)

## 160 · Check startup with a valid saved workbook

Risk. The application stores the previous path outside the sheet.

Observation. Accepting a valid stored path bypasses file selection entirely.

[D41](decisions.md#d41)

## 161 · Trace recovery from a stale workbook reference

Risk. A saved path can outlive the workbook it refers to.

Observation. Only the existing-file question is asked and the replacement path is written.

[D41](decisions.md#d41)

## 162 · Follow the new-file path after declining a recent workbook

Risk. Declining a recent file and choosing a new one require two decisions.

Observation. The new-file handler runs once and the previous pointer remains until creation succeeds.

[D41](decisions.md#d41)

## 163 · Check cancellation during workbook selection

Risk. A user can close the second dialog without a selection.

Observation. The handler signals an error and quits without writing a recent-file pointer.

[D41](decisions.md#d41)

## 164 · Check a workbook removed after selection

Risk. A path may disappear between the picker and load.

Observation. The file loader raises FileNotFoundError instead of constructing a new register.

[D41](decisions.md#d41)

## 165 · Separate invalid workbook contents from a missing path

Risk. Existence checks alone cannot establish a usable workbook.

Observation. A present but unreadable XLSX raises BadZipFile.

[D41](decisions.md#d41)
