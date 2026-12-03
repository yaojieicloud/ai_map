# LineChartShowIndividualScaling Property

| LineChartShowIndividualScaling Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether the lines are individually scaled.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool ShowIndividualScaling { get; set; }
```

##### Property Value
Type:Boolean
## Remarks

---
The Y-axis scale can either be the same for all lines, or individual for each line. 

            Individual means the lines are normalized so that all lines are shown on a scale with the actual value expressed as a 

            percentage of the maximum value for each line. 

            If all lines have the same scale it ranges from the lowest to the highest value of all lines being plotted. 

            This should be used when the values are of the same unit and similar magnitude.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LineChart Class](T_Spotfire_Dxp_Application_Visuals_LineChart.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)