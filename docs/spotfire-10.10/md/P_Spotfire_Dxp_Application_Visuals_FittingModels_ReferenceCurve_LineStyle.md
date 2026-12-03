# ReferenceCurveLineStyle Property

| ReferenceCurveLineStyle Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the line style by which this reference curve is rendered.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public LineStyle LineStyle { get; set; }
```

##### Property Value
Type:[LineStyle](T_Spotfire_Dxp_Application_Visuals_LineStyle.md)The line style to render this reference curve with. Defaults to[Single](T_Spotfire_Dxp_Application_Visuals_LineStyle.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the supplied value is not a part of[LineStyle](T_Spotfire_Dxp_Application_Visuals_LineStyle.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReferenceCurve Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)