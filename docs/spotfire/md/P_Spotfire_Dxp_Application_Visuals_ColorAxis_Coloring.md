# ColorAxisColoring Property

| ColorAxisColoring Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)object that controls how values are mapped to colors.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Coloring Coloring { get; }
```

##### Property Value
Type:[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)The coloring used on this axis.
## Remarks

---
Note that the[CrossTablePlot](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)does not use this property, although its measure axis is of type ColorAxis.

            The coloring in the cross table is controlled by the[Colorings](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_Colorings.md)property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)