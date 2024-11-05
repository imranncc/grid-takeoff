# Page scope


## 99 · Inspect a selected-image request without sending it

Risk. Sending a text description alone omits the pixels.

Observation. The saved request puts an instruction and an inline PNG image in separate typed parts.

[D08](decisions.md#d08) · [D09](decisions.md#d09)

## 100 · Check the original response reader against object replies

Risk. The earliest caller expects nested mappings.

Observation. A dictionary yields stripped text and an attribute-based reply raises TypeError.

[D08](decisions.md#d08) · [D09](decisions.md#d09)

## 101 · Compare the later attribute-based reply reader

Risk. An SDK shape change can look like an extraction failure.

Observation. An object reply now succeeds while the earlier mapping fails.

[D09](decisions.md#d09) · [D13](decisions.md#d13) · [D21](decisions.md#d21)

## 102 · Distinguish a missing completion from an empty string

Risk. A missing candidate never reaches text trimming.

Observation. An empty list raises IndexError while whitespace alone returns an empty string.

[D09](decisions.md#d09) · [D13](decisions.md#d13)

## 103 · Trace commentary and markup into the receipt

Risk. Leading narrative can become a false box header.

Observation. Outer whitespace is stripped while the preface and emphasis remain.

[D09](decisions.md#d09) · [D13](decisions.md#d13)

## 104 · Check whether response handling normalizes O and zero

Risk. Prompt instructions can be mistaken for deterministic normalization.

Observation. The reply reader retains both spellings exactly.

[D09](decisions.md#d09) · [D13](decisions.md#d13) · [D23](decisions.md#d23)

## 105 · Verify selection order in a multi-box example

Risk. Losing the order between the prompt and the image list mislabels receipts.

Observation. Two PNG payloads decode back to the original colors in the same order.

[D32](decisions.md#d32)

## 106 · Check assembly with an empty selection list

Risk. A zero-image prompt can still produce plausible text from a model.

Observation. With no images the handler returns before encoding.

[D32](decisions.md#d32)

## 107 · Compare repeated crops with the declared box count

Risk. Two identical selections must remain distinguishable by their positions.

Observation. The prompt contains two numbered image markers and two inline PNGs.

[D32](decisions.md#d32) · [D35](decisions.md#d35)

## 108 · Follow a zero-size crop into multi-image submission

Risk. A bad second crop can prevent sending the good first one.

Observation. Encoding fails before any prompt is returned and both images remain staged.

[D32](decisions.md#d32)

## 109 · Contrast Markdown image text with typed vision parts

Risk. A Markdown string and a typed image part take different routes through a caller.

Observation. The multi-box variant passes its user content as a single string.

[D32](decisions.md#d32) · [D35](decisions.md#d35)

## 110 · Compare batch Save As with append-only drawing receipts

Risk. The multi-box save path can replace an existing text file.

Observation. A supplied path contains only the latest response after two saves.

[D32](decisions.md#d32)

## 111 · Inspect the output after Save As cancellation

Risk. A canceled batch result should not fall back to an unrelated drawing file.

Observation. The handler writes nothing and reports no success.

[D32](decisions.md#d32)

## 112 · Trace page coverage in the Poppler example

Risk. The desktop selection path always uses the first page.

Observation. The full-page conversion returns two bitmaps with different orientations.

[D33](decisions.md#d33) · [D34](decisions.md#d34)

## 113 · Compare the 300 DPI experiment with default rasterization

Risk. A larger page image increases input size before any recognition.

Observation. The same 72 point square grows from 40,000 to 90,000 pixels.

[D33](decisions.md#d33) · [D36](decisions.md#d36)

## 114 · Identify JPEG encoding in an inline image

Risk. A label indicating PNG can hide a JPEG conversion.

Observation. The MIME prefix and decoded format both identify JPEG.

[D33](decisions.md#d33) · [D36](decisions.md#d36)

## 115 · Check sample fidelity in a PNG round trip

Risk. A page recoded as JPEG would change small colored strokes.

Observation. The PNG URI preserves the source page samples, including the neighboring label.

[D33](decisions.md#d33) · [D36](decisions.md#d36)

## 116 · Compare thin colored strokes after JPEG and PNG conversion

Risk. A format change may disturb fine edges even when the image dimensions agree.

Observation. The alternating red and blue marks change only on the JPEG path.

[D33](decisions.md#d33) · [D36](decisions.md#d36)

## 117 · Check transparency support before encoding a full page

Risk. JPEG conversion can fail on a transparent raster before the request is assembled.

Observation. The PNG round trip retains alpha and the JPEG routine raises OSError.

[D33](decisions.md#d33) · [D36](decisions.md#d36)

## 118 · Inspect the hosted-image prototype at the client boundary

Risk. A reference requires a separate image retrieval step.

Observation. The mock receives a reference object and a 300-token output cap without uploading anything.

[D34](decisions.md#d34) · [D35](decisions.md#d35)

## 119 · Compare the inline page variant with a hosted reference

Risk. An inline URI can be passed as text even when it contains encoded image bytes.

Observation. The second variant places the string directly in the user message and keeps the 300-token cap.

[D34](decisions.md#d34) · [D35](decisions.md#d35)

## 120 · Separate response length from page input size

Risk. Raising the response cap does not change how page pixels reach the caller.

Observation. The standalone path retains the same user string at an 8000-token output cap.

[D33](decisions.md#d33) · [D35](decisions.md#d35)

## 121 · Check page-by-page submission and output routing

Risk. A console result can be mistaken for a persisted receipt.

Observation. The local mock sees both pages in order. The handler returns no file or aggregate result.

[D35](decisions.md#d35) · [D36](decisions.md#d36)

## 122 · Locate the stop point when a middle page fails

Risk. A page loop can drop every result after a failed request.

Observation. A second-page exception stops the loop before the third image is processed.

[D35](decisions.md#d35) · [D36](decisions.md#d36)
