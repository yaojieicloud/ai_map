# ReferenceCurveFittingModelBeginExpression Property

| ReferenceCurveFittingModelBeginExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the expression defining where this reference curve begins.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)