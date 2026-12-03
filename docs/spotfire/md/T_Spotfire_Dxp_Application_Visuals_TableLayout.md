# TableLayout Class

| TableLayout Class | Spotfire 15.1 API Reference |
| --- | --- |
Class describing the layout of the table in tabular visualizations.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsTableLayoutNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class TableLayout : IDisposable
```

The TableLayout type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnCount](P_Spotfire_Dxp_Application_Visuals_TableLayout_ColumnCount.md) | Gets the number of columns. |
|   | [Font](P_Spotfire_Dxp_Application_Visuals_TableLayout_Font.md) | Obsolete.Gets the font used in the table. |
|   | [FontMetadata](P_Spotfire_Dxp_Application_Visuals_TableLayout_FontMetadata.md) | Gets the font used in the table. |
|   | [FrozenColumnCount](P_Spotfire_Dxp_Application_Visuals_TableLayout_FrozenColumnCount.md) | Gets the number of frozen columns. |
|   | [FrozenColumnsWidth](P_Spotfire_Dxp_Application_Visuals_TableLayout_FrozenColumnsWidth.md) | The width of the frozen columns, including any row headers. |
|   | [FrozenRowCount](P_Spotfire_Dxp_Application_Visuals_TableLayout_FrozenRowCount.md) | Gets the number of frozen rows. |
|   | [FrozenRowsHeight](P_Spotfire_Dxp_Application_Visuals_TableLayout_FrozenRowsHeight.md) | The height of the frozen rows, including column headers. |
|   | [Height](P_Spotfire_Dxp_Application_Visuals_TableLayout_Height.md) | The total height of the layout. |
|   | [RowCount](P_Spotfire_Dxp_Application_Visuals_TableLayout_RowCount.md) | Gets the number of rows. |
|   | [ScrollPosition](P_Spotfire_Dxp_Application_Visuals_TableLayout_ScrollPosition.md) | The current scroll position in the view. This point is expressed as an offset into the area of the non-frozen rows and columns. The value Point.Empty signals that no scrolling has taken place. |
|   | [Width](P_Spotfire_Dxp_Application_Visuals_TableLayout_Width.md) | The total width of the layout. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Visuals_TableLayout_Dispose.md) | Implements IDisposable. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Visuals_TableLayout_Dispose_1.md) | Dispose method. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetCellRange(Point)](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCellRange.md) | Gets the cell at a given point. |
|   | [GetCellRange(Rectangle)](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCellRange_1.md) | Gets the cell range for a given rectangle. |
|   | [GetCells](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCells.md) | Gets an iterator to all cells in the table. |
|   | [GetCells(CellRange)](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCells_1.md) | Gets an iterator to the cells in the table. |
|   | [GetCells(CellRange, TableCellImageSizeProvider)](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCells_2.md) | Gets an iterator to the cells in the table. |
|   | [GetCellsBounds](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetCellsBounds.md) | Gets the bounding rectangle for a range of cells. |
|   | [GetColumnOffset](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetColumnOffset.md) | Gets the offset of a column. |
|   | [GetColumnWidth](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetColumnWidth.md) | Gets the width of column. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetRowHeight](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetRowHeight.md) | Gets the height of a row. |
|   | [GetRowOffset](M_Spotfire_Dxp_Application_Visuals_TableLayout_GetRowOffset.md) | Gets the offset to a row. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)