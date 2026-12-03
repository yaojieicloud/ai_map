# ReferenceCurveLineStyle Property

| ReferenceCurveLineStyle Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the line style by which this reference curve is rendered.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReferenceCurve Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)