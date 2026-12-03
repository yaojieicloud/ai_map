# ReferenceCurveFittingModelExpression Property

| ReferenceCurveFittingModelExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the expression defining this curve.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string Expression { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the expression is invalid. |

## Examples

---
The following example shows how to set the expression.C#
```csharp
ReferenceCurveFittingModel curve; curve.Expression = "5.0 * sin([X]) + 2.5";
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceCurveFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)