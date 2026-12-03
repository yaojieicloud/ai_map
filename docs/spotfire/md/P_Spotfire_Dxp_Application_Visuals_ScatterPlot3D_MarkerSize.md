# ScatterPlot3DMarkerSize Property

| ScatterPlot3DMarkerSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the size of the markers. Allowed values are 0-100.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float MarkerSize { get; set; }
```

##### Property Value
Type:SingleThe size of the markers, in percent.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | If this property is set to value outside of the valid range [0, 100]. |

## Remarks

---
The size is relative to the size of the box containing the markers. Setting the property to 100 means a

            marker will occupy the whole box.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)