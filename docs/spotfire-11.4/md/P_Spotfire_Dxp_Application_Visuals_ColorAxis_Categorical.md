# ColorAxisCategorical Property

| ColorAxisCategorical Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the categorical part of this axis. Can be null for axes that do not support categorical expressions.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)