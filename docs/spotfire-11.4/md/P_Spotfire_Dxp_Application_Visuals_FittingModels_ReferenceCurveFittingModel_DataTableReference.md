# ReferenceCurveFittingModelDataTableReference Property

| ReferenceCurveFittingModelDataTableReference Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the data table.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataTable DataTableReference { get; set; }
```

##### Property Value
Type:[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if this reference curve does not use a data table for looking up values. |

## Remarks

---
This property can only be set for a reference curve that was created to use data tables.

            This is enabled by specifying[ReferenceCurveFromTableFittingModel](F_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers_ReferenceCurveFromTableFittingModel.md)when the model is created.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)