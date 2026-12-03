# GraphicalTableColumnCollectionGetColumn Method

| GraphicalTableColumnCollectionGetColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the column containing the specified miniature visualization.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public GraphicalTableColumn GetColumn( MiniatureVisualization miniatureVisualization )
```

##### Parameters
miniatureVisualizationType:[Spotfire.Dxp.Application.Visuals.MiniaturesMiniatureVisualization](T_Spotfire_Dxp_Application_Visuals_Miniatures_MiniatureVisualization.md)The miniature visualization owned by the requested column.
##### Return Value
Type:[GraphicalTableColumn](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumn.md)The column containing the specified miniature visualization, or null if there is no such column.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[GraphicalTableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)