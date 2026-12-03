# ColorAxisColoring Property

| ColorAxisColoring Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets aColoringobject that controls how values are mapped to colors.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorAxis Class](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)