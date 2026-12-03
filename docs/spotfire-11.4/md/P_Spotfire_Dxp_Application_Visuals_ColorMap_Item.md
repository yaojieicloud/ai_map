# ColorMapItem Property (CategoryKey)

| ColorMapItem Property (CategoryKey) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the color for a category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Color this[ CategoryKey category ] { get; set; }
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category.
##### Return Value
Type:ColorThe color for the category.
## Examples

---
The following sample shows how to set the color for the categories

            "male" and "female":C#
```csharp
plot.ColorAxis.Categorical.ColorMap[new CategoryKey("male")] = Color.Blue; plot.ColorAxis.Categorical.ColorMap[new CategoryKey("female")] = Color.Red;
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorMap Class](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)Item Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)