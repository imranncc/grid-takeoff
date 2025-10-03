# Reopen a register with an occupied header

The input workbook had CLAMP in B8, FUSE in B9, RESERVED in E5 and the number 3 in F8. The image-only example supplied two more clamps and a sleeve for the first pole.

| Reopened cells | Observed result | Failure this would expose |
| --- | --- | --- |
| E5 | RESERVED | Overwriting the occupied header |
| F3 / F5 / F6 | GRID-1 / P27 / 27 | Splitting the drawing from its pole |
| F8 | 5 | Replacing the existing three with two |
| F297 | SLEEVE | Dropping a part absent from the master |
| G9 / H3 / I9 | 1 / GRID-2 / 1 | Losing later selections or reusing the first drawing |

The input workbook had the same digest before and after export. The output was read back from disk. This check covers plain cells and leaves macro preservation and rendering in Excel unverified.

[Reproduce the register](../verification/reproduce.md) · [Column selection](../decisions/worksheet-layout.md)
