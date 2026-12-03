# CrossTablePlotMeasureAxis Property

| CrossTablePlotMeasureAxis Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the measure axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CrossTablePlot Class](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)