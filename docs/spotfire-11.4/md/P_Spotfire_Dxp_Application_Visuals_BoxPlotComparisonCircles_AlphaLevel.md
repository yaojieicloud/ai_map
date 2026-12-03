# BoxPlotComparisonCirclesAlphaLevel Property

| BoxPlotComparisonCirclesAlphaLevel Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the value of the alpha level to use when calculating the Tukey-Kramer values.

            The Alpha level should be a value between 0.0001 and 0.999. Default value is 0.01.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public double AlphaLevel { get; set; }
```

##### Property Value
Type:DoubleThe Alpha level.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The property was set to a value outside the valid range. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BoxPlotComparisonCircles Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotComparisonCircles.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)