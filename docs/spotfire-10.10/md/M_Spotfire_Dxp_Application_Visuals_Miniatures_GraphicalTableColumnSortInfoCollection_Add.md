# GraphicalTableColumnSortInfoCollectionAdd Method

| GraphicalTableColumnSortInfoCollectionAdd Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds sorting by the specified column. Does nothing if the specified column is already sorted by.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[GraphicalTableColumnSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)