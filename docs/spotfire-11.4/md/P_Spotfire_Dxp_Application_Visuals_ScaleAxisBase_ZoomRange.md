# ScaleAxisBaseZoomRange Property

| ScaleAxisBaseZoomRange Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Get or sets the visible range of the axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AxisRange ZoomRange { get; set; }
```

##### Property Value
Type:[AxisRange](T_Spotfire_Dxp_Application_Visuals_AxisRange.md)
## Remarks

---
For categorical data, the range is expressed as two indices.

            Either end can benull, indicating a default value.
This property is ignored unless ManualZoom is set to true.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScaleAxisBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)