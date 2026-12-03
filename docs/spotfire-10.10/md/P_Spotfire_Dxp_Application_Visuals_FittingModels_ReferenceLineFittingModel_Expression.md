# ReferenceLineFittingModelExpression Property

| ReferenceLineFittingModelExpression Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the expression used to calculate the value to draw at.

            This may also be a constant value.

            For a horizontal line, for example use "Avg(Y)". For a vertical line, for example use "Avg(X)".Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReferenceLineFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)