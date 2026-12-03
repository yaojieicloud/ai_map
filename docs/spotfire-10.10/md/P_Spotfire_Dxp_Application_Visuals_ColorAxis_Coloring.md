# ColorAxisColoring Property

| ColorAxisColoring Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets aColoringobject that controls how values are mapped to colors.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)