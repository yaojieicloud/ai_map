# CombinationChartBarPropertiesWidth Property

| CombinationChartBarPropertiesWidth Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the relative width of the bars.

            Allowed values are in the range [0, 100].Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float Width { get; set; }
```

##### Property Value
Type:SingleThe width of the bars as a percentage. Defaults to 80.
## Remarks

---
This property is only used when the x axis is categorical. A value of 

            100 means the bar will occupy the full width of a category. A value of 0 

            will cause the bars will have a minimum width.
If the x axis is continuous, this property is ignored. If binning is used on the x axis, the bars will occupy the full width of the bins. If binning is not used, bars will have a minimum width.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CombinationChartBarProperties Class](T_Spotfire_Dxp_Application_Visuals_CombinationChartBarProperties.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)