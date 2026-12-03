# BasemapLayerEdgeExclusionPercent Property

| BasemapLayerEdgeExclusionPercent Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the percentage of the wafer radius excluded from the die grid.

            Expressed as a percent (2means 2%). The default value is 2.

            The valid range is [-50, 100]; negative values extend the effective radius

            beyond the wafer outline.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float EdgeExclusionPercent { get; set; }
```

##### Property Value
Type:Single
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown when the value is outside the range [-50, 100 ]. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[BasemapLayer Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)