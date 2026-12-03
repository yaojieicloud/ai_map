# TableLayoutGetCells Method (CellRange, TableCellImageSizeProvider)

| TableLayoutGetCells Method (CellRange, TableCellImageSizeProvider) | Spotfire 15.1 API Reference |
| --- | --- |
Gets an iterator to the cells in the table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IEnumerable<TableCell> GetCells( CellRange range, TableCellImageSizeProvider sizeProvider )
```

##### Parameters
rangeType:[Spotfire.Dxp.Application.VisualsCellRange](T_Spotfire_Dxp_Application_Visuals_CellRange.md)The range of the cells to iterate over.sizeProviderType:[Spotfire.Dxp.Application.VisualsTableCellImageSizeProvider](T_Spotfire_Dxp_Application_Visuals_TableCellImageSizeProvider.md)Delegate used to calculate a suitable size for an image that is to be rendered in a cell.
##### Return Value
Type:IEnumerable[TableCell](T_Spotfire_Dxp_Application_Visuals_TableCell.md)An iterator.
## Remarks

---
All requested columns in one row are returned in sequence, before moving to the next row.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)GetCells Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)