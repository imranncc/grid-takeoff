# Workbook


## 123 · Compare repeated part marks with a running quantity

Risk. The first spreadsheet updater writes a presence marker.

Observation. Two visits to the same row still produce one in E8.

[D25](decisions.md#d25) · [D26](decisions.md#d26) · [D38](decisions.md#d38)

## 124 · Locate the fixed review block on a short sheet

Risk. A short master makes a fixed start visibly different from a dynamic offset.

Observation. The old writer skips E11 and places the first unknown at E297.

[D25](decisions.md#d25) · [D26](decisions.md#d26)

## 125 · Check how an occupied rejection block is extended

Risk. The first free cell can precede an existing later note.

Observation. E298 is filled between two existing entries without replacing either.

[D25](decisions.md#d25) · [D26](decisions.md#d26)

## 126 · Compare repeated units under the counting rule

Risk. A Boolean marker hides the second occurrence.

Observation. The later method reopens with a numeric count of two.

[D26](decisions.md#d26) · [D27](decisions.md#d27) · [D38](decisions.md#d38)

## 127 · Check the early counter on a numeric text cell

Risk. Adding an integer to an existing text value can stop an entire batch.

Observation. The early increment raises TypeError when the existing count is a string.

[D27](decisions.md#d27)

## 128 · Trace lookup boundaries in a contiguous list

Risk. Scanning the full column can mistake a note below the master for an active unit.

Observation. An item after the gap is skipped and the last master row is ten.

[D29](decisions.md#d29)

## 129 · Explain how the first search exhausts columns at Z

Risk. A hardcoded alphabet boundary leaves AA unused.

Observation. The early finder returns no column despite AA5 being blank.

[D37](decisions.md#d37)

## 130 · Compare the expanded column search with the Z limit

Risk. The search must advance beyond column 26 for a later batch.

Observation. With E through Z occupied the revised finder returns 27.

[D37](decisions.md#d37)

## 131 · Check the final Excel column and exhaustion signal

Risk. A loop can exclude XFD or run past the worksheet limit.

Observation. The last slot returns 16384. Occupying it reports exhaustion exactly once.

[D37](decisions.md#d37)

## 132 · Compare row three and row five as occupancy signals

Risk. An identifier written before a header reserves a different slot under the two policies.

Observation. The row-three search selects F while the explicit header search still selects E.

[D40](decisions.md#d40)

## 133 · Check whether a refreshed index sees saved edits

Risk. A stale in-memory workbook can hide a recent operator edit.

Observation. The old unit disappears and the replacement resolves to row eight after refresh.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 134 · Find the winning row when a unit appears twice

Risk. A dictionary cannot retain two rows for one identifier.

Observation. The last occurrence takes precedence after whitespace trimming.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 135 · Check saved whitespace inside the master list

Risk. Whitespace differs from a missing cell before trimming.

Observation. A space-only entry becomes an empty key and does not stop the following row.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 136 · Track the previous master after a failed reload

Risk. A failed open can leave a usable but outdated index in memory.

Observation. An error is reported and the old worksheet is still attached.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 137 · Locate the master when another worksheet is active

Risk. Opening the first sheet unconditionally would read the wrong register.

Observation. The saved active sheet supplies a different first unit.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 138 · Distinguish refreshed data from unsaved cell edits

Risk. Reloading can discard a pending manual correction.

Observation. Changing B8 in memory without saving leaves the disk value after refresh.

[D29](decisions.md#d29) · [D31](decisions.md#d31)

## 139 · Map drawing identity to the next open header

Risk. Row three and row five carry different information.

Observation. An occupied E5 routes the new drawing identifier to F3.

[D22](decisions.md#d22) · [D26](decisions.md#d26) · [D39](decisions.md#d39) · [D40](decisions.md#d40) · [D50](decisions.md#d50)

## 140 · Expose two drawing writes before the first selection

Risk. A drawing number alone does not occupy a header column.

Observation. The second number replaces E3 and F3 stays empty.

[D22](decisions.md#d22) · [D26](decisions.md#d26) · [D39](decisions.md#d39) · [D40](decisions.md#d40) · [D50](decisions.md#d50)

## 141 · Check a gap between populated drawing columns

Risk. Scanning to the last occupied header would skip an earlier blank.

Observation. The writer fills F3 without changing the entry under G3.

[D22](decisions.md#d22) · [D26](decisions.md#d26) · [D39](decisions.md#d39) · [D40](decisions.md#d40) · [D50](decisions.md#d50)

## 142 · Trace a fictional parts list through the later writer

Risk. A prompt-compatible ID can still fail the register pattern.

Observation. E8 holds two. The numeric ID is rejected at E13 even though B10 contains it.

[D22](decisions.md#d22) · [D24](decisions.md#d24) · [D26](decisions.md#d26) · [D28](decisions.md#d28) · [D38](decisions.md#d38) · [D39](decisions.md#d39) · [D50](decisions.md#d50)

## 143 · Compare saved cells across two drawing submissions

Risk. Starting a second drawing can mix counts across columns.

Observation. Independent drawing IDs and counts persist in E and F.

[D22](decisions.md#d22) · [D26](decisions.md#d26) · [D28](decisions.md#d28) · [D39](decisions.md#d39) · [D50](decisions.md#d50)

## 144 · Check leading zeros on the first pole number

Risk. Extracting every digit or converting to an integer loses the original notation.

Observation. The complete header survives while row six contains only the first digit sequence as text.

[D22](decisions.md#d22) · [D26](decisions.md#d26)

## 145 · Inspect slot use after a one-line reply

Risk. A refusal without any items could consume the next valid slot.

Observation. The one-line message raises the error dialog and leaves E free.

[D24](decisions.md#d24) · [D30](decisions.md#d30)

## 146 · Track an explanatory preface into the header row

Risk. More than one line is enough to pass the initial guard.

Observation. The introduction becomes E5 and the real header falls into E11.

[D09](decisions.md#d09) · [D13](decisions.md#d13) · [D24](decisions.md#d24) · [D30](decisions.md#d30)

## 147 · Check the effect of Markdown around an otherwise valid unit

Risk. Formatting can prevent an exact master match.

Observation. The emphasized unit is rejected while the unwrapped copy is counted.

[D09](decisions.md#d09) · [D13](decisions.md#d13) · [D24](decisions.md#d24) · [D30](decisions.md#d30)

## 148 · Check how a longer master code passes a prefix regex

Risk. The desktop regex is anchored only at the beginning.

Observation. An extended code counts when the exact same full string is in the register.

[D09](decisions.md#d09) · [D23](decisions.md#d23) · [D24](decisions.md#d24)

## 149 · Compare case-sensitive lookup with outer whitespace trimming

Risk. Trimming an identifier does not normalize its case.

Observation. A spaced uppercase value counts and a lowercase one goes below the master.

[D09](decisions.md#d09) · [D23](decisions.md#d23) · [D24](decisions.md#d24)

## 150 · Compare O and zero in a live master lookup

Risk. The same visual ambiguity can map to two different parts.

Observation. Two spellings in B8 and B9 receive independent counts.

[D09](decisions.md#d09) · [D23](decisions.md#d23) · [D24](decisions.md#d24)

## 151 · Trace a blank response line between two unknown parts

Risk. A blank line can shift every subsequent review entry.

Observation. The second unknown appears at E13 with an empty E12 between them.

[D24](decisions.md#d24)

## 152 · Compare numeric text with an existing nonnumeric count

Risk. The old counter aborted on text. A later fallback can silently reset it.

Observation. A text three becomes four while an invalid count restarts at one.

[D24](decisions.md#d24) · [D27](decisions.md#d27) · [D38](decisions.md#d38)

## 153 · Check actual persistence beyond column Z

Risk. Returning a candidate column alone cannot prove a successful export.

Observation. AA3 and AA8 survive a save after 22 occupied columns.

[D37](decisions.md#d37)

## 154 · Compare row 297 with the end of a shorter register

Risk. A hardcoded offset and a dynamic rule agree on one template length.

Observation. Removing B296 moves the next rejection up to F296 from E297.

[D26](decisions.md#d26) · [D29](decisions.md#d29)

## 155 · Compare in-memory counts with disk after a failed save

Risk. The handler catches a write exception after changing the workbook.

Observation. The dialog reports failure while E8 is one in memory and empty on disk.

[D28](decisions.md#d28)

## 156 · Check a retry after the missing destination is restored

Risk. A failed submission can occupy a column in the still-live workbook.

Observation. Saving again persists the same header twice under E and F.

[D28](decisions.md#d28)
