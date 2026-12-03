# VisualizationRelationsSetPreferred Method

| VisualizationRelationsSetPreferred Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the preferred column relation. The relation must be a reference to a column relation in the data manager.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetPreferred( ColumnRelation relation )
```

##### Parameters
relationType:[Spotfire.Dxp.DataColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md)The column relation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | The column relation does not exist in the data manager column relations. or The column relation does not contain an expression that refers to the main table of the visualization |
| InvalidOperationException | The visualization does not have a data table. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualizationRelations Class](T_Spotfire_Dxp_Application_Visuals_VisualizationRelations.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)