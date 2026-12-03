# ReferenceCurveFittingModelDataTableDetailItemsExpression Property

| ReferenceCurveFittingModelDataTableDetailItemsExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets an expression specifying which columns in the current data table to make available to labels and tooltips.

            When this property is set, the curve's[ReferenceDetailItemCollection](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItemCollection.md)will contain items corresponding to the

            columns specified by the expression.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)