# CrossTablePlotMeasureAxis Property

| CrossTablePlotMeasureAxis Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the measure axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColorAxis MeasureAxis { get; }
```

##### Property Value
Type:[ColorAxis](T_Spotfire_Dxp_Application_Visuals_ColorAxis.md)The measure axis.
## Remarks

---
In versions prior to 3.1, the properties on this axis can be used to control the coloring of cells. With version 3.1

            and later, this functionality has been marked as obsolete. The cells in the table are now colored via the[Colorings](P_Spotfire_Dxp_Application_Visuals_CrossTablePlot_Colorings.md)property,

            that can be used to specify coloring rules and how they should be applied.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)