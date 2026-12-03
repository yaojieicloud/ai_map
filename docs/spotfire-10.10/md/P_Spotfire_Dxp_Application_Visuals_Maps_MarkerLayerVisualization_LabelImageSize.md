# MarkerLayerVisualizationLabelImageSize Property

| MarkerLayerVisualizationLabelImageSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the size of labels showing images.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
The labels size is expressed as a percentage of the size of the panel in the range of minimum 15 pixels and maximum the least of the width or height.

            I.e. a value of 0 will allow images as large as 15 x 15 pixels, and a value of 100 will allow images as large as the least of the width or the height of the panel.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[MarkerLayerVisualization Class](T_Spotfire_Dxp_Application_Visuals_Maps_MarkerLayerVisualization.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)