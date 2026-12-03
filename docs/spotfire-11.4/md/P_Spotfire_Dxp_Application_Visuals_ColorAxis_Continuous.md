# ColorAxisContinuous Property

| ColorAxisContinuous Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the continuous part of this axis. Can be null for axes that do not support continuous expressions.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ColorAxisContinuousColorAxis Continuous { get; }
```

##### Property Value
Type:[ColorAxisContinuousColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis_ContinuousColorAxis.md)The continuous axis.
## Remarks

---
With version 3.1, the[Coloring](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Coloring.md)property should be used to control how values are mapped to colors.
In versions prior to 3.1, the ColorScheme property can be used to do this.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)