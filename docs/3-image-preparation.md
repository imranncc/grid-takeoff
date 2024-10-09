# Image preparation


## 50 · Check grayscale conversion before recognition

Risk. Converting to one channel can erase color distinctions.

Observation. Red and blue of equal intensity produce different luminance after enhancement.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 51 · Measure the spread of two low-contrast labels

Risk. Grayscale alone would preserve the original interval.

Observation. The two input values 90 and 150 move to 60 and 180.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 52 · Find where contrast clips distinguishable pixels

Risk. Increasing contrast can collapse two distinct bright labels.

Observation. Two highlight levels both become white after enhancement.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 53 · Compare one gray under two background tones

Risk. Contrast is relative to the image mean. Identical ink can change when the crop changes.

Observation. The same center gray is brighter against black than against white.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 54 · Separate the sharpening effect from the contrast adjustment

Risk. The two-pixel test cannot exercise an interior filter kernel.

Observation. An interior dark pixel darkens more than contrast alone predicts.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 55 · Trace where unreadable image data stops recognition

Risk. A decode failure differs from an empty transcription.

Observation. Pillow raises its image identification error on a truncated payload.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 56 · Measure the raster expansion before document recognition

Risk. The older path sends a thresholded image rather than the original pixels.

Observation. A two-by-three RGB selection expands to eight by twelve with three channels.

[D07](decisions.md#d07)

## 57 · Determine which gray strokes become paper white

Risk. Masking low saturation can remove faint conductor lines.

Observation. Gray 99 stays dark and 100 becomes 255.

[D07](decisions.md#d07)

## 58 · Compare RGB inputs under the BGR conversion

Risk. Swapping the red and blue weights changes which colored lines survive.

Observation. A red source pixel becomes darker than a blue source pixel.

[D07](decisions.md#d07)

## 59 · Compare two cleanup paths on a pale uniform mark

Risk. A gray wash can survive contrast enhancement but disappear under the mask.

Observation. A uniform 130 survives the Pillow path while the masked result becomes white.

[D07](decisions.md#d07)

## 60 · Check whether morphology closes a broken stroke

Risk. A one-pixel kernel leaves a gap unchanged even though two morphology operations run.

Observation. Disabling both operations leaves identical output samples.

[D07](decisions.md#d07)

## 61 · Check line and word overlap in a supplied reply

Risk. Some service responses expose both lines and the words inside them.

Observation. Only LINE entries reach the text in response order.

[D07](decisions.md#d07)

## 62 · Check the loss of standalone quantity lines

Risk. The cleanup rule treats a line containing only one as noise.

Observation. The standalone digit is removed while 11 and 1A survive.

[D07](decisions.md#d07)

## 63 · Distinguish a response with no lines from a missing block list

Risk. An empty answer could conceal an invalid reply shape.

Observation. Empty Blocks yields empty text while a missing Blocks key raises KeyError.

[D07](decisions.md#d07)

## 64 · Explain when native text avoids recognition

Risk. A native page should not incur an OCR call.

Observation. The fixture supplies a P17 header through page text alone.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 65 · Document a synthetic raster label read by Tesseract

Risk. A mocked OCR string cannot show whether the installed binary reads visible marks.

Observation. The image-only page yields the printed word TRANSFORMER using English language data.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 66 · Compare a native heading with an embedded label

Risk. Native-only extraction omits raster text.

Observation. Native P14 precedes the real OCR result for TRANSFORMER.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 67 · Detect overlapping text layers in the OCR transcript

Risk. A searchable layer and its raster duplicate can double a part.

Observation. Both copies survive the concatenation.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 68 · Measure recognition of a visually covered image

Risk. The extractor walks resources independently of their visible stacking order.

Observation. An overlaid white rectangle hides the label from a rendered viewer but OCR still sees it.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 69 · Follow image references across page boundaries

Risk. Scanning page zero alone would silently omit later labels.

Observation. The OCR stub sees two grayscale images in page order with English selected.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 70 · Inspect the separator between OCR and native text

Risk. An OCR response without a trailing newline can swallow the next page boundary.

Observation. The next native label joins the OCR output directly.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 71 · Expose a recognition failure after native text is available

Risk. A late OCR failure can discard a successfully read heading.

Observation. The exception propagates instead of returning the partial native string.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 72 · Separate an empty OCR result from a page without images

Risk. An empty prediction still contributes an extra line to the transcript.

Observation. The result contains only the inserted newline.

[D14](decisions.md#d14) · [D17](decisions.md#d17)

## 73 · Check Unicode survival in a saved transcript

Risk. The batch writer removes non-ASCII symbols. The OCR text writer uses another policy.

Observation. The complete UTF-8 text reopens with the original electrical symbols.

[D14](decisions.md#d14) · [D17](decisions.md#d17)
