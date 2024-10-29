# Operator selection


## 74 · Record the initial page and desktop scale

Risk. The first PDF controls the active drawing and scale.

Observation. A successful choice opens the supplied page at zoom two.

[D08](decisions.md#d08) · [D14](decisions.md#d14)

## 75 · Check drawing state after picker dismissal

Risk. Canceling a dialog can reset a review in progress.

Observation. The old page and zoom remain intact with no repaint.

[D08](decisions.md#d08) · [D14](decisions.md#d14)

## 76 · Trace the selected page into the scrollable canvas

Risk. The canvas bounds need to reflect the rendered image size.

Observation. At half scale the 460 by 320 point sheet becomes 230 by 160 pixels with a matching scroll region.

[D11](decisions.md#d11) · [D14](decisions.md#d14)

## 77 · Compare redraw behavior between the two page renderers

Risk. Leaving old image objects on a canvas can retain selections from another sheet.

Observation. The display method deletes existing items first. The render helper creates another item without deletion.

[D11](decisions.md#d11) · [D14](decisions.md#d14)

## 78 · Check which point anchors the displayed drawing

Risk. Centering the bitmap would shift every selected rectangle.

Observation. The image is anchored at the northwest corner at zero on both axes.

[D11](decisions.md#d11) · [D14](decisions.md#d14)

## 79 · Describe whole-step zoom limits

Risk. An integer zoom step is coarse at low magnification.

Observation. The older control doubles the initial unit scale and will not go below one.

[D08](decisions.md#d08) · [D11](decisions.md#d11)

## 80 · Compare multiplicative zoom against whole steps

Risk. The two versions diverge even from the same starting value.

Observation. At zoom two the revised control reaches 2.5 and returns to two after zooming out.

[D11](decisions.md#d11)

## 81 · Check zoom overshoot at both scale guards

Risk. Guarding before multiplication does not clamp the resulting scale.

Observation. Starting at seven reaches 8.75. Starting at 0.6 drops below one half.

[D11](decisions.md#d11)

## 82 · Trace the page selected by a zoom event

Risk. The handler can abandon a nonzero page during a scale change.

Observation. Both controls explicitly repaint page zero even when another page is active.

[D11](decisions.md#d11)

## 83 · Map a scrolled press to canvas coordinates

Risk. Screen positions omit horizontal and vertical scroll offsets.

Observation. The new rectangle starts at the translated point with a red outline.

[D08](decisions.md#d08) · [D12](decisions.md#d12) · [D15](decisions.md#d15)

## 84 · Check selection feedback after a new press

Risk. The prior box can stay green while a different target is being chosen.

Observation. Pressing again deletes the old box and sets the LED to red.

[D12](decisions.md#d12) · [D15](decisions.md#d15)

## 85 · Track the anchor during a drag

Risk. A drag can drift when the origin is recomputed on every motion.

Observation. Two motion events keep the same start and update only the opposite corner.

[D12](decisions.md#d12)

## 86 · Compare release coordinates with the last motion event

Risk. A mouse-up position can differ from the last drag event.

Observation. The crop receives the final canvas coordinates and the original anchor.

[D12](decisions.md#d12)

## 87 · Compare the selected bitmap with an independent page clip

Risk. An incorrect view scale can select the wrong item at the correct dimensions.

Observation. Every RGB sample matches the page rectangle at 1.5 times zoom.

[D08](decisions.md#d08)

## 88 · Measure clipping at the page edge

Risk. A selection starting outside the paper should not invent a margin.

Observation. The visible 12 by 10 point intersection renders as 108 by 90 pixels.

[D08](decisions.md#d08)

## 89 · Check stored pixels when the document disappears

Risk. An early return can leave a previous crop available for submission.

Observation. The existing image remains after an attempted selection without a document.

[D08](decisions.md#d08)

## 90 · Separate view scale from the ninefold sampling multiplier

Risk. Doubling the view zoom should change the sampled pixels for the same paper area.

Observation. The second selection covers the same points and doubles each raster dimension.

[D08](decisions.md#d08)

## 91 · Explain why a reversed single-box drag fails

Risk. Negative extents are passed directly to the renderer.

Observation. The reversed clip yields a zero-size image. Encoding that image fails later.

[D08](decisions.md#d08)

## 92 · Check which single selection survives a second drag

Risk. The single-image path retains only one pending box.

Observation. A narrow second clip replaces the first image rather than extending a list.

[D08](decisions.md#d08)

## 93 · Identify the source page when another page is visible

Risk. The crop routine always indexes the first page.

Observation. A black second page still yields the white first-page sample.

[D08](decisions.md#d08)

## 94 · Contrast reverse drags in the multi-box path

Risk. The earlier path failed on inverted bounds.

Observation. Dragging in opposite directions produces identical crops in selection order.

[D32](decisions.md#d32)

## 95 · Check a click with no selection area

Risk. A zero-width selection should not add a transcription request.

Observation. A point click and a vertical line both leave the pending image list empty.

[D12](decisions.md#d12) · [D32](decisions.md#d32)

## 96 · Track an off-page crop through the selection queue

Risk. An out-of-page proposal can fail after a good image has been collected.

Observation. The good image and an empty image are both queued without warning.

[D12](decisions.md#d12) · [D32](decisions.md#d32)

## 97 · Compare completed rectangles with queued images

Risk. The release handler stores a rectangle even if image generation was skipped.

Observation. Releasing without movement records a rectangle but leaves the image queue empty.

[D12](decisions.md#d12) · [D32](decisions.md#d32)

## 98 · Trace events without an active rectangle

Risk. A second release can otherwise duplicate work from the last selection.

Observation. Neither canvas movement nor a crop occurs until a rectangle exists.

[D12](decisions.md#d12) · [D32](decisions.md#d32)
