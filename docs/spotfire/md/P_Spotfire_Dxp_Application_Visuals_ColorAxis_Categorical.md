# ColorAxisCategorical Property

| ColorAxisCategorical Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the categorical part of this axis. Can be null for axes that do not support categorical expressions.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColorAxisCategoricalColorAxis Categorical { get; }
```

##### Property Value
Type:[ColorAxisCategoricalColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis_CategoricalColorAxis.md)The categorical axis.
## Remarks

---
With version 3.1, the[Coloring](P_Spotfire_Dxp_Application_Visuals_ColorAxis_Coloring.md)property should be used to control how values are mapped to colors.
In versions prior to 3.1, the ColorMap property or the ColorMap property can be used to do this.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)