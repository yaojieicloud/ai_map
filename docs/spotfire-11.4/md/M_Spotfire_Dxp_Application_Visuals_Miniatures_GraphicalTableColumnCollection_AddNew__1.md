# GraphicalTableColumnCollectionAddNewT Method

| GraphicalTableColumnCollectionAddNewT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new column with a miniature visualization of the specified type.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[GraphicalTableColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_GraphicalTableColumnCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)