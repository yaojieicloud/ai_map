# GraphicalTableColumnSortInfoCollectionAdd Method

| GraphicalTableColumnSortInfoCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds sorting by the specified column. Does nothing if the specified column is already sorted by.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[GraphicalTableColumnSortInfoCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnSortInfoCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)