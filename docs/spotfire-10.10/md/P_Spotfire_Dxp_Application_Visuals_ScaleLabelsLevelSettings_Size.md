# ScaleLabelsLevelSettingsSize Property

| ScaleLabelsLevelSettingsSize Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the maximum side length in pixels of the square within which each image label 

            is rendered on the axis and in its default tooltip.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public float Size { get; set; }
```

##### Property Value
Type:SingleThe maximum side length in pixels of square assigned to each image.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The property was set to a value outside the valid range (1-1600). |

## Remarks

---
This maximum size measure can only be achieved if there is enough space without labels overlapping 

            each other. If there is not sufficient space the images will be made smaller. If all labels

            cannot fit on the axes at their smallest size, images are weeded out evenly with according to

            the same algorithm as for categorical text labels.

            The default tooltip for the axis label level always uses the given side length in pixels 

            also when the images on the axis are not able to achieve the size.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScaleLabelsLevelSettings Class](T_Spotfire_Dxp_Application_Visuals_ScaleLabelsLevelSettings.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)