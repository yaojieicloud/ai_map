# GraphicalTableColumnSortInfoCollectionAdd Method

| GraphicalTableColumnSortInfoCollectionAdd Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds sorting by the specified column. Does nothing if the specified column is already sorted by.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public GraphicalTableColumnSortInfo Add( GraphicalTableColumn column )
```

##### Parameters
columnType:[Spotfire.Dxp.Application.Visuals.MiniaturesGraphicalTableColumn](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumn.md)The column to sort by.
##### Return Value
Type:[GraphicalTableColumnSortInfo](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnSortInfo.md)The information object for the sorted column, or null if the visualization in the column does not support sorting.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[GraphicalTableColumnSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)