# ReferenceLineFittingModelExpression Property

| ReferenceLineFittingModelExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the expression used to calculate the value to draw at.

            This may also be a constant value.

            For a horizontal line, for example use "Avg(Y)". For a vertical line, for example use "Avg(X)".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
| ArgumentNullException | Thrown if this property is set tonull. |
| ArgumentException | Thrown if this property is set to an empty expression. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if this property is set to an invalid expression, for example, it does not use an aggregation or the expression does not return a numeric result. |

## Remarks

---
The expression must evaluate to a single numeric value,

            thus an aggregation must be used when refering to an axis.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReferenceLineFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)