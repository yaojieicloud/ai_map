# MarkerStyleWithDefaultColor Method (Single)

| MarkerStyleWithDefaultColor Method (Single) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new marker style with default color and specified color transform value.

            The color is inherited from the coloring in the visualization or theme.Namespace:[Spotfire.Dxp.Application.Visuals.Styles](N_Spotfire_Dxp_Application_Visuals_Styles.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public MarkerStyle WithDefaultColor( float lightnessFactor )
```

##### Parameters
lightnessFactorType:SystemSingleA factor used to blend the color towards black or white. This is only used when[ColorType](P_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle_ColorType.md)is[Default](T_Spotfire_Dxp_Application_Visuals_Styles_ColorType.md)This is linear interpolation where 0 means no blending, and -1 means all black or 1 is all white.
##### Return Value
Type:[MarkerStyle](T_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle.md)A new[MarkerStyle](T_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle.md)instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[MarkerStyle Class](T_Spotfire_Dxp_Application_Visuals_Styles_MarkerStyle.md)WithDefaultColor Overload[Spotfire.Dxp.Application.Visuals.Styles Namespace](N_Spotfire_Dxp_Application_Visuals_Styles.md)