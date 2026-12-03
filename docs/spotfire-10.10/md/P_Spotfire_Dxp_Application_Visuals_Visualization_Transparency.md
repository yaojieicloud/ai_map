# VisualizationTransparency Property

| VisualizationTransparency Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the transparency for the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public double Transparency { get; set; }
```

##### Property Value
Type:DoubleThe value of the transparency for the plot.

            Valid values are in the range [0.0, 1.0].
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | if this property is set to value outside of the valid range. |
| NotSupportedException | if this property is not supported,[SupportsTransparency](P_Spotfire_Dxp_Application_Visuals_Visualization_SupportsTransparency.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)