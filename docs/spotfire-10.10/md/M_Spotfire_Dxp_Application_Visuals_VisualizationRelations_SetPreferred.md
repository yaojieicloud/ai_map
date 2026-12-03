# VisualizationRelationsSetPreferred Method

| VisualizationRelationsSetPreferred Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the preferred column relation. The relation must be a reference to a column relation in the data manager.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VisualizationRelations Class](T_Spotfire_Dxp_Application_Visuals_VisualizationRelations.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)