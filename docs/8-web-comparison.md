# Web comparison


## 187 · Contrast a successful summary with a compact saved register

Risk. The in-memory result can hide a spreadsheet range that excludes new cells.

Observation. The count is two and the original B8 survives. E5 and E8 disappear from the exported buffer.

[D46](decisions.md#d46) · [D50](decisions.md#d50)

## 188 · Compare the download buffer with a file save

Risk. Only one serialization method might lose the header.

Observation. Both paths omit E5 when the worksheet range ends at B9.

[D46](decisions.md#d46) · [D50](decisions.md#d50)

## 189 · Check a template that already contains the target cells

Risk. A large used range alone cannot describe the cell types present.

Observation. Existing typed placeholders at E5 and E8 retain the updated values after export.

[D46](decisions.md#d46) · [D50](decisions.md#d50)

## 190 · Compare counted data with the live preview on sparse rows

Risk. The state reader starts scanning occupied cells at column A.

Observation. F8 is present in memory but missing from the preview when A8 is empty.

[D46](decisions.md#d46) · [D50](decisions.md#d50)

## 191 · Locate the preview cutoff on a long master

Risk. A master can extend past the rows returned to the viewer.

Observation. The processor knows B81 while row 81 stays outside the state snapshot.

[D46](decisions.md#d46) · [D50](decisions.md#d50)

## 192 · Check whether an external map edit changes matching

Risk. A caller may retain and modify the returned lookup table.

Observation. Mutating the copy does not redirect a count away from row eight.

[D46](decisions.md#d46)

## 193 · Compare a web refresh with an external workbook edit

Risk. The web helper rebuilds from memory while the desktop handler rereads the file.

Observation. A change saved through another workbook never enters the existing web map.

[D31](decisions.md#d31) · [D46](decisions.md#d46)

## 194 · Compare padded master IDs with trimmed response text

Risk. The web index keeps whitespace even when the incoming lines are trimmed.

Observation. A padded master key rejects an otherwise identical line.

[D46](decisions.md#d46)

## 195 · Compare the web unit pattern with desktop prefix matching

Risk. The end anchor excludes codes accepted by the desktop variant.

Observation. An exact master entry with three trailing letters still goes to rejections.

[D23](decisions.md#d23) · [D46](decisions.md#d46)

## 196 · Compare the letter O and a trailing zero on the web

Risk. Similar-looking codes diverge before master lookup.

Observation. O matches the suffix rule and the fourth digit fails it.

[D23](decisions.md#d23) · [D46](decisions.md#d46)

## 197 · Trace empty lines through the web processor

Risk. Blank lines can shift desktop rejections while a web summary still includes them in its input length.

Observation. The blank line counts toward length but consumes no rejection cell.

[D46](decisions.md#d46)

## 198 · Check invalid responses before reserving a header column

Risk. A malformed first submission should not shift the next batch.

Observation. Both a missing second line and an empty header throw before E5 is occupied.

[D46](decisions.md#d46)

## 199 · Check a nonnumeric count on the web

Risk. A text placeholder can turn arithmetic into an invalid number.

Observation. The summary contains NaN and JSON serialization turns it into null.

[D46](decisions.md#d46)

## 200 · Trace the first drawing ID on a sparse third row

Risk. An empty A3 makes the last-used calculation restart before column C.

Observation. The next DWG replaces the previous value at C3 even after two writes.

[D46](decisions.md#d46)

## 201 · Compare numeric zero with the desktop free-slot rule

Risk. A falsy header may be treated as unused even though it contains a value.

Observation. The web finder reuses E5 when it contains zero.

[D46](decisions.md#d46)

## 202 · Map the viewer fields to the route contract

Risk. The viewer sends image and prompt while the route validator expects imageBase64 and projectId.

Observation. A synthetic viewer request fails at the first field check before any provider call.

[D47](decisions.md#d47) · [D49](decisions.md#d49)

## 203 · Compare project identifiers in the route and body

Risk. The route extracts a project parameter after validating a separate body field.

Observation. A valid route parameter alone cannot satisfy the body validator.

[D47](decisions.md#d47) · [D49](decisions.md#d49)

## 204 · Distinguish drawing-ID input from selection input

Risk. Two handlers expect different image field names.

Observation. A DWG request with the ordinary image field fails. The drawing-specific field passes.

[D47](decisions.md#d47)

## 205 · Compare the image validator with the viewer data URI split

Risk. One helper expects an image prefix while the viewer removes it.

Observation. The original synthetic data URI passes the helper and the viewer payload fails it.

[D47](decisions.md#d47)

## 206 · Trace blank lines through the route before the writer

Risk. Direct processor input and routed input have different line counts.

Observation. An interior blank disappears but the retained lines keep their spaces and carriage returns.

[D47](decisions.md#d47)

## 207 · Check pointer stability across web scale changes

Risk. A scale change without a matching offset moves the point under the cursor.

Observation. The same document coordinate maps back to the cursor after one wheel event.

[D48](decisions.md#d48)

## 208 · Measure the web wheel limits against desktop overshoot

Risk. The browser uses a clamp after multiplication.

Observation. The two extremes stop at 0.1 and 5 including repeated wheel motion.

[D48](decisions.md#d48)

## 209 · Compare web selection coordinates before and after ordering

Risk. Dragging to the upper left can invert a crop.

Observation. The browser returns a positive rectangle with its origin at the lower coordinate pair.

[D48](decisions.md#d48)

## 210 · Trace source pixels through the browser crop operation

Risk. The canvas handler subtracts panning offsets without applying an explicit scale conversion.

Observation. The capture uses the translated origin and retains the selected width and height.

[D48](decisions.md#d48)

## 211 · Compare the server success envelope with the viewer reader

Risk. The route returns ok and a processed summary. The viewer checks success and expects text.

Observation. The server-shaped response never enters the display branch. Replacing only the flag still leaves text missing.

[D49](decisions.md#d49)

## 212 · Trace title search growth from the lower right

Risk. Expanding around the center would change the corner anchor.

Observation. A doubled crop keeps the bottom right fixed and clamps its upper left at zero.

[D47](decisions.md#d47)

## 213 · Check expansion beyond the page dimensions

Risk. Clamping each coordinate alone can still leave an inverted rectangle.

Observation. The supplied off-page fixture yields a left edge beyond its right edge.

[D47](decisions.md#d47)

## 214 · Compare DWG candidates by nearby hints and format

Risk. A neighboring drawing label can resolve two otherwise identical scores.

Observation. A nearby DWG hint adds two points and repeated regex hits collapse into one entry.

[D47](decisions.md#d47)

## 215 · Locate the hint used for a repeated title candidate

Risk. Using the first string position for every match hides a later occurrence beside a label.

Observation. The repeated candidate keeps the unhinted score even beside its second occurrence.

[D47](decisions.md#d47)

## 216 · Check rejection of a weak title candidate

Risk. A numeric string can satisfy the matcher without a label or separator.

Observation. A bare six-digit candidate scores one and falls below the acceptance threshold.

[D47](decisions.md#d47)

## 217 · Check termination on a first-region hit

Risk. Continuing after a valid match would issue unnecessary requests.

Observation. One successful attempt returns the base strategy with a single crop.

[D47](decisions.md#d47)

## 218 · Follow failed base detection into the expanded rectangle

Risk. A larger crop must retain the identifying corner.

Observation. The first expansion starts at x 55 and the second is never requested.

[D47](decisions.md#d47)

## 219 · Inspect the last-resort title quadrant

Risk. A width or height percentage applied to the wrong axis changes which context is read.

Observation. After two expansions the last crop spans the right quarter and bottom half.

[D47](decisions.md#d47)

## 220 · Check the end of an unsuccessful title search

Risk. A missed identifier should not inherit a previous confidence score.

Observation. All four attempts finish with null on the supplied configuration.

[D47](decisions.md#d47)
