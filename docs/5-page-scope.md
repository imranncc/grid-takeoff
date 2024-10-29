# Page scope


## 99 · Inspect a selected-image request without sending it

Risk. Sending a text description alone omits the pixels.

Observation. The saved request puts an instruction and an inline PNG image in separate typed parts.

[D08](decisions.md#d08) · [D09](decisions.md#d09)

## 100 · Check the original response reader against object replies

Risk. The earliest caller expects nested mappings.

Observation. A dictionary yields stripped text and an attribute-based reply raises TypeError.

[D08](decisions.md#d08) · [D09](decisions.md#d09)
