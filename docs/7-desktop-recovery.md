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

## 166 · Inspect a title crop outside the page

Risk. An older ID can persist when drawing dimensions change.

Observation. The empty intersection clears the previous ID despite a supplied answer.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 167 · Compare partial and complete title crops

Risk. A fixed rectangle may intersect only a sliver of a valid page.

Observation. The renderer receives bounds capped at width 2100 and height 1550.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 168 · Check for stale identity after a rendering error

Risk. A nonempty clip can still fail during image creation.

Observation. A renderer exception discards the old value and returns no result.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 169 · Locate the empty-document guard

Risk. There may be no page zero to inspect.

Observation. The ID is cleared when reading the first page raises an exception.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 170 · Check the special treatment of O in drawing identifiers

Risk. An identifier can look numeric without using zero.

Observation. Letter O remains in the result. An alphabetic prefix causes rejection.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 171 · Check punctuation-only transcription against the letter rule

Risk. Excluding letters alone cannot prove an ID contains digits.

Observation. A pair of dashes is accepted while a whitespace response is rejected.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 172 · Compare separators under the fixed drawing format

Risk. An en dash can look like an ordinary hyphen in terminal output.

Observation. The typographic separator triggers the manual prompt even though all digits are present.

[D44](decisions.md#d44)

## 173 · Distinguish a valid automatic ID from a look-alike

Risk. The report of a second popup cannot establish that every successful response triggered it.

Observation. A four-digit prefix, ASCII hyphen and seven digits bypass the manual prompt.

[D44](decisions.md#d44)

## 174 · Check the strict manual submission path

Risk. A manual correction can itself violate the fixed pattern.

Observation. An invalid replacement produces an error and no save.

[D44](decisions.md#d44)

## 175 · Trace manual recovery after a recognition exception

Risk. A failed transcription request should leave a path for manual entry.

Observation. The strict handler catches a simulated exception and accepts a valid replacement.

[D44](decisions.md#d44)

## 176 · Compare the return-first handler with the strict drawing rule

Risk. The surviving open handler trusts the upstream result rather than matching the pattern again.

Observation. The same en-dash ID now reaches the writer without manual entry.

[D44](decisions.md#d44)

## 177 · Check title lookup with a full worksheet

Risk. An unnecessary request could be made after the last free column disappears.

Observation. The handler opens the document but returns before painting or requesting the ID.

[D42](decisions.md#d42)

## 178 · Compare the first repaint with title recognition

Risk. Blocking on recognition before painting can hide the selected drawing.

Observation. The display callback runs before the ID callback.

[D42](decisions.md#d42)

## 179 · Trace a single manual correction into the later writer

Risk. An unrecognized drawing needs a human decision.

Observation. The handler prompts once and forwards the entered nonempty label without the strict regex.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 180 · Inspect document state after canceling manual entry

Risk. Discarding the document would lose the operator’s review position.

Observation. Cancel shows an error, performs no save and retains the open PDF.

[D42](decisions.md#d42) · [D45](decisions.md#d45)

## 181 · Compare the extraction notification with a failed DWG save

Risk. A success dialog can follow a caught workbook error.

Observation. The real drawing writer reports its failed save while the caller still announces extraction.

[D42](decisions.md#d42)

## 182 · Check whitespace handling in manual entry

Risk. An untrimmed drawing label can fail a later comparison.

Observation. The submit callback trims the entry and destroys the temporary window.

[D43](decisions.md#d43)

## 183 · Compare the Cancel button with closing the entry window

Risk. The cancel callback explicitly clears the previous ID.

Observation. Clicking Cancel returns None even with a preexisting ID.

[D43](decisions.md#d43)

## 184 · Check stale state after window dismissal without a button

Risk. Closing the window does not run either button callback in this simulation.

Observation. When the wait returns directly the old ID remains visible to the caller.

[D43](decisions.md#d43)

## 185 · Check navigation intent while waiting for manual entry

Risk. Waiting for the window and grabbing input are different behaviors.

Observation. The later handler waits but never acquires a modal grab.

[D43](decisions.md#d43)

## 186 · Compare the earlier modal grab with the later popup

Risk. A modal grab can block the navigation needed to read the title block.

Observation. The earlier callback requests a grab before waiting and returns no ID on dismissal.

[D43](decisions.md#d43)
