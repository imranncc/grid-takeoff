# Native text


## 1 · Locate the two edges of a rectangular callout

Risk. A thick stroke can yield nested contours and duplicate a quantity.

Observation. The outer and inner rectangles are distinct proposals on the same sheet.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 2 · Distinguish empty pages from dark page backgrounds

Risk. Uniform ink and a blank sheet have opposite brightness but no internal transitions.

Observation. Both give zero contours. A black inset on white produces one.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 3 · Measure the gray cutoff on faint lines

Risk. Faint callouts can disappear before text is examined.

Observation. At 199 the inset survives. At 200 the same geometry is absent.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 4 · Check proposals when a border runs off the sheet

Risk. A contour touching the page edge is open. Treating it as a closed callout hides missing information.

Observation. The clipped rectangle reaches x zero and has no inferred left margin.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 5 · Show how a feeder line joins separate dark regions

Risk. Two diagrams can share ink through a connecting line.

Observation. Adding the connector merges the two proposals into a single span.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 6 · Expose the detector’s three-channel input assumption

Risk. An alpha pixmap changes byte alignment even when the sheet appears identical.

Observation. A transparent blank pixmap acquires different proposals than a white RGB page.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D03](decisions.md#d03)

## 7 · Isolate the selected box on a searchable page

Risk. A whole-page read includes an unrelated unit beside the transformer.

Observation. The known clip yields two occurrences of 12-345A and excludes 12-345B.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D04](decisions.md#d04)

## 8 · Separate pole legends from numbered callouts

Risk. A legend may mention a real pole number while still being outside the register.

Observation. POLE text is excluded even when it contains a valid P token. A numbered box survives.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D04](decisions.md#d04)

## 9 · Check whether the length gate drops a short valid label

Risk. A compact box may contain a legitimate identifier and little else.

Observation. Only the 21-character version passes after stripping whitespace.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 10 · Probe identifier boundaries beside revision suffixes

Risk. A revision letter can be mistaken for part of a pole number.

Observation. The regex accepts a parenthesis after the digits and rejects an attached letter or underscore.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 11 · Locate the pole token within a multi-line annotation

Risk. The prefix and number checks operate on different portions of the text.

Observation. A PLAN heading followed by P21 passes. A NOTE heading with the same token fails.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 12 · Trace the loss of parts on metadata lines

Risk. Substring filtering can drop a unit along with its field name.

Observation. DETAILS, NUMBER and NAME lines vanish while an ordinary unit remains.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 13 · Test annotation case against the literal exclusions

Risk. Optical output can change case. The native filter also treats mixed-case fields differently.

Observation. A lowercase pole fails while mixed-case Name text remains inside an accepted box.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 14 · Compare eligibility before and after metadata removal

Risk. The length guard runs before line removal. A remaining short label can look inconsistent.

Observation. A long annotation reduced to P19 survives while P19 alone fails.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 15 · Explain duplicate native reads from a single border

Risk. Two nested proposals can read the same text. Counting each result separately overstates quantity.

Observation. One outline with one inscription returns that inscription twice.

[D02](decisions.md#d02) · [D03](decisions.md#d03)

## 16 · Compare searchable and flattened copies of the same box

Risk. A rendered scan retains ink while losing selectable characters.

Observation. The raster copy still has contours but returns no native matches.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 17 · Test rotated page coordinates against native clipping

Risk. Rendered positions rotate with a page while native clips expect unrotated coordinates.

Observation. A valid off-center callout is missed after a quarter turn.

[D02](decisions.md#d02) · [D03](decisions.md#d03)

## 18 · Measure whether pixel proposals stay valid at double DPI

Risk. Scaling a proposed pixel box without mapping back to points changes the text clip.

Observation. A doubled proposal misses the text that its original page-point box captures.

[D02](decisions.md#d02) · [D03](decisions.md#d03)

## 19 · Distinguish drawing labels from callout text

Risk. A bare number in a parts list can resemble a drawing reference.

Observation. The labeled identifier retains leading zeros. An unlabeled identifier returns no match.

[D02](decisions.md#d02) · [D05](decisions.md#d05)

## 20 · Determine which drawing label wins on a revision sheet

Risk. The function description implies a corner lookup. A page-wide search can select a superseded reference.

Observation. The first inserted identifier wins even with a second identifier near the bottom right.

[D02](decisions.md#d02) · [D05](decisions.md#d05)

## 21 · Compare wrapped DWG labels with typographic dashes

Risk. A line break between fields and a dash substitution have different consequences.

Observation. Whitespace across lines is tolerated. An en dash does not match the ASCII separator.

[D02](decisions.md#d02) · [D05](decisions.md#d05)

## 22 · Trace eligible regions across multiple pages

Risk. The earlier file-oriented extractor returns one sequence without page identifiers.

Observation. Two matching sheets appear in page order with identical bounding boxes.

[D02](decisions.md#d02) · [D04](decisions.md#d04)

## 23 · Compare visual order with the PDF text stream

Risk. A visually higher label may have been inserted after its components.

Observation. Two identical layouts differ in eligibility when their insertion order changes.

[D01](decisions.md#d01) · [D02](decisions.md#d02) · [D04](decisions.md#d04)

## 24 · Check a callout drawn only in the annotation layer

Risk. A free-text annotation can enter a text extraction even if a viewer suppresses annotation rendering.

Observation. The rendered samples differ with annotation visibility and native text still includes P12.

[D02](decisions.md#d02) · [D04](decisions.md#d04)
