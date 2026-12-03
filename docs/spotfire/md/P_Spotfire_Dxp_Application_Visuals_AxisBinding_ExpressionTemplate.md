# AxisBindingExpressionTemplate Property

| AxisBindingExpressionTemplate Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the expression template used to build the expression. Defaults to an empty string.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string ExpressionTemplate { get; set; }
```

##### Property Value
Type:StringThe expression template.
## Remarks

---
Set this property to specify how values should be used when building the axis expression.

            The format is a string where the sequence{0}represents the value.
- Given the value Sales, the template Sum({0}) evaluates to the expression Sum([Sales]).
- Given the value Region, the template <{0} NEST [Year]> evauates to the expression <[Region] NEST [Year]>.

By default, this property is an empty string. This enables automatic mode where the marked cell value is passed through a heuristics function to generate an appropriate aggregation method, if required.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AxisBinding Class](T_Spotfire_Dxp_Application_Visuals_AxisBinding.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)