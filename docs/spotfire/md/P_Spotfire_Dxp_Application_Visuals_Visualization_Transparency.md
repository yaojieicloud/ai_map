# VisualizationTransparency Property

| VisualizationTransparency Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the transparency for the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)