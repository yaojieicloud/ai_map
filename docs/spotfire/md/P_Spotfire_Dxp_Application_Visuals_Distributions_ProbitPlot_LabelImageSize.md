# ProbitPlotLabelImageSize Property

| ProbitPlotLabelImageSize Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the size of labels showing images.Namespace:[Spotfire.Dxp.Application.Visuals.Distributions](N_Spotfire_Dxp_Application_Visuals_Distributions.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ProbitPlot Class](T_Spotfire_Dxp_Application_Visuals_Distributions_ProbitPlot.md)[Spotfire.Dxp.Application.Visuals.Distributions Namespace](N_Spotfire_Dxp_Application_Visuals_Distributions.md)