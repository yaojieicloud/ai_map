# StatisticStyleWithDefaultColor Method (Single)

| StatisticStyleWithDefaultColor Method (Single) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new[Stroke](T_Spotfire_Dxp_Application_Visuals_Styles_Stroke.md)with default color. The color is inherited from the coloring in the visualization or theme.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public StatisticStyle WithDefaultColor( float lightnessFactor )
```

##### Parameters
lightnessFactorType:SystemSingleA factor used to blend the color towards black or white. This is only used when[ColorType](P_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle_ColorType.md)is[Default](T_Spotfire_Dxp_Application_Visuals_Styles_ColorType.md)This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white. The value is clamped to the range [-1, 1].
##### Return Value
Type:[StatisticStyle](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle.md)A new stroke.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[StatisticStyle Class](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_StatisticStyle.md)WithDefaultColor Overload[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)