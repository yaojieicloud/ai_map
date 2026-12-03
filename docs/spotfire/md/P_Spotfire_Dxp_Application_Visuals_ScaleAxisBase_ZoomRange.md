# ScaleAxisBaseZoomRange Property

| ScaleAxisBaseZoomRange Property | Spotfire 15.1 API Reference |
| --- | --- |
Get or sets the visible range of the axis.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScaleAxisBase Class](T_Spotfire_Dxp_Application_Visuals_ScaleAxisBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)