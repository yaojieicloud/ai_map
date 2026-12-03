# ColorAxisCategorical Property

| ColorAxisCategorical Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the categorical part of this axis. Can be null for axes that do not support categorical expressions.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)