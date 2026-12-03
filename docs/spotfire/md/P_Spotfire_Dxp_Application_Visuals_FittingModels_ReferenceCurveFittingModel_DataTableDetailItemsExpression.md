# ReferenceCurveFittingModelDataTableDetailItemsExpression Property

| ReferenceCurveFittingModelDataTableDetailItemsExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets an expression specifying which columns in the current data table to make available to labels and tooltips.

            When this property is set, the curve's[ReferenceDetailItemCollection](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItemCollection.md)will contain items corresponding to the

            columns specified by the expression.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string DataTableDetailItemsExpression { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the supplied value isnull. |
| InvalidOperationException | Thrown if this reference curve does not use a data table for looking up values. The property[DataTableEnabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableEnabled.md)should be set totruefirst. |
| ArgumentException | Thrown if the supplied expression is invalid or does not contain one or several plain columns. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)