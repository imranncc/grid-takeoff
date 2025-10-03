# Choose a column by header occupancy

A drawing can have several poles. Reserving a column when a drawing ID is read risks advancing twice before the first part arrives. Instead, the writer looks for an empty header in row 5, starting at E. Zero counts as occupied. An incompatible drawing ID in row 3 stops the write even if the header is blank.

The heading and its numeric value serve different readers. A heading such as P007 stays intact in row 5 while row 6 contains the number 7. Known components use rows 8 through 296. Keeping the review area at 297 makes unknowns easy to find, at the cost of rejecting a master that grows into that area.

A fixed last column would lose later selections. Occupy E through Z and check the saved value at AA8. A search that merely returns AA without saving it fails this check.

See [the worksheet boundary](../decisions.md#d26), [the column limit](../decisions.md#d37) and [the occupied-master example](../evidence/master-workbook.md).
