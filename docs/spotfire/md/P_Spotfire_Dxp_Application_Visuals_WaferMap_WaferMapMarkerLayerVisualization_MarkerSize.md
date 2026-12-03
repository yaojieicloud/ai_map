# WaferMapMarkerLayerVisualizationMarkerSize Property

| WaferMapMarkerLayerVisualizationMarkerSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the size of the markers.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float MarkerSize { get; set; }
```

##### Property Value
Type:SingleThe size of the markers.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The property was set to a value outside the valid range (0-100). |

## Remarks

---
The size is expressed in percent of the height or width of the plot. A value of 100 means that

            a marker will occupy the full height or width of the plot (whichever is smallest).
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMapMarkerLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapMarkerLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)