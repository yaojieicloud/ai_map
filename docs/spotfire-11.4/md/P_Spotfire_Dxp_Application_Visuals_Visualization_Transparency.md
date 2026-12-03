# VisualizationTransparency Property

| VisualizationTransparency Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the transparency for the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)