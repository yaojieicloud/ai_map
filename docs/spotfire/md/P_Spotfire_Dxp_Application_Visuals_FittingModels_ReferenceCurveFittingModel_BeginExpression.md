# ReferenceCurveFittingModelBeginExpression Property

| ReferenceCurveFittingModelBeginExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the expression defining where this reference curve begins.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string BeginExpression { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the supplied value isnull. |

## Remarks

---
This is typically set to a constant value.

            If the expression is empty or evaluates tonull, the

            curve will extend to the low end of the x-axis range.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)