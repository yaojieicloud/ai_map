# CombinationChartBarPropertiesWidth Property

| CombinationChartBarPropertiesWidth Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the relative width of the bars.

            Allowed values are in the range [0, 100].Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CombinationChartBarProperties Class](T_Spotfire_Dxp_Application_Visuals_CombinationChartBarProperties.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)