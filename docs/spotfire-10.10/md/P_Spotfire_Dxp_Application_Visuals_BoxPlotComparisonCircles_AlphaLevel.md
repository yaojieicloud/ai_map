# BoxPlotComparisonCirclesAlphaLevel Property

| BoxPlotComparisonCirclesAlphaLevel Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the value of the alpha level to use when calculating the Tukey-Kramer values.

            The Alpha level should be a value between 0.0001 and 0.999. Default value is 0.01.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BoxPlotComparisonCircles Class](T_Spotfire_Dxp_Application_Visuals_BoxPlotComparisonCircles.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)