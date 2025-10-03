# Compare the same two sheets with and without text

The generated PDF and its image-only counterpart produced byte-identical selection lists in the recorded local run with Tesseract 5.4.1. Each list had four entries in drawing order. The two workbooks were reopened separately.

| Check | Selectable text | Image only |
| --- | --- | --- |
| First drawing and pole, E3 / E5 / E6 | GRID-1 / P27 / 27 | GRID-1 / P27 / 27 |
| Clamp counts, E8 / F8 | 2 / 1 | 2 / 1 |
| Second drawing and first count, G3 / G8 | GRID-2 / 2 | GRID-2 / 2 |
| Last drawing, pole number and fuse count, H3 / H6 / H9 | GRID-2 / 38 / 1 | GRID-2 / 38 / 1 |

Compare the selection lists before looking at totals. A switched drawing can preserve the sum. These clean, generated sheets do not establish performance on faint or crowded scans.

[Reproduce the comparison](../verification/reproduce.md) · [Why drawing identity matters](../decisions/drawing-identity.md)
