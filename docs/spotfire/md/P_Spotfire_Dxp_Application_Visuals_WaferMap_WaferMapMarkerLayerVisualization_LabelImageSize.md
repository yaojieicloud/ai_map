# WaferMapMarkerLayerVisualizationLabelImageSize Property

| WaferMapMarkerLayerVisualizationLabelImageSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the size of labels showing images.Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float LabelImageSize { get; set; }
```

##### Property Value
Type:SingleThe size of image labels.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The property was set to a value outside the valid range (0-100). |

## Remarks

---
The label size is expressed as a percentage of the panel size, with a minimum of 15 pixels and a maximum of the lesser of the panel's width or height.

            A value of 0 will allow images as large as 15 x 15 pixels; a value of 100 will allow images as large as the lesser of the panel's width or height.
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[WaferMapMarkerLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_WaferMapMarkerLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)