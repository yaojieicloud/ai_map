# ScatterPlot3DMarkerSize Property

| ScatterPlot3DMarkerSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the size of the markers. Allowed values are 0-100.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScatterPlot3D Class](T_Spotfire_Dxp_Application_Visuals_ScatterPlot3D.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)