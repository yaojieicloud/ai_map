# TableLayoutGetCells Method (CellRange, TableCellImageSizeProvider)

| TableLayoutGetCells Method (CellRange, TableCellImageSizeProvider) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets an iterator to the cells in the table.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TableLayout Class](T_Spotfire_Dxp_Application_Visuals_TableLayout.md)GetCells Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)