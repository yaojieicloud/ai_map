# AxisBindingExpressionTemplate Property

| AxisBindingExpressionTemplate Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the expression template used to build the expression. Defaults to an empty string.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AxisBinding Class](T_Spotfire_Dxp_Application_Visuals_AxisBinding.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)