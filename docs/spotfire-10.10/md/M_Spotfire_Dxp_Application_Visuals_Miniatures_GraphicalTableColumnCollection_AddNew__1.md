# GraphicalTableColumnCollectionAddNewT Method

| GraphicalTableColumnCollectionAddNewT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new column with a miniature visualization of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public GraphicalTableColumn AddNew<T>( out T miniatureVisualization ) where T : MiniatureVisualization
```

##### Parameters
miniatureVisualizationType:TThe miniature visualization that was created.
##### Type Parameters
TThe type of the miniature visualization to add.
##### Return Value
Type:[GraphicalTableColumn](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumn.md)The new graphical table column.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[GraphicalTableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)